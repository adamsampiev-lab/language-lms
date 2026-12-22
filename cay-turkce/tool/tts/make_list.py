"""List every Turkish text of one unit that needs a voice.
   python3 make_list.py a1 1  ->  a1u01.json,   python3 make_list.py all  ->  all.json  (run from tool/tts)
Turkish only: instructions and English text are never voiced."""
import hashlib, json, sys
from pathlib import Path

# One voice per character, so a person sounds the same in every lesson.
PEOPLE = {  # one voice and one character per person, the same in every lesson
    'elif': ('Kore', 'Elif, a cheerful young waitress in a tea garden'),
    'murat': ('Charon', 'Murat Bey, a warm, joking man of sixty who runs a tea garden'),
    'tom': ('Puck', 'Tom, a curious, enthusiastic young foreign student'),
    'sofia': ('Leda', 'Sofia, a friendly young foreign student'),
    'narrator': ('Aoede', 'a friendly teacher reading to a student'),
    'ayse': ('Sulafat', 'Ayşe Hanım, a warm woman of nearly sixty who loves cooking'),
    'hatice': ('Gacrux', 'Hatice Nine, a wise, lively grandmother of ninety'),
    'deniz': ('Zephyr', 'Deniz, a lively university student'),
    'can': ('Fenrir', 'Can, a confident, friendly young man'),
    'irem': ('Callirrhoe', 'İrem, a friendly young woman'),
    'burak': ('Achird', 'Burak, a relaxed, friendly young man'),
    'zeynep': ('Despina', 'Zeynep, a calm, warm woman of about forty'),
    'emre': ('Orus', 'Emre, a friendly man of about thirty'),
    'mariana': ('Autonoe', 'Mariana, a cheerful young foreign student'),
    'pilar': ('Erinome', 'Pilar, a friendly visitor from Spain'),
    'yuki': ('Pulcherrima', 'Yuki, a polite young student from Japan'),
    'gorevli': ('Iapetus', 'a polite receptionist'),
    'emlakci': ('Algieba', 'a talkative estate agent'),
    'komsu': ('Vindemiatrix', 'a kind neighbour'),
    'usta': ('Algenib', 'an older craftsman'),
    'temsilci': ('Laomedeia', 'a polite customer service representative'),
    'pazarci': ('Enceladus', 'a loud, cheerful market seller'),
    'kerem': ('Rasalgethi', 'Kerem Bey, the calm owner of a book café'),
    'hemsire': ('Achernar', 'a gentle nurse'),
    'garson': ('Umbriel', 'a waiter'),
    'clerk': ('Schedar', 'a ticket clerk'),
    'polis': ('Alnilam', 'a police officer'),
    'eczaci': ('Zubenelgenubi', 'a pharmacist'),
    'radyo': ('Sadaltager', 'a radio newsreader'),
}
SKIP_SPEAKERS = {'pamuk'}  # the cat

which = ''.join(sys.argv[1:]) or 'all'  # "all", or a level and unit: a1 1
here = Path(__file__).resolve().parent
content = here / '../../assets/content'
if which == 'all':
    name, files = 'all', sorted(content.glob('*/unit-*/lesson-*.json'))
else:
    name = f'{sys.argv[1]}u{int(sys.argv[2]):02d}'
    files = sorted(content.glob(f'{sys.argv[1]}/unit-{int(sys.argv[2]):02d}/lesson-*.json'))
items = {}


def clean(text):
    text = text.replace('…', '').replace('? / ', '? ').replace(' / ', ', ').replace(' – ', ', ')
    return ' '.join(text.split()).strip(' .,') if text else ''


def add(lesson, kind, speaker, text):
    if speaker in SKIP_SPEAKERS or not text.strip():
        return
    key = hashlib.sha1(f'{speaker}|{text}'.encode()).hexdigest()[:16]
    items.setdefault(key, {'key': key, 'lesson': lesson, 'kind': kind, 'speaker': speaker,
                           'text': text, 'voice': PEOPLE[speaker][0], 'who': PEOPLE[speaker][1]})


for f in files:
    d = json.loads(f.read_text())
    lid = d['id']
    for s in d['sections']:
        kind = s['type']
        if kind == 'listening':
            for i in s['items']:
                key = Path(i['audioFile']).stem
                items[key] = {
                    'key': key, 'lesson': lid, 'kind': 'listening', 'title': i['title']['tr'],
                    'parts': [{'speaker': ln['speaker'], 'text': ln['tr'], 'voice': PEOPLE[ln['speaker']][0],
                               'who': PEOPLE[ln['speaker']][1]}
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
                if turn.get('tr') and '…' not in turn['tr']:
                    add(lid, 'speaking', turn.get('speaker') or 'narrator', turn['tr'])
        elif kind in ('quiz', 'practice'):
            for i in s.get('items', []):
                if i.get('kind') == 'dictation':
                    add(lid, 'dictation', 'narrator', i['answer'])

(here / f'{name}.json').write_text(json.dumps(list(items.values()), ensure_ascii=False, indent=1))
chars = sum(len(i.get('text', '')) + sum(len(p['text']) for p in i.get('parts', [])) for i in items.values())
print(f'{name}.json: {len(items)} clips, {chars} characters')
