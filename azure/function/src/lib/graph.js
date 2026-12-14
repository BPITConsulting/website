'use strict';
// Sends mail with Microsoft Graph. The token comes from the Function App's managed
// identity, or from an app registration when GRAPH_CLIENT_SECRET is set.
// Exchange RBAC for Applications limits which mailbox it may send from.

let cached = null; // { token, expires }

async function getToken(env = process.env, fetchFn = fetch) {
  if (cached && cached.expires > Date.now() + 5 * 60 * 1000) return cached.token;
  let res;
  if (env.GRAPH_CLIENT_SECRET) {
    res = await fetchFn(`https://login.microsoftonline.com/${encodeURIComponent(env.GRAPH_TENANT_ID)}/oauth2/v2.0/token`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({
        client_id: env.GRAPH_CLIENT_ID,
        client_secret: env.GRAPH_CLIENT_SECRET,
        scope: 'https://graph.microsoft.com/.default',
        grant_type: 'client_credentials',
      }),
    });
  } else if (env.IDENTITY_ENDPOINT) {
    const url = `${env.IDENTITY_ENDPOINT}?resource=${encodeURIComponent('https://graph.microsoft.com')}&api-version=2019-08-01`;
    res = await fetchFn(url, { headers: { 'X-IDENTITY-HEADER': env.IDENTITY_HEADER } });
  } else {
    throw new Error('No managed identity and no GRAPH_CLIENT_SECRET configured');
  }
  if (!res.ok) throw new Error(`Token request failed: ${res.status} ${(await res.text()).slice(0, 300)}`);
  const j = await res.json();
  const lifetime = Number(j.expires_in) ? Number(j.expires_in) * 1000 : Number(j.expires_on) * 1000 - Date.now();
  cached = { token: j.access_token, expires: Date.now() + (lifetime || 30 * 60 * 1000) };
  return cached.token;
}

async function sendMail(from, message, env = process.env, fetchFn = fetch) {
  const token = await getToken(env, fetchFn);
  const res = await fetchFn(`https://graph.microsoft.com/v1.0/users/${encodeURIComponent(from)}/sendMail`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, saveToSentItems: false }),
  });
  if (res.status !== 202) throw new Error(`sendMail failed: ${res.status} ${(await res.text()).slice(0, 500)}`);
}

function resetTokenCache() { cached = null; }

module.exports = { getToken, sendMail, resetTokenCache };
