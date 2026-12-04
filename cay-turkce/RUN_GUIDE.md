# Çay & Türkçe – how to run and test

Tutor: Kadir Yilmaz · Built from `_template` · Colours: Lale 2

## What works now (demo mode)

- Home, levels (CEFR A1–C1), A1 Unit 1 with its 3 lessons
- Every section: warm-up, words, role-play, quiz, grammar, practice,
  listening, reading, speaking, writing, matching review, homework
- "Memorize words": review cards, speed game, write-it game
- Turkish letter buttons (ç ğ ı ö ş ü, ⇧ for capitals) under every
  Turkish text box
- Live class / self-study switch, English / Turkish interface, light / dark
- Phone layout and full-screen desktop layout
- Tutor area (pencil icon, top right; demo password `tutor123`):
  edit lessons with forms, add/reorder/remove sections, upload audio and
  pictures, add YouTube/Vimeo links, attach PDF or Word handouts, drafts,
  new units and lessons. In demo mode changes stay in that browser.
- Student accounts (person icon, top right): sign up with name, email,
  password and three ticks (18+, terms, privacy notice); 7-day free trial;
  account page with access status, change name, copy of my data, delete
  account. Lessons ask for an account first (`features.requireAccount`).
- Paying by bank transfer: "How to pay" page with price and bank details
  from `payment` in `app_config.json`, plus an "I've paid" button. The tutor
  sees it under Tutor area → Students and gives +1 / +3 / +6 months or picks
  an end date.
- Privacy notice and terms (EN/TR drafts in `assets/config/legal.json`,
  to be checked by a lawyer). Change the texts → bump `consentVersion` in
  `lib/data/auth_service.dart` and everyone is asked to accept again.
- Live class: the tutor opens a lesson in Live class mode and taps
  "Start live class" to get a 6-letter code; students type it on the home
  page (or open the /join/CODE link) and their screen follows the tutor's.
  In the demo this works between two tabs of the same browser.

Listening tracks show "Audio not uploaded yet": the MP3s are on your PC and
are uploaded when the Firebase project is set up (step C below).

## A. Run it on your PC (Windows)

1. Install once: Git (git-scm.com), Flutter (docs.flutter.dev → Get started
   → Windows → Web), and VS Code with the Flutter extension.
2. Get the code into `D:\AI App Development`:
   `git clone https://github.com/adamsampiev-lab/language-lms`
   If GitHub doesn't have the code yet, use the git bundle from the project
   folder instead, then push it from your PC:
   ```
   git clone language-lms.gitbundle language-lms
   cd language-lms
   git remote set-url origin https://github.com/adamsampiev-lab/language-lms
   git push -u origin main
   ```
3. In a terminal:
   ```
   cd "D:\AI App Development\language-lms\cay-turkce"
   flutter pub get
   flutter run -d chrome
   ```
4. Check: open a lesson, try the Words → Memorize words games, type in the
   writing box with the letter buttons, switch EN/TR and light/dark, make
   the window narrow to see the phone layout, then open the Tutor area,
   edit a word, Save, and see it change in the lesson.

Android test app: `flutter build apk --release`, then copy
`build\app\outputs\flutter-apk\app-release.apk` to a phone.

## B. Change things yourself

- Colours, texts, levels, languages: `assets/config/app_config.json`
- Lesson files: `assets/content/` (+ list them in `index.json`)
- Logo: `lib/widgets/brand_mark.dart`
- Interface words: `lib/l10n/app_en.arb`, `app_tr.arb`

## C. Go live on Firebase (hand-over step)

Since 2026-12-04 the app is connected to the Firebase project `cay-turkce`
(web only; `"backend": "firebase"`). Browser-only steps for rules, the tutor
account and hosting: `firebase-setup/FIREBASE_STEPS.md` in the project
folder. To build the offline demo instead:
`flutter build web --release --dart-define=BACKEND=local`.

General steps for a new tutor project:

1. Create the tutor's Google account and a Firebase project; turn on
   Authentication (Email/Password), Firestore and Storage.
2. `dart pub global activate flutterfire_cli`, then in `cay-turkce`:
   `flutterfire configure --project=<project-id>`
3. In `app_config.json` set `"backend": "firebase"`.
4. `npm i -g firebase-tools`, `firebase login`, then
   `firebase deploy --only firestore:rules,storage --project <project-id>`
   (No CLI? Paste `firestore.rules` into Firestore → Rules and
   `storage.rules` into Storage → Rules, then Publish.)
5. Authentication → add Kadir's email/password user, copy its UID;
   Firestore → collection `tutors` → document with that UID (any field).
   Sign in to the Tutor area once: it writes `settings/app` (trial days,
   account requirement), which the rules read.
6. Allow pictures on the web app: `gsutil cors set cors.json gs://<bucket>`
7. Copy the lessons in (and upload the MP3s from the PC):
   ```
   cd tool && npm install
   gcloud auth application-default login
   node seed_firestore.mjs --project <project-id> --media-root "D:\AI App Development\Turkish Language App_Version 2"
   ```
   Existing lessons are never overwritten unless you add `--overwrite`.
   Without a PC: Tutor area → "Import starter lessons" copies the bundled
   lessons into the database (the MP3s are then uploaded per lesson in the
   editor).
8. `flutter build web --release` then `firebase deploy --only hosting`.

## Adding lessons from the project folder

`python3 tool/import_content.py <project>/03_Output/content` copies the
newest lesson files into `assets/content`, removes the internal book fields
and replaces PC audio paths with neutral names (`tool/media-map.json` keeps
the real paths for the seed tool). Then `flutter test`, build, deploy, and
press "Import starter lessons" in the Tutor area.

## Not built yet (next steps)

- Kadir's bank details (IBAN, account holder, bank) and price in
  `app_config.json` → `payment`, and a contact email in `privacyContact`
- Lawyer check of the privacy notice and terms
- Card payments (only manual bank transfer for now)
- AI smart import (Word/PDF → draft lesson)
