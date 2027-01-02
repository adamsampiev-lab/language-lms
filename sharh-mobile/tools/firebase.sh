#!/bin/bash
# Sharh on its OWN Firebase project. Run in Cloud Shell:
#   bash <(curl -fsSL .../sharh-mobile/tools/firebase.sh)               first start AND every update
#   bash <(curl -fsSL .../sharh-mobile/tools/firebase.sh) admin E-MAIL  gives a registered account all rights
#   bash <(curl -fsSL .../sharh-mobile/tools/firebase.sh) coadmin E-MAIL  the tutor: teaches, sees all students and payments
# Creates the project, the web app, e-mail sign-in and the database if they are missing, then builds and deploys.
# Other projects are not touched. Everything big goes to /tmp: the home folder of Cloud Shell is small.
set -eo pipefail
say() { echo; echo "== $*"; }
stop() { echo; echo "ОСТАНОВКА: $*"; echo "Пришлите этот текст Claude."; exit 1; }
REPO=${REPO:-https://github.com/adamsampiev-lab/language-lms}
BRANCH=${BRANCH:-claude/project-thread-2f40ks}
NAME="Sharh App"            # the project is recognised by this display name
REGION=europe-west3         # of the database; cannot be changed later
export npm_config_cache=/tmp/npm-cache CI=1
F=${F:-npx -y firebase-tools@16}
js() { node -e "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const j=JSON.parse(s.slice(s.indexOf('{')));const r=j.result;console.log(($1)??'')})"; }

$F projects:list >/dev/null 2>&1 || env -u CI $F login --no-localhost
LIST=$($F projects:list --json) || stop "не вижу список проектов"
P=$(js "(r.find(x=>x.displayName==='$NAME')||{}).projectId" <<<"$LIST")

if [ "$1" = admin ] || [ "$1" = coadmin ]; then
  [ -n "$P" ] || stop "сначала запустите команду без слова $1"
  [ -n "$2" ] || stop "после слова $1 нужна почта"
  H=(-H "Authorization: Bearer $(gcloud auth print-access-token)" -H "x-goog-user-project: $P" -H "Content-Type: application/json")
  BODY=$(node -e 'console.log(JSON.stringify({email:[process.argv[1]]}))' "$2")
  U=$(curl -sS "${H[@]}" -d "$BODY" "https://identitytoolkit.googleapis.com/v1/projects/$P/accounts:lookup" |
    node -e "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>console.log(JSON.parse(s).users?.[0]?.localId??''))")
  [ -n "$U" ] || stop "аккаунта $2 нет. Сначала зарегистрируйтесь с этой почтой в приложении"
  DB="https://firestore.googleapis.com/v1/projects/$P/databases/(default)/documents"
  give() { curl -fsS -X PATCH "${H[@]}" -d '{"fields":{"since":{"stringValue":"owner"}}}' "$DB/$1/$U" >/dev/null || stop "не удалось записать права"; }
  take() { curl -fsS -X DELETE "${H[@]}" "$DB/$1/$U" >/dev/null || stop "не удалось изменить права"; }
  if [ "$1" = admin ]; then give admins; take coadmins; WHO="админ"
  else give tutors; give coadmins; take admins; WHO="соадмин и репетитор"; fi   # a co-admin teaches: has students of his own
  echo; echo "ГОТОВО. $2: $WHO. Откройте приложение заново."; exit 0
fi

if [ -z "$P" ]; then
  say "1/5 Создаю отдельный проект"
  for id in sharh-arabic sharh-library sharh-lessons "sharh-$RANDOM$RANDOM"; do
    if $F projects:create "$id" --display-name "$NAME" --non-interactive; then P=$id; break; fi
    # ours already, but Firebase was not added to it: don't make a second one
    if gcloud projects describe "$id" >/dev/null 2>&1; then stop "проект $id создан, но Firebase к нему не подключился"; fi
  done
  [ -n "$P" ] || stop "не удалось создать проект"
else say "1/5 Проект уже есть: $P"; fi

say "2/5 База и вход по почте"
gcloud services enable firestore.googleapis.com firebaserules.googleapis.com identitytoolkit.googleapis.com --project "$P" || stop "не включились службы"
A=$($F apps:list WEB --project "$P" --json | js "r[0]&&r[0].appId")
[ -n "$A" ] || { $F apps:create WEB Sharh --project "$P" --non-interactive; A=$($F apps:list WEB --project "$P" --json | js "r[0]&&r[0].appId"); }
[ -n "$A" ] || stop "нет веб-приложения в проекте"
DB=$($F firestore:databases:list --project "$P" --json) || stop "не вижу базу"
grep -q 'databases/(default)' <<<"$DB" || $F firestore:databases:create "(default)" --location "$REGION" --project "$P" --non-interactive || stop "база не создалась"

say "3/5 Скачиваю приложение (около 450 МБ)"
D=/tmp/sharh-build; rm -rf "$D"
git clone -q --depth 1 --filter=blob:none --sparse -b "$BRANCH" "$REPO" "$D"
cd "$D"; git sparse-checkout set sharh-mobile; cd sharh-mobile
$F apps:sdkconfig WEB "$A" --project "$P" --json | js "JSON.stringify(r.sdkConfig)" > /tmp/sharh-config.json
node - <<'N'
const fs = require('fs'), c = JSON.parse(fs.readFileSync('/tmp/sharh-config.json', 'utf8'));
if (!c.apiKey || !c.projectId) throw new Error('empty config');
const p = 'src/firebase-config.ts';
const s = fs.readFileSync(p, 'utf8').replace(/export const FIREBASE = \{[^}]*\};/, `export const FIREBASE = ${JSON.stringify({ storageBucket: '', ...c })};`);
fs.writeFileSync(p, s);
N

say "4/5 Собираю"
npm ci --no-audit --no-fund --loglevel=error
npm run build >/tmp/sharh-build.log 2>&1 || { tail -20 /tmp/sharh-build.log; stop "сборка не прошла"; }
S=/tmp/sharh-site; rm -rf "$S"; mkdir "$S"; mv dist "$S/public"; cp firebase/firestore.rules "$S/"
# no storage here: uploading video files needs the paid plan; videos by link work without it
node -e "const c=require('./firebase/firebase.json');delete c.storage;c.auth={providers:{emailPassword:true}};require('fs').writeFileSync('$S/firebase.json',JSON.stringify(c))"

say "5/5 Выкладываю"
cd "$S"; $F deploy --only hosting,firestore,auth --project "$P" --non-interactive || stop "выкладка не прошла"
rm -rf "$D"
echo; echo "ГОТОВО. Приложение: https://$($F hosting:sites:list --project "$P" --json | js "(r.sites||r)[0].defaultUrl.replace('https://','')" || echo "$P.web.app")"
