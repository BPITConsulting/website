#!/usr/bin/env bash
# Sends a test message through the deployed function, as the website would.
#   ./test-endpoint.sh https://func-bpitconsulting-contact.azurewebsites.net/api/contact
set -euo pipefail
URL="${1:?endpoint URL}"
ORIGIN="${ORIGIN:-https://www.bpitconsulting.be}"
curl -sS -X POST "$URL" -H "Origin: $ORIGIN" \
  -F form=contact -F lang=nl -F page=/contact/ -F website2= -F "opened=$(( $(date +%s) * 1000 - 60000 ))" \
  -F name="Test" -F email="${REPLY_TO:-noreply@bpitconsulting.be}" -F subject="Test van het contactformulier" \
  -F question="Dit is een test vanuit test-endpoint.sh op $(date)." \
  -w "\nHTTP %{http_code}\n"
