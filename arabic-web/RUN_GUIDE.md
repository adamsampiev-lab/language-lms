# Salima English – run guide

Web-first app: TypeScript + React + Vite, installable as a PWA. No backend yet (progress is stored on the device).

## Run it
```
cd salima-english
npm install
npm run dev        # http://localhost:5173
npm run build      # production build in dist/ (also type-checks)
npm run preview    # serve dist/ at http://localhost:4173
```
Needs Node 20+.

## Where things are
- `public/content/<section>/<level>/unit-NN/` – lessons as JSON (`unit.json`, `class-01.json` …). Edit these to change lessons; no rebuild needed on a live site. `npm run index` (run automatically) rebuilds `public/content/index.json`.
- `src/config.ts` – sections, levels (A1–C2 etc.), prices, languages.
- `src/strings.ts` – interface texts in English and Russian.
- `src/components/SubSection.tsx` – one renderer per sub-section type (warm-up, vocabulary, reading, listening, dialogue, quiz, writing, phonics, game …).
- `src/backend.ts` – the only place that stores data. Swap it for Firebase / Supabase / a Russian-hosted server once hosting is decided.
- `src/styles.css` – the "Mountain Morning" look (colours are variables at the top).
- `public/hero.svg` – the home-page illustration (Ingush battle tower and stone houses).

## Content notes
All texts are our own. Pictures in vocabulary cards are emoji placeholders; audio is the device voice (speech synthesis) until recordings exist.
