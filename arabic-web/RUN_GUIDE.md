# Arabic MSA – run guide

Web-first app: TypeScript + React + Vite, installable as a PWA. No backend yet (progress, students and homework are stored on the device). Interface in English, Russian and Arabic (right-to-left).

## Run it
```
npm install
npm run dev        # http://localhost:5173
npm run build      # production build in dist/ (also type-checks)
npm run preview    # serve dist/ at http://localhost:4173
```
Needs Node 20+.

## Audio (do this once on your Mac)
The cloud cannot reach the Microsoft speech service, so the MP3s are made on your computer.
```
npm run audio-samples          # makes one sample per Arabic voice; listen and pick
npm run audio                  # makes all clips with the default voice (ar-SA-ZariyahNeural)
npm run audio -- --voice=ar-EG-SalmaNeural   # another voice (add --force to redo everything)
```
Jenny (en-US) cannot read Arabic, so an Arabic voice is used. Re-running only creates missing clips. Then `npm run build`. Without the clips the app falls back to the device's Arabic voice.

## Content
- Lessons are JSON in `public/content/<level>/unit-NN/` (A1 unit 0 = alphabet, A1 units 1–8, A2 units 1–8; 3 lessons each).
- They are generated from short Python files in `content-src/` (`python3 content-src/build.py`). Arabic is written fully vowelled; Latin transliteration is written once and the Cyrillic version is made automatically. You can also edit the JSON directly.
- `npm run index` rebuilds `public/content/index.json` (runs automatically on dev/build).

## Publish
1. Create a private repo on your GitHub (for example `arabic-msa`), upload this folder without `node_modules`, `dist` and `dev-dist`.
2. To host: `npm run build`, then drag `dist` into Netlify.

## Where things are
- `src/config.ts` – levels, prices, languages. `src/strings.ts` – interface texts (en/ru/ar).
- `src/script.ts` – vowel-mark stripping and answer checking (ignores vowel marks, tolerant of hamza forms).
- `src/components/` – lesson player, section renderers, Arabic keyboard, games, transliteration toggles.
- `src/backend.ts` – the only place that stores data; swap for a real backend later.
