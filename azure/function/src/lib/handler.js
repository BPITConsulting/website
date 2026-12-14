'use strict';
// The HTTP logic, separate from the Azure Functions runtime so it can be tested.
const { validate } = require('./validate');
const { buildMessage } = require('./mail');
const { messages } = require('./messages');
const { createLimiter } = require('./ratelimit');

const MAX_BODY = 4.5 * 1024 * 1024;
const limiter = createLimiter();

function origins(env) {
  return String(env.ALLOWED_ORIGINS || '').split(',').map((s) => s.trim().replace(/\/$/, '')).filter(Boolean);
}

function corsHeaders(origin, env) {
  const allowed = origins(env);
  const h = { Vary: 'Origin', 'X-Content-Type-Options': 'nosniff' };
  if (origin && allowed.includes(origin)) {
    h['Access-Control-Allow-Origin'] = origin;
    h['Access-Control-Allow-Methods'] = 'POST, OPTIONS';
    h['Access-Control-Allow-Headers'] = 'Content-Type, Accept';
    h['Access-Control-Max-Age'] = '86400';
  }
  return h;
}

function clientIp(headers) {
  const xff = headers.get('x-forwarded-for') || headers.get('x-client-ip') || '';
  const first = xff.split(',')[0].trim();
  // "1.2.3.4:5678" → "1.2.3.4" (IPv6 addresses keep their colons)
  return /^\d+\.\d+\.\d+\.\d+:\d+$/.test(first) ? first.replace(/:\d+$/, '') : first || 'unknown';
}

/**
 * req: { method, headers: Headers-like, formData(): Promise<FormData> }
 * deps: { env, sendMail(from, message), log, now() }
 */
async function handle(req, deps) {
  const { env, log = () => {}, now = () => Date.now() } = deps;
  const origin = (req.headers.get('origin') || '').replace(/\/$/, '');
  const headers = corsHeaders(origin, env);
  const json = (status, body) => ({ status, headers: { ...headers, 'Content-Type': 'application/json' }, jsonBody: body });

  if (req.method === 'OPTIONS') return { status: 204, headers };
  if (req.method !== 'POST') return json(405, { error: 'Method not allowed' });
  if (!origins(env).includes(origin)) return json(403, { error: 'Origin not allowed' });

  const length = Number(req.headers.get('content-length') || 0);
  if (length > MAX_BODY) return json(413, { error: messages('nl').body });

  let data;
  try { data = await req.formData(); } catch { return json(400, { error: 'Invalid form data' }); }

  const fields = {};
  const files = [];
  for (const [key, value] of data.entries()) {
    if (typeof value === 'string') { if (!(key in fields)) fields[key] = value; }
    else if (value && typeof value.arrayBuffer === 'function' && value.size > 0) {
      files.push({ name: String(value.name || 'bestand').replace(/[\\/\r\n]/g, '_').slice(0, 120), type: value.type, size: value.size, file: value });
    }
  }
  const m = messages(fields.lang);

  if (!limiter(clientIp(req.headers), now())) return json(429, { error: m.rate });

  const sub = validate(fields, files, now());
  if (sub.spam) { log(`Dropped as spam (${sub.reason})`); return json(200, { ok: true }); }
  if (sub.error) return json(400, { error: sub.error });

  for (const f of sub.files) f.bytes = new Uint8Array(await f.file.arrayBuffer());
  const message = buildMessage(sub, { to: env.MAIL_TO || env.MAIL_FROM, receivedAt: new Date(now()) });

  if (env.DRY_RUN === '1') { log(`DRY_RUN: would send "${message.subject}" with ${message.attachments.length} attachment(s)`); return json(200, { ok: true, dryRun: true }); }
  try {
    await deps.sendMail(env.MAIL_FROM, message);
  } catch (err) {
    log(`Sending failed: ${err.message}`, 'error');
    return json(502, { error: 'Sending failed' });
  }
  log(`Sent ${sub.form} form (${sub.lang}), ${sub.files.length} attachment(s)`);
  return json(200, { ok: true });
}

module.exports = { handle, clientIp, corsHeaders };
