"""Put our listening scripts, track titles, questions and unit titles into the lesson files.
   python3 apply.py a1 a2 ...   (run from tool/tts; the sources are scripts/<level>.py)"""
import importlib, json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here / 'scripts'))
import dsl

TUTOR = 'Play the track twice. First time the student just listens; second time they answer the questions below.'
STUDY = 'Listen twice, then answer the questions below.'


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


for level in sys.argv[1:]:
    importlib.import_module(level)
    content = here / '../../assets/content' / level
    for (lv, unit), title in dsl.UNITS.items():
        if lv == level:
            p = content / f'unit-{unit:02d}/unit.json'
            d = json.loads(p.read_text())
            d['title'] = title
            save(p, d)
    done = 0
    for p in sorted(content.glob('unit-*/lesson-*.json')):
        d = json.loads(p.read_text())
        x = dsl.LESSONS.get(d['id'])
        if not x:
            print('NO SCRIPT for', d['id'])
            continue
        if x['title']:
            d['title'] = x['title']
        ss = d['sections']
        i = next(k for k, s in enumerate(ss) if s['type'] == 'listening')
        sec = ss[i]
        rev = max(sec.get('starterRevision', 1), 2)
        sec['starterRevision'] = rev
        sec['items'] = [{'title': {'tr': tr['title']}, 'audioFile': f"media/{d['id']}-n{n}.mp3",
                         'script': tr['lines'], **({'rate': tr['rate']} if 'rate' in tr else {})}
                        for n, tr in enumerate(x['tracks'], 1)]
        sec['tutorNote'] = {'en': x['tutor'] or TUTOR}
        sec['selfStudyNote'] = {'en': x['study'] or STUDY}
        new = None
        if x['q']:
            new = {'type': 'quiz', 'title': {'en': 'Listening questions'}, 'check': 'automatic', 'items': x['q']}
        elif x['pairs']:
            new = {'type': 'matching', 'title': {'en': 'Listening: match them'}, 'check': 'automatic',
                   'style': 'matching', 'pairs': x['pairs']}
        if new:
            new['starterRevision'] = rev
            nxt = ss[i + 1] if i + 1 < len(ss) else {}
            if nxt.get('type') in ('quiz', 'matching') and str(nxt.get('title', {}).get('en', '')).startswith('Listening'):
                ss[i + 1] = new
            else:
                ss.insert(i + 1, new)
        save(p, d)
        done += 1
    print(level, done, 'lessons updated')
