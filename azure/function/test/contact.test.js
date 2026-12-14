'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const { handle, clientIp } = require('../src/lib/handler');
const { validate } = require('../src/lib/validate');
const { sendMail, resetTokenCache } = require('../src/lib/graph');

const ORIGIN = 'https://www.bpitconsulting.be';
const env = { ALLOWED_ORIGINS: `${ORIGIN},https://bpitconsulting.be`, MAIL_FROM: 'hello@bpitconsulting.be', MAIL_TO: 'hello@bpitconsulting.be' };
const T0 = 1_800_000_000_000;

function contactForm(extra = {}) {
  const fd = new FormData();
  const base = { form: 'contact', lang: 'nl', name: 'Jan Peeters', company: 'ACME', email: 'jan@example.com', phone: '', subject: 'Offerte Odoo', question: 'Hallo,\nkunnen we bellen?', website2: '', opened: String(T0 - 60_000), page: '/contact/' };
  for (const [k, v] of Object.entries({ ...base, ...extra })) if (v !== undefined) fd.append(k, v);
  return fd;
}

let ipCounter = 0;
function req(fd, { method = 'POST', origin = ORIGIN, ip } = {}) {
  const headers = new Headers({ origin, 'x-forwarded-for': ip || `10.0.0.${++ipCounter}:1234` });
  return { method, headers, formData: async () => fd };
}

function deps(sent = []) {
  return { env, now: () => T0, sendMail: async (from, msg) => { sent.push({ from, msg }); } };
}

test('sends a valid contact form with reply-to set to the visitor', async () => {
  const sent = [];
  const res = await handle(req(contactForm()), deps(sent));
  assert.equal(res.status, 200);
  assert.equal(res.headers['Access-Control-Allow-Origin'], ORIGIN);
  assert.equal(sent.length, 1);
  assert.equal(sent[0].from, 'hello@bpitconsulting.be');
  const m = sent[0].msg;
  assert.equal(m.subject, '[Website] Contactformulier: Offerte Odoo');
  assert.deepEqual(m.replyTo, [{ emailAddress: { address: 'jan@example.com', name: 'Jan Peeters' } }]);
  assert.equal(m.toRecipients[0].emailAddress.address, 'hello@bpitconsulting.be');
  assert.match(m.body.content, /kunnen we bellen\?/);
  assert.match(m.body.content, /Hallo,<br>kunnen/);
});

test('escapes HTML in the mail', async () => {
  const sent = [];
  await handle(req(contactForm({ question: '<script>alert(1)</script>' })), deps(sent));
  assert.doesNotMatch(sent[0].msg.body.content, /<script>/);
  assert.match(sent[0].msg.body.content, /&lt;script&gt;/);
});

test('rejects other origins', async () => {
  const sent = [];
  const res = await handle(req(contactForm(), { origin: 'https://evil.example' }), deps(sent));
  assert.equal(res.status, 403);
  assert.equal(res.headers['Access-Control-Allow-Origin'], undefined);
  assert.equal(sent.length, 0);
});

test('answers the CORS preflight', async () => {
  const res = await handle(req(null, { method: 'OPTIONS' }), deps());
  assert.equal(res.status, 204);
  assert.equal(res.headers['Access-Control-Allow-Methods'], 'POST, OPTIONS');
});

test('honeypot and too-fast submissions are accepted but not sent', async () => {
  const sent = [];
  assert.equal((await handle(req(contactForm({ website2: 'http://spam' })), deps(sent))).status, 200);
  assert.equal((await handle(req(contactForm({ opened: String(T0 - 500) })), deps(sent))).status, 200);
  assert.equal(sent.length, 0);
});

test('validation errors in the language of the page', async () => {
  let res = await handle(req(contactForm({ email: 'geen-adres' })), deps());
  assert.equal(res.status, 400);
  assert.equal(res.jsonBody.error, 'Vul een geldig e-mailadres in');
  res = await handle(req(contactForm({ lang: 'en', subject: '' })), deps());
  assert.equal(res.jsonBody.error, 'Please fill in "Subject"');
  res = await handle(req(contactForm({ form: 'other' })), deps());
  assert.equal(res.status, 400);
});

test('no header injection through single-line fields', () => {
  const r = validate({ form: 'contact', name: 'a\nBcc: x@y.z', email: 'a@b.be', subject: 's', question: 'q' }, [], T0);
  assert.ok(r.error);
});

test('rate limit per IP address', async () => {
  const d = deps();
  const codes = [];
  for (let i = 0; i < 6; i++) codes.push((await handle(req(contactForm(), { ip: '203.0.113.9' }), d)).status);
  assert.deepEqual(codes, [200, 200, 200, 200, 200, 429]);
});

test('3D print form sends attachments, checks type and size', async () => {
  const fd = contactForm({ form: 'print', question: undefined, company: undefined, address: 'Menenstraat 1, 8560 Wevelgem', customer: 'Particulier', color: 'Zwart', filament: 'PLA', notes: '2 stuks' });
  fd.append('files', new File([new Uint8Array([1, 2, 3])], 'onderdeel.stl', { type: 'model/stl' }));
  const sent = [];
  const res = await handle(req(fd), deps(sent));
  assert.equal(res.status, 200, JSON.stringify(res.jsonBody));
  const a = sent[0].msg.attachments;
  assert.equal(a.length, 1);
  assert.equal(a[0].name, 'onderdeel.stl');
  assert.equal(a[0].contentBytes, Buffer.from([1, 2, 3]).toString('base64'));
  assert.match(sent[0].msg.subject, /^\[Website\] 3D-print aanvraag: /);

  const bad = contactForm({ form: 'print', address: 'x' });
  bad.append('files', new File(['MZ'], 'virus.exe'));
  assert.match((await handle(req(bad), deps())).jsonBody.error, /virus\.exe/);

  const big = contactForm({ form: 'print', address: 'x' });
  big.append('files', new File([new Uint8Array(3.5 * 1024 * 1024)], 'groot.stl'));
  assert.match((await handle(req(big), deps())).jsonBody.error, /3 MB/);
});

test('contact form does not accept attachments', async () => {
  const fd = contactForm();
  fd.append('files', new File(['x'], 'a.stl'));
  assert.equal((await handle(req(fd), deps())).status, 400);
});

test('Graph failure gives 502 so the site falls back to e-mail', async () => {
  const res = await handle(req(contactForm()), { ...deps(), sendMail: async () => { throw new Error('boom'); } });
  assert.equal(res.status, 502);
});

test('DRY_RUN does not send', async () => {
  const sent = [];
  const res = await handle(req(contactForm()), { ...deps(sent), env: { ...env, DRY_RUN: '1' } });
  assert.equal(res.status, 200);
  assert.equal(sent.length, 0);
});

test('clientIp strips the port', () => {
  assert.equal(clientIp(new Headers({ 'x-forwarded-for': '198.51.100.4:51234, 10.0.0.1' })), '198.51.100.4');
  assert.equal(clientIp(new Headers({ 'x-forwarded-for': '2001:db8::1' })), '2001:db8::1');
});

test('Graph: managed identity token, then sendMail', async () => {
  resetTokenCache();
  const calls = [];
  const fake = async (url, opts = {}) => {
    calls.push({ url, opts });
    if (url.startsWith('http://mi')) return new Response(JSON.stringify({ access_token: 'tok', expires_on: String(Math.floor(Date.now() / 1000) + 3600) }));
    return new Response(null, { status: 202 });
  };
  await sendMail('hello@bpitconsulting.be', { subject: 's' }, { IDENTITY_ENDPOINT: 'http://mi/token', IDENTITY_HEADER: 'h' }, fake);
  assert.match(calls[0].url, /resource=https%3A%2F%2Fgraph\.microsoft\.com/);
  assert.equal(calls[0].opts.headers['X-IDENTITY-HEADER'], 'h');
  assert.equal(calls[1].url, 'https://graph.microsoft.com/v1.0/users/hello%40bpitconsulting.be/sendMail');
  assert.equal(calls[1].opts.headers.Authorization, 'Bearer tok');
  assert.equal(JSON.parse(calls[1].opts.body).saveToSentItems, false);
});

test('Graph: app registration secret is used when set', async () => {
  resetTokenCache();
  const calls = [];
  const fake = async (url, opts = {}) => {
    calls.push({ url, opts });
    if (url.includes('login.microsoftonline.com')) return new Response(JSON.stringify({ access_token: 't2', expires_in: 3599 }));
    return new Response('forbidden', { status: 403 });
  };
  await assert.rejects(sendMail('hello@bpitconsulting.be', {}, { GRAPH_TENANT_ID: 'tid', GRAPH_CLIENT_ID: 'cid', GRAPH_CLIENT_SECRET: 's' }, fake), /sendMail failed: 403/);
  assert.match(calls[0].url, /\/tid\/oauth2\/v2\.0\/token$/);
  assert.match(String(calls[0].opts.body), /grant_type=client_credentials/);
});
