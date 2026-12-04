# _template – starter for tutor apps

Every tutor app starts as a copy of this folder. One Flutter codebase gives
the web app (PWA), Android, iOS and tablet versions.

## Start a new tutor app

1. Copy `_template` to a new folder (e.g. `my-tutor-app`), without `build/`.
2. Edit `assets/config/app_config.json`: name, tutor, language taught,
   special letters, interface languages, level system, colours, fonts,
   home texts, live/self-study modes, class links.
3. Put the tutor's lessons in `assets/content/` and list every file in
   `assets/content/index.json`. Add each new content folder to `assets:`
   in `pubspec.yaml` (Flutter does not include sub-folders automatically).
4. Replace `lib/widgets/brand_mark.dart` with the tutor's logo.
5. Rename the app: `name:` in `pubspec.yaml`, `applicationId` in
   `android/app/build.gradle.kts`, the bundle id in `ios/Runner.xcodeproj`,
   the label in `AndroidManifest.xml` / `Info.plist`, and `web/index.html` +
   `web/manifest.json`.
6. `flutter pub get` then `flutter run -d chrome`.

## How the code is organised

| Folder | What is in it |
|---|---|
| `lib/config/` | Reads `app_config.json` (nothing tutor-specific is hard-coded) |
| `lib/data/` | Content repository (demo = bundled JSON, or Firestore) and sign-in |
| `lib/models/` | Units, lessons, sections, handouts |
| `lib/sections/` | One widget per lesson section type |
| `lib/screens/` | Student pages; `tutor/` holds the Tutor area and lesson editor |
| `lib/widgets/` | Shared pieces: page frame, special-letter text box, logo |
| `lib/l10n/` | Interface translations (`app_en.arb`, `app_tr.arb`, add more) |
| `tool/` | `seed_firestore.mjs`: copies lesson files into Firebase |
| `firestore.rules`, `storage.rules` | Server-side security |

## Content format

One JSON file per lesson. Section types: `warmup`, `vocabulary`,
`roleplayDialogue`, `reading`, `listening`, `video`, `quiz`, `practice`,
`grammar`, `speaking`, `writing`, `numbers`, `unitReview` (matching),
`homework`. Text is stored as `{"en": "...", "tr": "..."}` maps; the key for
the language taught comes from `targetLanguage.code` in the config.

## Backend

`"backend": "local"` (default) runs with the bundled lessons and keeps tutor
edits in the browser. Good for building and demos. `"backend": "firebase"`
uses the tutor's own Firebase project: see the tutor app's `RUN_GUIDE.md`.

## Right-to-left languages

Add an `.arb` file (e.g. `app_ar.arb`) and the language in
`interfaceLanguages`. Flutter flips the layout automatically for ar, fa, he, ur.
