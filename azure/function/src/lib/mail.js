'use strict';
// Builds the Microsoft Graph message for a validated submission.

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function buildMessage(sub, { to, receivedAt = new Date() }) {
  const get = (n) => (sub.values.find((v) => v.name === n) || {}).value || '';
  const name = get('name');
  const email = get('email');
  const subject = `[Website] ${sub.title}: ${get('subject')}`.slice(0, 250);

  const rows = sub.values
    .filter((v) => v.value)
    .map((v) => `<tr><th style="text-align:left;vertical-align:top;padding:6px 16px 6px 0;color:#555;font-weight:600;white-space:nowrap">${esc(v.label)}</th>`
      + `<td style="padding:6px 0">${v.name === 'email' ? `<a href="mailto:${esc(v.value)}">${esc(v.value)}</a>` : esc(v.value).replace(/\n/g, '<br>')}</td></tr>`)
    .join('');
  const fileList = sub.files.length
    ? `<p style="margin:16px 0 0;color:#555">Bijlagen: ${sub.files.map((f) => esc(f.name)).join(', ')}</p>` : '';
  const when = receivedAt.toLocaleString('nl-BE', { timeZone: 'Europe/Brussels', dateStyle: 'long', timeStyle: 'short' });
  const meta = `Ontvangen op ${esc(when)} via ${esc(sub.page || 'de website')} (${sub.lang.toUpperCase()}). Beantwoorden gaat rechtstreeks naar ${esc(name)}.`;

  const html = `<div style="font-family:Segoe UI,Arial,sans-serif;font-size:14px;color:#16181B">`
    + `<h2 style="font-size:18px;margin:0 0 12px">${esc(sub.title)}</h2>`
    + `<table style="border-collapse:collapse">${rows}</table>${fileList}`
    + `<p style="margin:24px 0 0;font-size:12px;color:#777">${meta}</p></div>`;

  return {
    subject,
    body: { contentType: 'HTML', content: html },
    toRecipients: [{ emailAddress: { address: to } }],
    replyTo: [{ emailAddress: { address: email, name } }],
    attachments: sub.files.map((f) => ({
      '@odata.type': '#microsoft.graph.fileAttachment',
      name: f.name,
      contentType: f.type || 'application/octet-stream',
      contentBytes: Buffer.from(f.bytes).toString('base64'),
    })),
  };
}

module.exports = { buildMessage, esc };
