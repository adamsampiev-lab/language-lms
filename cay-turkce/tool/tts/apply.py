"""Put our listening scripts, track titles, questions and unit titles into the lesson files.
   python3 apply.py a1 a2 ...   (run from tool/tts; the sources are scripts/<level>.py)"""
import importlib, json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here / 'scripts'))
import dsl

TUTOR = 'Play the track twice. First time the student just listens; second time they answer the questions below.'
STUDY = 'Listen twice, then answer the questions below.'


def mix(questions, lid):
    """Spread the right answers over the three places (the app shows options as written)."""
    for n, q in enumerate(questions):
        if q['kind'] != 'mcq':
            yield q
            continue
        opts = q['options']
        place = (sum(map(ord, lid)) + n) % len(opts)
        k = (q['answer'] - place) % len(opts)
        yield {**q, 'options': opts[k:] + opts[:k], 'answer': place}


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
            new = {'type': 'quiz', 'title': {'en': 'Listening questions'}, 'check': 'automatic', 'items': list(mix(x['q'], d['id']))}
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
        if x['also']:  # a second set of questions, for lessons with two tracks and a matching task
            ss.insert(i + 2, {'type': 'quiz', 'title': {'en': 'Listening: the announcement'}, 'check': 'automatic',
                              'items': list(mix(x['also'], d['id'])), 'starterRevision': rev})
        # drop what belonged to the old recordings: song and extra tracks, older question sets
        keep = {i + 1, i + 2} if x['also'] else {i + 1}
        d['sections'] = [s for k, s in enumerate(ss) if k == i or not (
            s['type'] == 'listening' or (k not in keep and s['type'] in ('quiz', 'matching')
                                         and str(s.get('title', {}).get('en', '')).startswith('Listening')))]
        save(p, d)
        done += 1
    print(level, done, 'lessons updated')
