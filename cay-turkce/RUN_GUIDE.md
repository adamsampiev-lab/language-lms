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

1. Create the tutor's Google account and a Firebase project; turn on
   Authentication (Email/Password), Firestore and Storage.
2. `dart pub global activate flutterfire_cli`, then in `cay-turkce`:
   `flutterfire configure --project=<project-id>`
3. In `app_config.json` set `"backend": "firebase"`.
4. `npm i -g firebase-tools`, `firebase login`, then
   `firebase deploy --only firestore:rules,storage --project <project-id>`
5. Authentication → add Kadir's email/password user, copy its UID;
   Firestore → collection `tutors` → document with that UID (any field).
6. Allow pictures on the web app: `gsutil cors set cors.json gs://<bucket>`
7. Copy the lessons in (and upload the MP3s from the PC):
   ```
   cd tool && npm install
   gcloud auth application-default login
   node seed_firestore.mjs --project <project-id> --media-root "D:\AI App Development\Turkish Language App_Version 2"
   ```
   Existing lessons are never overwritten unless you add `--overwrite`.
8. `flutter build web --release` then `firebase deploy --only hosting`.

## Not built yet (next steps)

- Student accounts: sign-up, free first week, tutor switch for EFT payments
- Live-class sync (student screen follows the tutor)
- Privacy notice / consent (KVKK + GDPR)
- AI smart import (Word/PDF → draft lesson)
