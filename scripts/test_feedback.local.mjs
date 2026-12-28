/* Local tests for functions/api/feedback.js. No real email is ever sent:
   global fetch is replaced with a recorder before the module is imported. */
import assert from 'node:assert/strict';
import test from 'node:test';

const calls = [];
globalThis.fetch = async (url, init) => {
  calls.push({ url, init });
  return {
    ok: true,
    status: 200,
    async json() { return { id: 'test-id' }; }
  };
};

const { onRequestPost } = await import('../functions/api/feedback.js');
const module = await import('../functions/api/feedback.js');

const HOST = 'https://muftai.pages.dev';
const GOOD_ENV = { RESEND_API_KEY: 're_test_key_not_a_secret', FEEDBACK_TO_EMAIL: 'owner@example.test' };

function post(body, { env = GOOD_ENV, origin = HOST, length } = {}) {
  const headers = { 'Content-Type': 'application/json' };
  if (origin) headers.Origin = origin;
  if (length) headers['Content-Length'] = String(length);
  const raw = typeof body === 'string' ? body : JSON.stringify(body);
  return onRequestPost({
    request: new Request(HOST + '/api/feedback', { method: 'POST', headers, body: raw }),
    env
  });
}

const valid = {
  type: 'Wrong information',
  message: 'The free credit count on this page does not match the official page.',
  email: 'reader@example.test',
  page: '/tools/kling-ai?utm_source=x',
  company: '',
  elapsed: 9000
};

test('valid feedback is emailed once and answers 200', async () => {
  calls.length = 0;
  const res = await post(valid);
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true });
  assert.equal(calls.length, 1, 'exactly one Resend call');
  const payload = JSON.parse(calls[0].init.body);
  assert.equal(payload.to[0], 'owner@example.test');
  assert.equal(payload.subject, 'MuftAI feedback: Wrong information - /tools/kling-ai?utm_source=x');
  assert.equal(payload.reply_to, 'reader@example.test');
  assert.ok(!payload.html.includes('<script'), 'body is escaped');
});

test('optional reply email is omitted when blank', async () => {
  calls.length = 0;
  const res = await post({ ...valid, email: '' });
  assert.equal(res.status, 200);
  assert.equal('reply_to' in JSON.parse(calls[0].init.body), false);
});

test('invalid payload returns 400 and sends nothing', async () => {
  calls.length = 0;
  const res = await post({ ...valid, type: 'Not A Real Type' });
  assert.equal(res.status, 400);
  assert.equal(calls.length, 0, 'no email sent');
  const short = await post({ ...valid, message: 'too short' });
  assert.equal(short.status, 400);
  const long = await post({ ...valid, message: 'x'.repeat(2001) });
  assert.equal(long.status, 400);
  const badEmail = await post({ ...valid, email: 'not-an-email' });
  assert.equal(badEmail.status, 400);
  const broken = await post('{not json', { length: 9 });
  assert.equal(broken.status, 400);
  assert.equal(calls.length, 0, 'still nothing sent');
});

test('oversized body is rejected before parsing', async () => {
  calls.length = 0;
  const res = await post({ ...valid, message: 'x'.repeat(9000) }, { length: 9000 });
  assert.equal(res.status, 413);
  assert.equal(calls.length, 0);
});

test('honeypot post is dropped silently', async () => {
  calls.length = 0;
  const res = await post({ ...valid, company: 'spam-co' });
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true });
  assert.equal(calls.length, 0, 'honeypot never reaches Resend');
});

test('too-fast post is dropped silently', async () => {
  calls.length = 0;
  for (const elapsed of [0, 1200, undefined, 'fast']) {
    const res = await post({ ...valid, elapsed });
    assert.equal(res.status, 200);
  }
  assert.equal(calls.length, 0, 'a too-fast form never reaches Resend');
});

test('wrong method is rejected by Pages because no handler is exported', () => {
  assert.equal(typeof onRequestPost, 'function');
  assert.equal(module.onRequestGet, undefined, 'GET must not be exported');
  assert.equal(module.onRequest, undefined, 'no catch-all handler');
  assert.equal(module.onRequestPut, undefined);
  assert.equal(module.onRequestDelete, undefined);
});

test('missing environment variables return a friendly generic error', async () => {
  calls.length = 0;
  for (const env of [{}, { RESEND_API_KEY: 're_x' }, { FEEDBACK_TO_EMAIL: 'a@b.test' }]) {
    const res = await post(valid, { env });
    assert.equal(res.status, 503);
    assert.deepEqual(await res.json(), {
      error: 'Feedback is temporarily unavailable. Please use the Contact page.'
    });
  }
  assert.equal(calls.length, 0, 'no email sent without configuration');
});

test('cross-origin posts are refused', async () => {
  calls.length = 0;
  const res = await post(valid, { origin: 'https://evil.example' });
  assert.equal(res.status, 403);
  assert.equal(calls.length, 0);
});

test('header injection through the subject is impossible', async () => {
  calls.length = 0;
  const res = await post({ ...valid, page: '/x\r\nBcc: someone@example.test' });
  assert.equal(res.status, 200);
  const payload = JSON.parse(calls[0].init.body);
  assert.ok(!/[\r\n]/.test(payload.subject), 'subject stays a single line');
  assert.equal(payload.to.length, 1);
});

test('a Resend failure answers 502 without leaking the response body', async () => {
  calls.length = 0;
  globalThis.fetch = async () => ({ ok: false, status: 401, async json() { return { secret: 're_leak' }; } });
  const res = await post(valid);
  assert.equal(res.status, 502);
  const text = JSON.stringify(await res.json());
  assert.ok(!text.includes('re_leak'));
});