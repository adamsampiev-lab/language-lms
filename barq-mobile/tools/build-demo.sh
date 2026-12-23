#!/bin/sh
# Demo build for the Claude artifact: no server, pictures of units 2+ packed per unit, and only the
# recordings listed in tools/tts/b1u01*.json (unit 1). AUDIO = folder with the mp3 files.
set -e
cd "$(dirname "$0")/.."
AUDIO=${AUDIO:-../arabiyya-mobile/public/audio}
UNITS=$(ls public/img/b1 | grep -v '^b1u01$' | tr '\n' ',' | sed 's/,$//')
VITE_DEMO=1 VITE_AUDIO_PACK=1 VITE_IMG_PACK=$UNITS npm run build
python3 - "$UNITS" "$AUDIO" <<'PY'
import base64, glob, json, os, shutil, sys
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
for u in sys.argv[1].split(','):
    d = f'dist/img/b1/{u}'
    json.dump({os.path.basename(f)[:-5]: 'data:image/webp;base64,' + b64(f) for f in sorted(glob.glob(d + '/*.webp'))}, open(d + '.pack.json', 'w'))
    shutil.rmtree(d)
full = json.load(open(sys.argv[2] + '/manifest.json'))
keys = {x['key'] for f in glob.glob('tools/tts/b1u01*.json') for x in json.load(open(f))} & set(full)
packs = {}
for k in sorted(keys): packs.setdefault(k[-1], {})[k] = 'data:audio/mpeg;base64,' + b64(f'{sys.argv[2]}/{k}.mp3')
os.makedirs('dist/audio', exist_ok=True)
for c, m in packs.items(): json.dump(m, open(f'dist/audio/pack-{c}.json', 'w'))
json.dump({k: full[k] for k in sorted(keys)}, open('dist/audio/manifest.json', 'w'))
print('recordings', len(keys))
PY
rm -f dist/sw.js dist/workbox-*.js dist/registerSW.js
find dist -name "*.woff" -delete
