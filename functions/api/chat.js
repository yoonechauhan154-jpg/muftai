/**
 * MuftAI chatbot endpoint.
 *
 * Root cause of the permanent "AI service busy" reply (fixed 2026-10-12):
 * this Function called `gemini-2.5-flash`. Google's models page now says
 * "we are limiting access to the 2.5 models to users who have actively used
 * them in the past ... For any new projects, use our latest models: 3.5
 * Flash-Lite or 3.8 Flash" (ai.google.dev/gemini-api/docs/models). A project
 * that never used 2.5 through the API gets a non-2xx from that model, and the
 * old code turned every non-2xx into the same "busy" sentence, hiding the real
 * status code. It now calls current GA free-tier models instead.
 *
 * Model choice (all "Free of charge" input+output in the Free Tier column of
 * ai.google.dev/gemini-api/docs/pricing, checked 2026-10-12):
 *   primary  gemini-3.8-flash      GA 2 Sep 2026, named by Google for new projects
 *   fallback gemini-3.6-flash      GA 21 Jul 2026
 *   fallback gemini-3.5-flash-lite GA 21 Jul 2026, thinking level "minimal"
 *
 * GEMINI_MODEL is an optional, non-secret override. When it is absent the
 * chain below is used, so no new Cloudflare variable is required.
 *
 * Diagnostics are safe by design: on an upstream failure the response carries
 * only the HTTP status and the model id, and the log line contains only the
 * status and the model id. The upstream body and the key are never read into a
 * log, a response or a file.
 */

const API_HOST = 'https://generativelanguage.googleapis.com/v1beta/models/';
const MODEL_CHAIN = ['gemini-3.8-flash', 'gemini-3.6-flash', 'gemini-3.5-flash-lite'];

// Only these statuses are worth trying the next model on. A 400 or 403 means
// the request or the key itself is wrong, and retrying just burns quota.
const FALLBACK_STATUSES = [404, 429, 503];

const MAX_USER_CHARS = 500;
const MAX_HISTORY_TURNS = 4;      // two question/answer pairs
const MAX_SYSTEM_CHARS = 6000;
const MAX_OUTPUT_TOKENS = 1024;   // leaves room for thinking tokens on 3.8/3.6
const MAX_OUTPUT_TOKENS_RETRY = 2048;
const REQUEST_TIMEOUT_MS = 25000;

const FRIENDLY_BUSY = 'AI service abhi available nahi hai. Thodi der baad try karein.';
const FRIENDLY_BLOCKED = 'Is topic par main help nahi kar sakta. Koi doosra sawaal poochein.';
const FRIENDLY_EMPTY = 'Is baar jawab nahi mila. Thoda aur detail dekar try karein.';

const HEADERS = {
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'no-store, no-cache, must-revalidate, private',
  'X-Robots-Tag': 'noindex, nofollow'
};

function reply(status, payload) {
  return new Response(JSON.stringify(payload), { status, headers: HEADERS });
}

function clamp(value, max) {
  const text = String(value == null ? '' : value);
  return text.length > max ? text.slice(0, max) : text;
}

function modelChain(env) {
  const override = clamp(env.GEMINI_MODEL || '', 80).trim();
  // Safe default: an unset, blank or malformed override just uses the chain.
  if (override && /^[a-zA-Z0-9._-]{2,80}$/.test(override)) {
    return [override, ...MODEL_CHAIN.filter((m) => m !== override)];
  }
  return MODEL_CHAIN;
}

async function askGemini(apiKey, model, payload, timeoutMs) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const result = await fetch(API_HOST + encodeURIComponent(model) + ':generateContent', {
      method: 'POST',
      headers: { 'x-goog-api-key': apiKey, 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
      signal: controller.signal
    });
    return { status: result.status, ok: result.ok, data: result.ok ? await result.json() : null };
  } finally {
    clearTimeout(timer);
  }
}

// Handles the shapes the API actually returns: missing content, several parts,
// a safety block, an empty candidate list, or prompt-level blocking.
function extractReply(data) {
  if (!data) return { text: '', blocked: false, finish: '' };
  const promptBlocked = data.promptFeedback && data.promptFeedback.blockReason;
  if (promptBlocked) return { text: '', blocked: true, finish: promptBlocked };
  const candidates = Array.isArray(data.candidates) ? data.candidates : [];
  if (!candidates.length) return { text: '', blocked: false, finish: '' };
  const candidate = candidates[0] || {};
  const finish = candidate.finishReason || '';
  const parts = candidate.content && Array.isArray(candidate.content.parts)
    ? candidate.content.parts : [];
  const text = parts.map((part) => (part && typeof part.text === 'string' ? part.text : '')).join('').trim();
  const blocked = finish === 'SAFETY' || finish === 'PROHIBITED_CONTENT' || finish === 'BLOCKLIST'
    || finish === 'SPII' || (candidate.safetyRatings || []).some((r) => r && r.blocked === true);
  return { text: blocked ? '' : text, blocked, finish };
}

export async function onRequestPost(context) {
  const { request, env } = context;

  const origin = request.headers.get('Origin');
  if (origin) {
    try {
      if (new URL(origin).host !== new URL(request.url).host) {
        return reply(403, { ok: false, reply: 'This form can only be used on MuftAI.' });
      }
    } catch {
      return reply(403, { ok: false, reply: 'This form can only be used on MuftAI.' });
    }
  }

  let body;
  try {
    const raw = await request.text();
    if (raw.length > 32768) {
      return reply(413, { ok: false, reply: 'Message bahut bada hai.' });
    }
    body = JSON.parse(raw);
  } catch {
    return reply(400, { ok: false, reply: 'Request padhi nahi ja saki.' });
  }
  if (!body || typeof body !== 'object' || !Array.isArray(body.messages)) {
    return reply(400, { ok: false, reply: 'Request theek nahi thi.' });
  }

  const system = body.messages.find((m) => m && m.role === 'system');
  const turns = body.messages.filter((m) => m && m.role !== 'system' && typeof m.content === 'string');
  if (!turns.length) {
    return reply(400, { ok: false, reply: 'Koi message nahi mila.' });
  }
  const lastUser = [...turns].reverse().find((m) => m.role === 'user' && m.content.trim());
  if (!lastUser) {
    return reply(400, { ok: false, reply: 'Koi message nahi mila.' });
  }
  if (lastUser.content.length > MAX_USER_CHARS) {
    return reply(400, {
      ok: false,
      reply: 'Message ' + MAX_USER_CHARS + ' characters se chhota karein.'
    });
  }

  // Quota protection: only the newest turns travel upstream.
  const recent = turns.slice(-MAX_HISTORY_TURNS).map((m) => ({
    role: m.role === 'assistant' ? 'model' : 'user',
    parts: [{ text: clamp(m.content, MAX_USER_CHARS) }]
  }));

  const apiKey = env.GEMINI_API_KEY;
  if (!apiKey) {
    return reply(503, { ok: false, reply: 'Server par API key set nahi hai.' });
  }

  // Gemini 3 dropped temperature/top_p/top_k and candidate_count, so the
  // generationConfig carries only a token budget.
  const makePayload = (maxTokens) => {
    const payload = {
      contents: recent,
      generationConfig: { maxOutputTokens: maxTokens }
    };
    if (system && typeof system.content === 'string' && system.content.trim()) {
      payload.systemInstruction = { parts: [{ text: clamp(system.content, MAX_SYSTEM_CHARS) }] };
    }
    return payload;
  };

  let lastStatus = 0;
  let lastModel = '';
  for (const model of modelChain(env)) {
    let attempt;
    try {
      attempt = await askGemini(apiKey, model, makePayload(MAX_OUTPUT_TOKENS), REQUEST_TIMEOUT_MS);
    } catch (error) {
      // A timeout or a dropped connection is not specific to one model.
      lastStatus = 0;
      lastModel = model;
      console.log('chat upstream error model=' + model + ' status=transport');
      continue;
    }

    lastStatus = attempt.status;
    lastModel = model;

    if (!attempt.ok) {
      // Status only. The upstream body is deliberately never read or logged.
      console.log('chat upstream status=' + attempt.status + ' model=' + model);
      if (FALLBACK_STATUSES.includes(attempt.status)) continue;
      return reply(502, {
        ok: false,
        reply: FRIENDLY_BUSY,
        upstream_status: attempt.status,
        model
      });
    }

    let result = extractReply(attempt.data);
    // Thinking models can spend the whole token budget before answering.
    // One retry with a larger budget rescues that case without touching the
    // fallback chain.
    if (!result.text && result.finish === 'MAX_TOKENS') {
      try {
        const retry = await askGemini(apiKey, model, makePayload(MAX_OUTPUT_TOKENS_RETRY), REQUEST_TIMEOUT_MS);
        if (retry.ok) {
          const second = extractReply(retry.data);
          if (second.text) result = second;
        }
      } catch {
        // Keep the first result; nothing useful to add here.
      }
    }

    if (result.text) {
      console.log('chat ok model=' + model + ' status=' + attempt.status);
      return reply(200, { ok: true, reply: result.text, model });
    }
    if (result.blocked) {
      console.log('chat blocked model=' + model);
      return reply(200, { ok: false, reply: FRIENDLY_BLOCKED, model });
    }
    console.log('chat empty model=' + model + ' finish=' + (result.finish || 'none'));
    return reply(200, { ok: false, reply: FRIENDLY_EMPTY, model });
  }

  console.log('chat all models failed status=' + lastStatus + ' model=' + lastModel);
  return reply(502, {
    ok: false,
    reply: FRIENDLY_BUSY,
    upstream_status: lastStatus || null,
    model: lastModel || null
  });
}