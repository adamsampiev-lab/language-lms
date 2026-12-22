#!/usr/bin/env bash
# Makes one account the admin: the person who sees every student, answers
# tutor requests and moves students between tutors. Run it in Cloud Shell
# after the deploy; running it again changes nothing.
#
#   bash make-admin.sh                  the email you use in Cloud Shell
#   bash make-admin.sh name@mail.com    another account of the app
#
# The app can't do this itself on purpose: no one can make themselves admin
# from a browser.
set -euo pipefail
PROJECT="${PROJECT:-cay-turkce}"
EMAIL="${1:-$(gcloud config get-value account 2>/dev/null)}"
if [ -z "$EMAIL" ]; then
  echo "Which email? Run: bash make-admin.sh name@mail.com"
  exit 1
fi
TOKEN="$(gcloud auth print-access-token)"

UID_FOUND="$(curl -sS -X POST "https://identitytoolkit.googleapis.com/v1/projects/$PROJECT/accounts:query" \
  -H "Authorization: Bearer $TOKEN" -H "x-goog-user-project: $PROJECT" -H "Content-Type: application/json" \
  -d "$(EMAIL="$EMAIL" python3 -c 'import json, os; print(json.dumps({"returnUserInfo": True, "expression": [{"email": os.environ["EMAIL"].lower()}]}))')" |
  python3 -c '
import json, sys
d = json.load(sys.stdin)
if "error" in d:
    sys.exit("Google answered: " + d["error"].get("message", str(d["error"])))
print(next((u["localId"] for u in d.get("userInfo", [])), ""))')"

if [ -z "$UID_FOUND" ]; then
  echo
  echo "The app has no account with the email $EMAIL."
  echo "Use the email you sign in to Çay & Türkçe with: bash make-admin.sh name@mail.com"
  exit 1
fi

CODE="$(curl -sS -o /tmp/make-admin.json -w '%{http_code}' -X PATCH \
  "https://firestore.googleapis.com/v1/projects/$PROJECT/databases/(default)/documents/admins/$UID_FOUND?updateMask.fieldPaths=email" \
  -H "Authorization: Bearer $TOKEN" -H "x-goog-user-project: $PROJECT" -H "Content-Type: application/json" \
  -d "$(EMAIL="$EMAIL" python3 -c 'import json, os; print(json.dumps({"fields": {"email": {"stringValue": os.environ["EMAIL"]}}}))')")"
if [ "$CODE" != 200 ]; then
  echo "Could not save (HTTP $CODE):"
  cat /tmp/make-admin.json
  exit 1
fi
echo
echo "Done: $EMAIL is the admin of Çay & Türkçe. Reload the app to see it."
