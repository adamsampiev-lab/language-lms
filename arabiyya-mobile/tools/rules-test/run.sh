#!/bin/sh
# Rules tests in the Firebase emulator (needs Java). test.mjs = regular checks, sec.mjs = owner's security checklist,
# pay.mjs = plans, payments, co-admin, the access rule; inbox.mjs = messages to students, free access; commission.mjs = time of lessons, bills; trial.mjs = trial lesson requests; cut.mjs = a tutor's new code, added lessons; signup.mjs = requests of new students; level.mjs = the level test; delete.mjs = the admin deletes a user.
set -e
cd "$(dirname "$0")"
cp ../../firebase/firestore.rules ../../firebase/storage.rules .
[ -d node_modules ] || npm install --silent
npx -y firebase-tools@14 emulators:exec --only firestore,storage --project yusr-test "node test.mjs && node sec.mjs && node pay.mjs && node inbox.mjs && node commission.mjs && node trial.mjs && node cut.mjs && node signup.mjs && node level.mjs && node delete.mjs"
