"""Which spoken phrases of the lessons have no recording?   python3 tools/tts/missing.py"""
import json, sys
from pathlib import Path
sys.argv = ['make_list.py']
ROOT = Path(__file__).resolve().parents[2]
src = (ROOT / 'tools/tts/make_list.py').read_text()
ns = {'__file__': str(ROOT / 'tools/tts/make_list.py'), '__name__': 'x'}
exec(src.split("\nif __name__")[0].split("\nsel = ")[0].split("\narg")[0], ns)
have = json.loads((ROOT / 'public/audio/manifest.json').read_text())
for b in ('b1', 'b2', 'b3', 'b4'):
    n = miss = 0; names = []
    for f in sorted((ROOT / 'public/content' / b).glob('*.json')):
        got = ns['played'](json.loads(f.read_text())['lessons'])
        got = got if isinstance(got, dict) else {x['key']: x for x in got}
        m = [k for k in got if k not in have]
        n += len(got); miss += len(m); names += [(f.stem, got[k]['text']) for k in m[:3]]
    print(b, 'phrases', n, 'without a recording', miss, names[:6])
