#!/bin/sh
# Demo (artifact) build: pictures of units 2+ packed into one JSON per unit.
set -e
cd /home/user/language-lms/arabiyya-mobile
UNITS=$(ls public/img/b1 | grep -v '^b1u01$' | tr '\n' ',' | sed 's/,$//')
VITE_DEMO=1 VITE_IMG_PACK=$UNITS npm run build >/dev/null
python3 - "$UNITS" <<'PY'
import base64, glob, json, os, shutil, sys
for u in sys.argv[1].split(','):
    d = f'dist/img/b1/{u}'
    m = {os.path.basename(f)[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(f, 'rb').read()).decode() for f in sorted(glob.glob(d + '/*.webp'))}
    json.dump(m, open(f'dist/img/b1/{u}.pack.json', 'w'))
    shutil.rmtree(d)
print('packed', sys.argv[1])
PY
rm -rf dist/pages
