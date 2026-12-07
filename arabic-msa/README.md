# Arabic MSA (working title)

Arabic (Modern Standard Arabic) app, tutor: Adam. Copied from `_template`
on 2026-12-07. App name, logo and colours are placeholders until the design
step. Decisions and status: project folder `arabic-msa/` (DECISIONS.md,
STATUS.md).

## Run it

```
flutter pub get
flutter run -d chrome
```

Demo mode (`"backend": "local"`) uses the bundled lessons in
`assets/content/`. Tutor area demo password: see `demoTutorPassword` in
`assets/config/app_config.json`.

## What is different from `_template`

| Feature | Where |
|---|---|
| Interface in English, Russian and Arabic (right-to-left) | `lib/l10n/app_en.arb`, `app_ru.arb`, `app_ar.arb` |
| Vowel marks (harakat) switch: text stored fully vowelled, marks removed on the fly | `lib/utils/target_text.dart` (`stripMarks`, `TargetText`), switch in the lesson header |
| Transliteration for beginners: `"tl": {"en": "...", "ru": "..."}` on any word, line or text; Latin in the English interface, Cyrillic in the Russian one, hidden in the Arabic one | `TranslitText` in `lib/utils/target_text.dart` |
| Arabic text always right-to-left, in Noto Naskh Arabic at 1.3× size | `theme.targetFont`, `theme.targetFontScale` in the config |
| Bundled fonts: Noto Sans (Latin + Cyrillic + transliteration marks), Noto Sans Arabic (interface), Noto Naskh Arabic (lessons) | `assets/fonts/`, `pubspec.yaml` |
| Arabic letter keys and vowel-mark keys under answer boxes | `specialLetters` in the config, `lib/widgets/letter_text_field.dart` |
| Typed answers ignore harakat; a missing hamza seat (انا for أنا) counts as "almost" | `lib/utils/answer_check.dart`, `specialLetters.fold` |
| Cast names per interface language (`"name": {"en": "Layla", "ru": "Лейла", "ar": "ليلى"}`) | `assets/content/cast.json`, `CastMember.nameIn` |

## Content format for one line

```json
{ "speaker": "layla",
  "ar": "أَنَا لَيْلَى.",
  "tl": { "en": "anā laylā.", "ru": "ана Лейля." },
  "en": "I'm Layla.", "ru": "Я Лейла." }
```

`assets/content/sample/lesson-01.json` is a DEMO lesson for testing the app,
not the approved course content.
