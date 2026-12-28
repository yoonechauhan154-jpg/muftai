/**
 * MuftAI feedback endpoint.
 *
 * Visitor feedback is forwarded to the site owner over Resend. Two Cloudflare
 * Pages Production variables are required and are read from `env` only:
 *   RESEND_API_KEY   Resend API key (never hard-coded, never logged)
 *   FEEDBACK_TO_EMAIL  the owner's inbox (never appears in any site file)
 *
 * If either is missing the visitor sees a friendly, generic message and can use
 * the Contact page instead. No email address or key is written to any response,
 * log or file.
 *
 * Exported handlers: POST only. Any other method is rejected by Pages itself
 * before this module runs.
 */

const RESEND_ENDPOINT = 'https://api.resend.com/emails';
const SENDER = 'MuftAI Feedback <onboarding@resend.dev>';
const TYPES = ['Problem', 'Complaint', 'Wrong information', 'Suggestion', 'Other'];
const MIN_MESSAGE = 10;
const MAX_MESSAGE = 2000;
const MAX_PAGE = 300;
const MAX_EMAIL = 254;
const MAX_BODY_BYTES = 8192;
// A real reader cannot fill the form in under this many milliseconds. Anything
// faster is a bot, and is dropped without a word.
const MIN_ELAPSED_MS = 3000;
const UNAVAILABLE = 'Feedback is temporarily unavailable. Please use the Contact page.';

const HEADERS = {
  'Content-Type': 'application/json; charset=utf-8',
  'Cache-Control': 'no-store, no-cache, must-revalidate, private',
  'X-Robots-Tag': 'noindex, nofollow'
};

function reply(status, payload) {
  return new Response(JSON.stringify(payload), { status, headers: HEADERS });
}

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

// Anything that reaches a header must be a single line: a newline would allow
// extra Subject or To headers to be injected.
function singleLine(value, maxLength) {
  return String(value == null ? '' : value).replace(/[\r\n]+/g, ' ').trim().slice(0, maxLength);
}

function pageLabel(raw) {
  const value = singleLine(raw, MAX_PAGE);
  if (!value) { return 'unknown page'; }
  try {
    const url = new URL(value, 'https://muftai.pages.dev');
    return (url.pathname + url.search).slice(0, MAX_PAGE) || '/';
  } catch {
    return value;
  }
}

function isEmail(value) {
  return /^[^\s@,;<>"\\]+@[^\s@.]+(\.[^\s@.]+)+$/.test(value) && value.length <= MAX_EMAIL;
}

export async function onRequestPost(context) {
  const { request, env } = context;

  // Same-origin only. A missing Origin (curl, the verifier) is allowed through;
  // a present but foreign Origin is not.
  const origin = request.headers.get('Origin');
  if (origin) {
    try {
      if (new URL(origin).host !== new URL(request.url).host) {
        return reply(403, { error: 'This form can only be used on MuftAI.' });
      }
    } catch {
      return reply(403, { error: 'This form can only be used on MuftAI.' });
    }
  }

  const declared = Number(request.headers.get('Content-Length') || '0');
  if (declared > MAX_BODY_BYTES) {
    return reply(413, { error: 'That message is too long to send.' });
  }

  let body;
  try {
    const raw = await request.text();
    if (raw.length > MAX_BODY_BYTES) {
      return reply(413, { error: 'That message is too long to send.' });
    }
    body = JSON.parse(raw);
  } catch {
    return reply(400, { error: 'The form could not be read. Please try again.' });
  }
  if (!body || typeof body !== 'object' || Array.isArray(body)) {
    return reply(400, { error: 'The form could not be read. Please try again.' });
  }

  // Anti-spam. Bots get the same friendly answer as a success, so the endpoint
  // gives nothing away, and no mail is sent.
  if (String(body.company == null ? '' : body.company).trim()) {
    return reply(200, { ok: true });
  }
  const elapsed = Number(body.elapsed);
  if (!Number.isFinite(elapsed) || elapsed < MIN_ELAPSED_MS) {
    return reply(200, { ok: true });
  }

  const type = singleLine(body.type, 40);
  if (!TYPES.includes(type)) {
    return reply(400, { error: 'Please choose what your feedback is about.' });
  }
  const message = String(body.message == null ? '' : body.message).trim();
  if (message.length < MIN_MESSAGE || message.length > MAX_MESSAGE) {
    return reply(400, { error: `Your message must be between ${MIN_MESSAGE} and ${MAX_MESSAGE} characters.` });
  }
  const replyTo = String(body.email == null ? '' : body.email).trim();
  if (replyTo && !isEmail(replyTo)) {
    return reply(400, { error: 'Please check the reply email address.' });
  }
  const page = pageLabel(body.page);

  const apiKey = env.RESEND_API_KEY;
  const to = env.FEEDBACK_TO_EMAIL;
  if (!apiKey || !to) {
    return reply(503, { error: UNAVAILABLE });
  }

  const html = `<p><strong>Type:</strong> ${escapeHtml(type)}<br>`
    + `<strong>Page:</strong> ${escapeHtml(page)}</p>`
    + `<p style="white-space:pre-wrap">${escapeHtml(message)}</p>`
    + `<p><strong>Reply email:</strong> ${replyTo ? escapeHtml(replyTo) : 'not provided'}</p>`;

  const payload = {
    from: SENDER,
    to: [String(to)],
    subject: `MuftAI feedback: ${type} - ${page}`,
    html
  };
  if (replyTo) { payload.reply_to = replyTo; }

  try {
    const result = await fetch(RESEND_ENDPOINT, {
      method: 'POST',
      headers: { Authorization: `Bearer ${apiKey}`, 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (!result.ok) {
      // No response body is read, logged or forwarded: it can echo the key.
      return reply(502, { error: UNAVAILABLE });
    }
  } catch {
    return reply(502, { error: UNAVAILABLE });
  }
  return reply(200, { ok: true });
}