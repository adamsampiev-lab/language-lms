"""List every Turkish text of one unit that needs a voice.
   python3 make_list.py a1 1   ->  a1u01.json  (run from tool/tts)
Turkish only: instructions and English text are never voiced."""
import hashlib, json, sys
from pathlib import Path

# One voice per character, so a person sounds the same in every lesson.
VOICES = {'elif': 'Kore', 'murat': 'Charon', 'tom': 'Puck', 'sofia': 'Leda',
          'ayse': 'Zephyr', 'can': 'Fenrir', 'narrator': 'Aoede',
          'zeynep': 'Despina', 'emre': 'Orus'}
SKIP_SPEAKERS = {'pamuk'}  # the cat

level, unit = sys.argv[1], int(sys.argv[2])
name = f'{level}u{unit:02d}'
here = Path(__file__).resolve().parent
items = {}


def clean(text):
    text = text.replace('…', '').replace('? / ', '? ').replace(' / ', ', ').replace(' – ', ', ')
    return ' '.join(text.split()).strip(' .,') if text else ''


def add(lesson, kind, speaker, text):
    if speaker in SKIP_SPEAKERS or not text.strip():
        return
    key = hashlib.sha1(f'{speaker}|{text}'.encode()).hexdigest()[:16]
    items.setdefault(key, {'key': key, 'lesson': lesson, 'kind': kind, 'speaker': speaker,
                           'text': text, 'voice': VOICES[speaker]})


for f in sorted((here / f'../../assets/content/{level}/unit-{unit:02d}').glob('lesson-*.json')):
    d = json.loads(f.read_text())
    lid = d['id']
    for s in d['sections']:
        kind = s['type']
        if kind == 'listening':
            for i in s['items']:
                key = Path(i['audioFile']).stem
                items[key] = {
                    'key': key, 'lesson': lid, 'kind': 'listening', 'title': i['title']['tr'],
                    'parts': [{'speaker': ln['speaker'], 'text': ln['tr'], 'voice': VOICES[ln['speaker']]}
                              for ln in i['script']],
                    **({'rate': i['rate']} if 'rate' in i else {})}
        elif kind == 'vocabulary':
            for i in s['items']:
                add(lid, 'word', 'narrator', clean(i['tr']))
        elif kind == 'numbers':
            for _, word in s['items']:
                add(lid, 'word', 'narrator', word)
        elif kind == 'roleplayDialogue':
            for ln in s['lines']:
                add(lid, 'dialogue', ln['speaker'], ln['tr'])
        elif kind == 'reading':
            add(lid, 'reading', 'narrator', s['text'])
        elif kind == 'speaking':
            for turn in s.get('turns', []):
                add(lid, 'speaking', turn['speaker'], turn['tr'])
        elif kind in ('quiz', 'practice'):
            for i in s.get('items', []):
                if i.get('kind') == 'dictation':
                    add(lid, 'dictation', 'narrator', i['answer'])

(here / f'{name}.json').write_text(json.dumps(list(items.values()), ensure_ascii=False, indent=1))
chars = sum(len(i.get('text', '')) + sum(len(p['text']) for p in i.get('parts', [])) for i in items.values())
print(f'{name}.json: {len(items)} clips, {chars} characters')
