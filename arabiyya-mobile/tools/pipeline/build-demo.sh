#!/bin/sh
# Demo (artifact) build: pictures of units 2+ packed into one JSON per unit.
set -e
cd /home/user/language-lms/arabiyya-mobile
UNITS=$(ls public/img/b1 | grep -v '^b1u01$' | tr '\n' ',' | sed 's/,$//')
VITE_DEMO=1 VITE_AUDIO_PACK=1 VITE_IMG_PACK=$UNITS npm run build >/dev/null
python3 - "$UNITS" <<'PY'
import base64, glob, json, os, shutil, sys
for u in sys.argv[1].split(','):
    d = f'dist/img/b1/{u}'
    m = {os.path.basename(f)[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode() for f in sorted(glob.glob(d + '/*.webp'))}
    json.dump(m, open(f'dist/img/b1/{u}.pack.json', 'w'))
    shutil.rmtree(d)
print('packed', sys.argv[1])
PY
python3 - <<'PY'
import base64, glob, json, os
packs = {}
for f in sorted(glob.glob('dist/audio/*.mp3')):
    k = os.path.basename(f)[:-4]
    packs.setdefault(k[-1], {})[k] = 'data:audio/mpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode()
for c, m in packs.items():
    json.dump(m, open(f'dist/audio/pack-{c}.json', 'w'))
m = [k for p in packs.values() for k in p]
for f in glob.glob('dist/audio/*.mp3'): os.remove(f)
print('audio packed', len(m))
PY
rm -rf dist/pages
