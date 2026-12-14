#!/usr/bin/env bash
# Builds the Azure resources and deploys the contact form function.
# Run it in Azure Cloud Shell (Bash) from the azure/ folder of the repo:
#   git clone https://github.com/BPITConsulting/website.git && cd website/azure && ./deploy.sh
# Running it again is safe: it updates the resources and redeploys the code.
set -euo pipefail

RG="${RG:-rg-bpitconsulting-contact}"
LOCATION="${LOCATION:-westeurope}"
NAME="${NAME:-func-bpitconsulting-contact}"
# MAIL_FROM must be the primary address of the mailbox (hello@bpitconsulting.be is an alias of it).
MAIL_FROM="${MAIL_FROM:-${MAIL:-hello@bpit.consulting}}"
MAIL_TO="${MAIL_TO:-hello@bpitconsulting.be}"
cd "$(dirname "$0")"

echo "Subscription: $(az account show --query name -o tsv)"
if ! az functionapp list-flexconsumption-locations --query "[].name" -o tsv | tr -d ' ' | grep -qix "${LOCATION// /}"; then
  echo "Flex Consumption is not available in $LOCATION. Choose another region: LOCATION=northeurope ./deploy.sh" >&2
  exit 1
fi

az provider register --namespace Microsoft.Web --wait >/dev/null
az provider register --namespace Microsoft.OperationalInsights --wait >/dev/null
az group create -n "$RG" -l "$LOCATION" -o none

echo "Deploying resources (a few minutes)…"
read -r ENDPOINT PRINCIPAL < <(az deployment group create -g "$RG" -n contact-form \
  -f infra/main.bicep -p functionAppName="$NAME" mailFrom="$MAIL_FROM" mailTo="$MAIL_TO" \
  --query "[properties.outputs.endpoint.value, properties.outputs.principalId.value]" -o tsv | paste -sd' ')

echo "Packaging the function…"
TMP="$(mktemp -d)"
cp -r function/. "$TMP/"
rm -rf "$TMP/node_modules" "$TMP/test" "$TMP"/local.settings*.json
(cd "$TMP" && npm ci --omit=dev --no-audit --no-fund >/dev/null && zip -qr "$TMP.zip" .)

echo "Uploading the code…"
# The storage role of the new identity can take a minute to apply: retry a few times.
for i in 1 2 3 4 5; do
  if az functionapp deployment source config-zip -g "$RG" -n "$NAME" --src "$TMP.zip" -o none; then break; fi
  [ "$i" = 5 ] && exit 1
  echo "Retrying in 30 s…"; sleep 30
done
rm -rf "$TMP" "$TMP.zip"
APPID="$(az ad sp show --id "$PRINCIPAL" --query appId -o tsv)"

cat <<MSG

Done.
  Endpoint:            $ENDPOINT
  Managed identity:    object id $PRINCIPAL, app id $APPID

Next: allow the function to send from $MAIL_FROM (once), in PowerShell without profile (type pwsh -NoProfile):
  ./setup-mail.ps1 -PrincipalId $PRINCIPAL -AppId $APPID -Mailbox $MAIL_FROM

Then test it:
  ./test-endpoint.sh $ENDPOINT
MSG
