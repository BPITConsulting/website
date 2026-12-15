# Contact form backend

An Azure Function that receives the contact and 3D-print forms of www.bpitconsulting.be
and mails them to `hello@bpitconsulting.be` through Microsoft Graph. Same idea as the
form on matchpuls.be.

```
Website form ──POST (multipart)──▶ Azure Function /api/contact ──Graph sendMail──▶ hello@bpitconsulting.be
                                     managed identity, Exchange RBAC: this one mailbox only
```

- **No secrets.** The Function App uses its managed identity for its storage and for
  Microsoft Graph. Exchange Online *RBAC for Applications* allows it to send from
  `hello@bpitconsulting.be` and from no other mailbox. Do **not** grant `Mail.Send` in
  Entra ID: that would cover every mailbox.
- **Reply goes to the visitor.** The mail comes from hello@, with *Reply-To* set to the
  address the visitor filled in. No mail is sent to the visitor, so the form cannot be
  used to send mail to others.
- **Spam:** an invisible honeypot field, a minimum fill-in time of 3 s, an origin check
  (only the website), at most 5 messages per IP address per 10 minutes, and length limits
  on every field. Single-line fields may not contain line breaks.
- **3D-print files:** at most 3 files, 3 MB together (Graph allows 4 MB per message),
  STL, 3MF, STEP, OBJ, ZIP, PNG, JPG or PDF.
- **Fallback:** if the function cannot be reached or Graph fails, the website opens the
  visitor's e-mail app with a pre-filled message, as before.
- **Cost:** Flex Consumption, billed per execution. A contact form stays well within the
  free grant. Logs: Application Insights with a 0.1 GB daily cap.

## Files

| Path | What |
|---|---|
| `function/src/functions/contact.js` | HTTP trigger `POST /api/contact` |
| `function/src/lib/handler.js` | CORS, origin check, rate limit, spam check, sending |
| `function/src/lib/forms.js` | Fields per form (`contact`, `print`) and file rules |
| `function/src/lib/validate.js`, `messages.js` | Validation, error messages in NL/EN |
| `function/src/lib/mail.js` | The e-mail (HTML, Reply-To, attachments) |
| `function/src/lib/graph.js` | Token (managed identity, or app registration) and `sendMail` |
| `function/test/` | Tests: `cd function && npm test` |
| `infra/main.bicep` | Storage, Log Analytics, Application Insights, Flex Consumption plan, Function App |
| `deploy.sh` | Creates or updates everything and deploys the code |
| `setup-mail.ps1` | Exchange RBAC: lets the function send from hello@ only |
| `test-endpoint.sh` | Sends a test message |

## Installing (once)

Everything runs in **Azure Cloud Shell** (portal.azure.com, the `>_` icon), which has
the Azure CLI, Node.js and the Exchange Online module.

1. **Resources and code** (Bash):
   ```bash
   git clone https://github.com/BPITConsulting/website.git
   cd website/azure && ./deploy.sh
   ```
   Options: `RG=…`, `LOCATION=…` (default `westeurope`), `NAME=…` (default
   `func-bpitconsulting-contact`, must be globally unique), `MAIL_FROM=…` (default
   `hello@bpit.consulting`: the primary address of the mailbox, Graph cannot send from an
   alias) and `MAIL_TO=…` (default `hello@bpitconsulting.be`). At the end it
   prints the endpoint and the managed identity id.

2. **Mail permission** (PowerShell without profile: type `pwsh -NoProfile`), as an Exchange administrator:
   ```powershell
   ./setup-mail.ps1 -PrincipalId <object id> -AppId <app id> -Mailbox hello@bpitconsulting.be
   ```
   The Cloud Shell profile loads the Az module, which clashes with the Exchange module
   (`Microsoft.OData.Core`); hence `-NoProfile`. Add `-Device` if signing in fails.
   Add `-CreateSharedMailbox` if hello@ does not exist yet (a shared mailbox needs no
   licence). The check at the end must show `InScope: True`. It can take a few minutes
   (up to an hour) before sending works.

3. **Test** (Bash):
   ```bash
   ./test-endpoint.sh https://func-bpitconsulting-contact.azurewebsites.net/api/contact
   ```
   `HTTP 200` and a mail in hello@ means it works. `HTTP 502`: see the logs
   (Function App → Log stream, or Application Insights); usually the permission from
   step 2 has not applied yet.

4. **Connect the website:** `CONTACT_ENDPOINT` in `tools/build.py` holds the endpoint
   (connected since December 2026). The forms then send directly, and the 3D-print form has a file field.

To update the code later, run `./deploy.sh` again.

### Live setup (December 2026)

- Sender: `hello@bpit.consulting` (the mailbox; `hello@bpitconsulting.be` is an alias), recipient `hello@bpitconsulting.be`.
- Exchange RBAC was set for both the managed identity and an app registration
  (`bpitconsulting-contact-form`). When the `GRAPH_*` app settings exist, the function uses the app registration.
- Permissions took about 2 hours to apply after `setup-mail.ps1`; until then Graph answers 403 `ErrorAccessDenied`.

### If RBAC for Applications refuses the managed identity

Use an app registration instead: create one in Entra ID (no API permissions), a client
secret, run `setup-mail.ps1` with its app id and *enterprise application* object id, and add the app
settings `GRAPH_TENANT_ID`, `GRAPH_CLIENT_ID` and `GRAPH_CLIENT_SECRET` to the Function
App. `graph.js` uses those when they are set.

## Running locally

```bash
cd function && npm install && npm test
cp local.settings.example.json local.settings.json   # DRY_RUN=1: logs instead of sending
func start                                           # Azure Functions Core Tools
```
