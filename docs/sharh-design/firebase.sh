#!/bin/bash
# Puts the three Sharh designs on their own Hosting address inside an existing Firebase project.
# Run in Cloud Shell. Other sites of the project are not touched.
set -e
P=${1:-adams-edu-solutions}
SRC=https://raw.githubusercontent.com/adamsampiev-lab/language-lms/claude/project-thread-2f40ks/docs/sharh-design
export npm_config_cache=/tmp/npm-cache   # the home folder of Cloud Shell is small
F="npx -y firebase-tools@latest"
D=/tmp/sharh-design
rm -rf "$D"; mkdir -p "$D/public"; cd "$D"
for f in index grafit biblioteka medina; do curl -fsSL "$SRC/$f.html" -o "public/$f.html"; done
$F projects:list >/dev/null 2>&1 || $F login --no-localhost
LIST=$($F hosting:sites:list --project "$P")
SITE=
for s in sharh-app sharh-design sharh-arabic adams-sharh; do
  if grep -q "sites/$s\b\|[^a-z0-9-]$s[^a-z0-9-]" <<<"$LIST"; then SITE=$s; break; fi
done
if [ -z "$SITE" ]; then
  for s in sharh-app sharh-design sharh-arabic adams-sharh; do
    if $F hosting:sites:create "$s" --project "$P" --non-interactive; then SITE=$s; break; fi
  done
fi
[ -n "$SITE" ] || { echo "Не удалось создать адрес. Пришлите этот текст Claude."; exit 1; }
cat > firebase.json <<J
{"hosting":{"site":"$SITE","public":"public","headers":[{"source":"**","headers":[{"key":"X-Robots-Tag","value":"noindex"},{"key":"Cache-Control","value":"no-cache"}]}]}}
J
$F deploy --only hosting --project "$P" --non-interactive
echo; echo "ГОТОВО. Ссылка для клиента: https://$SITE.web.app"
