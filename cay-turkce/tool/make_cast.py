"""Writes assets/content/cast-by-lesson.json: who speaks in each starter lesson.
Unit pages use it for "Meet the cast". Run after changing starter lessons:
   python3 tool/make_cast.py"""
import json
from pathlib import Path

content = Path(__file__).parent.parent / 'assets/content'


def speakers(v):
    if isinstance(v, dict):
        if isinstance(v.get('speaker'), str):
            yield v['speaker']
        for x in v.values():
            yield from speakers(x)
    elif isinstance(v, list):
        for x in v:
            yield from speakers(x)


out = {}
for path in json.loads((content / 'index.json').read_text('utf-8'))['lessons']:
    lesson = json.loads((content / path).read_text('utf-8'))
    out[lesson['id']] = list(dict.fromkeys(speakers(lesson['sections'])))
(content / 'cast-by-lesson.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')) + '\n', 'utf-8')
print(len(out), 'lessons')
