'use strict';
const { FORMS } = require('./forms');
const { messages, label } = require('./messages');

const EMAIL = /^[^\s@<>()",;:]+@[^\s@<>()",;:]+\.[a-z]{2,}$/i;
const MIN_FILL_MS = 3000; // faster than this is a bot

/**
 * Checks a submission. `fields` maps names to strings, `files` is a list of
 * { name, type, size, bytes }. Returns one of:
 *   { spam: true }                       silently accept and drop
 *   { error: '...' }                     show this to the visitor (HTTP 400)
 *   { form, lang, values, files }        send it
 */
function validate(fields, files, now = Date.now()) {
  const lang = fields.lang === 'en' ? 'en' : 'nl';
  const m = messages(lang);

  // Honeypot: a field people don't see, bots fill it in.
  if ((fields.website2 || '').trim()) return { spam: true, reason: 'honeypot' };
  const opened = Number(fields.opened);
  if (Number.isFinite(opened) && opened > 0 && now - opened < MIN_FILL_MS) return { spam: true, reason: 'too fast' };

  const form = FORMS[fields.form];
  if (!form) return { error: m.form };

  const values = [];
  for (const f of form.fields) {
    const v = String(fields[f.name] ?? '').replace(/\r\n?/g, '\n').trim();
    if (f.required && !v) return { error: m.required(label(f, lang)) };
    if (v.length > f.max) return { error: m.tooLong(label(f, lang), f.max) };
    if (v && f.type === 'email' && !EMAIL.test(v)) return { error: m.email };
    if (!f.multiline && /\n/.test(v)) return { error: m.required(label(f, lang)) };
    values.push({ name: f.name, label: f.label, value: v, multiline: !!f.multiline });
  }

  const sent = (files || []).filter((x) => x && x.size > 0);
  if (sent.length && !form.files) return { error: m.form };
  if (form.files && sent.length) {
    const rule = form.files;
    if (sent.length > rule.maxCount) return { error: m.tooMany(rule.maxCount) };
    const total = sent.reduce((n, x) => n + x.size, 0);
    if (total > rule.maxTotalBytes) return { error: m.tooBig(Math.round(rule.maxTotalBytes / 1048576)) };
    for (const x of sent) {
      const ext = String(x.name).toLowerCase().split('.').pop();
      if (!rule.extensions.includes(ext)) return { error: m.fileType(x.name, rule.extensions.join(', ')) };
    }
  }

  return { form: fields.form, title: form.title, lang, values, files: sent, page: String(fields.page || '').slice(0, 200) };
}

module.exports = { validate, MIN_FILL_MS };
