"""Build the list of Arabic texts to voice for some lessons (runs here, not in Cloud Shell).
   python3 tools/tts/make_list.py b1u01 1        -> tools/tts/b1u01-l1.json
Each entry: key (same as audioKey() in src/audio.ts), text (fully vowelled) and voice.
Dialogue lines get a voice per speaker (women's names -> female voices); everything else the narrator."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MARKS = re.compile('[\u064b-\u0652\u0670\u0656-\u065f\u06d6-\u06ed]')
NARRATOR = 'ar-XA-Chirp3-HD-Charon'
MALE = ['ar-XA-Chirp3-HD-Charon', 'ar-XA-Chirp3-HD-Puck', 'ar-XA-Chirp3-HD-Fenrir']
FEMALE = ['ar-XA-Chirp3-HD-Kore', 'ar-XA-Chirp3-HD-Aoede', 'ar-XA-Chirp3-HD-Leda']
FEMALE_NAMES = {'خديجة', 'مريم', 'فاطمة', 'زينب', 'عائشة', 'سارة', 'هند', 'ليلى', 'نورة', 'هدى', 'أمل', 'ندى', 'إلهام', 'سعاد', 'أسماء', 'رقية', 'حفصة', 'الأم', 'الزوجة'}


def norm(x: str) -> str:
    return re.sub(r'\s+', ' ', re.sub('[^\u0621-\u065f\u0670 0-9]', '', x)).strip()


def audio_key(ar: str, who: str = '') -> str:
    """Same as audioKey() in src/audio.ts; who = dialogue speaker (own file per speaker)."""
    s = norm(ar) + ('|' + norm(who) if who else '')
    h = 2166136261
    for c in s:
        h = ((h ^ ord(c)) * 16777619) & 0xFFFFFFFF
    n, out = h, ''
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    while True:
        n, r = divmod(n, 36)
        out = digits[r] + out
        if not n:
            return out


NARRATOR_F = 'ar-XA-Chirp3-HD-Kore'


def says_woman(text: str) -> bool:
    """Phrases said to or by a woman get the female narrator: حالُكِ، أَنْتِ، اسْمي خَديجَة."""
    words = re.findall('[\u0621-\u065f\u0670]+', text)
    for i, w in enumerate(words):
        if re.search('[كت]\u0650$', w):  # -kI / -tI: "you" to a woman
            return True
        bare = MARKS.sub('', w)
        if bare in FEMALE_NAMES or (i > 0 and MARKS.sub('', words[i - 1]) == 'اسمي' and bare.endswith('ة')):
            return True
        # a woman about herself: أَنا تُرْكِيَّةٌ، أَنا طالِبَةٌ، أَنا مُسافِرَةٌ
        if bare == 'أنا' and i + 1 < len(words) and MARKS.sub('', words[i + 1]).endswith('ة'):
            return True
    return False


def is_female(name: str) -> bool:
    n = MARKS.sub('', name).strip()
    first = n.split(' ')[0]  # مدير المدرسة is a man, الطالبة الأولى a woman
    return n in FEMALE_NAMES or first in FEMALE_NAMES or first.endswith('ة')


AR = re.compile('[\u0600-\u06ff]')
SKIP = {'title', 'note', 'tr', 'bt', 'ru', 'en', 'level'}
NOT_AR = re.compile('[A-Za-z\u0400-\u04ff]')  # Latin or Cyrillic: instructions, not for voicing


def collect(lessons):
    out = {}
    for l in lessons:
        for st in l['steps']:
            if st['t'] == 'homework':
                continue
            if st['t'] == 'dialogue':
                men, women = [], []
                for ln in st['lines']:
                    grp, pool = (women, FEMALE) if is_female(ln['s']) else (men, MALE)
                    if ln['s'] not in grp:
                        grp.append(ln['s'])
                    voice = pool[grp.index(ln['s']) % len(pool)]
                    out.setdefault(audio_key(ln['ar'], ln['s']), {'text': ln['ar'].strip(), 'voice': voice})

            if st['t'] == 'abc':  # the alphabet: names of letters, syllables and words; not the options or the questions
                said = [x for l in st.get('letters', []) for x in (l['say'], l['word']['ar'])] + [q['say'] for q in st.get('quiz', []) if 'say' in q]
                said += [x['ar'] for n in st.get('notes', []) for x in n['x']] + [r['ar'] for r in st.get('reads', [])]
                for x in said:
                    out.setdefault(audio_key(x), {'text': x.strip(), 'voice': NARRATOR_F if says_woman(x) and st['part'] != 'marks' else NARRATOR})
                continue

            def walk(x, key=None):
                if isinstance(x, dict):
                    for k, v in x.items():
                        if k not in SKIP and not (st['t'] == 'dialogue' and k == 'lines'):
                            walk(v, k)
                elif isinstance(x, list):
                    for v in x:
                        walk(v, key)
                elif isinstance(x, str) and AR.search(x) and not NOT_AR.search(x) and key not in ('s', 'img'):
                    out.setdefault(audio_key(x), {'text': x.strip(), 'voice': NARRATOR_F if says_woman(x) else NARRATOR})

            walk(st)
        for part in l.get('rule', []):  # examples of the explanation; "say" = recorded already with an exercise
            for e in part['e']:
                if 'say' not in e:
                    out.setdefault(audio_key(e['ar']), {'text': e['ar'], 'voice': NARRATOR_F if says_woman(e['ar']) else NARRATOR})
    return [{'key': k, **v} for k, v in out.items()]


def woman_speaks(text: str) -> bool:
    """Level 2 texts are long and full of genitives (في البَيْتِ), so only clear signs count:
    a short phrase said to a woman (-ki, أَنْتِ, a verb in -ti) or a woman about herself."""
    words = re.findall('[\u0621-\u065f\u0670]+', text)
    if len(words) > 12:
        return False
    for i, w in enumerate(words):
        bare = MARKS.sub('', w)
        if re.search('(\u0627\u0628|[^\u0627\u0644])\u0643\u0650$', w) and not bare.startswith('ال') and len(bare) > 3:
            return True
        if bare == 'أنت' and w.endswith('\u0650') or bare == 'أنا' and i + 1 < len(words) and MARKS.sub('', words[i + 1]).endswith('ة'):
            return True
    return False


def clean(t: str) -> str:
    """What is sent to the voice: signs it would misread become words or pauses (the key keeps the screen text)."""
    t = t.replace('ﷺ', ' صَلّى اللهُ عَلَيْهِ وَسَلَّمَ').replace('\u06dd', '.').replace('٪', ' بِالمِئَةِ')
    t = re.sub(r'[(]\s*[0-9٠-٩]+\s*[)]', ' ', t)  # numbers of gaps
    t = re.sub(r'\[[^\]]*\]', ' ', re.sub(r'\([^()]*: ?[٠-٩–،-]+\)', ' ', t))  # surah and verse
    t = re.sub(r'\([^()ـ]{0,8}ـ[^()]{0,8}\)', ' ', t).replace('ـ', '')  # letter shapes
    t = re.sub('[﴿﴾*«»\\[\\]()]', ' ', t)
    t = re.sub(r'(?<=[٠-٩])\s*[–-]\s*(?=[٠-٩])', ' إِلى ', t)
    t = re.sub(r'\s*(…|\.\.\.|/|←| – | \+ |–)\s*', '، ', t)
    t = re.sub(r'\s+([،.؟!:؛])', r'\1', re.sub(r'\s+', ' ', t))
    return re.sub(r'([،.؟!:؛])[،؛\s]*،', r'\1', t).strip(' ،')


DIGITS = lambda t: re.findall('[٠-٩]+', t)
clash = set()  # digits are not part of the key: two texts that differ only in them would share one recording


def played(lessons):
    """Only what has a play button or sounds on a tap in src/steps/Steps.tsx (not the answer options)."""
    out = {}

    def add(ar, who='', voice=''):
        # an ending shown alone (ـُ, ـَ) cannot be said
        if ar and AR.search(ar) and not NOT_AR.search(ar) and not re.search('(^|[ :])ـ+[\u064b-\u0652]', ar):
            t = re.sub(r'\s+', ' ', ar).strip()
            k = audio_key(ar, who)
            if k in out and DIGITS(out[k]['text']) != DIGITS(t):
                clash.add(k)
            # the key is made from the text exactly as the app has it
            out.setdefault(audio_key(ar, who), {'text': t, 'voice': voice or (NARRATOR_F if woman_speaks(t) else NARRATOR)})

    for l in lessons:
        for st in l['steps']:
            t = st['t']
            if t == 'dialogue':
                men, women = [], []
                for ln in st['lines']:
                    grp, pool = (women, FEMALE) if is_female(ln['s']) else (men, MALE)
                    if ln['s'] not in grp:
                        grp.append(ln['s'])
                    add(ln['ar'], ln['s'], pool[grp.index(ln['s']) % len(pool)])
            elif t == 'text':
                add(' '.join(x for x in re.split(r'\n\s*\n|\n', st.get('ar') or '') if x.strip()))
            elif t in ('vocab', 'repeat'):
                for x in st['items']:
                    add(x['ar'])
            elif t == 'choice':
                add(st.get('text'))
                for x in st['items']:
                    add(x.get('say') or (x.get('q') if x.get('hideText') else None))
            elif t == 'match':
                for x in st['pairs']:
                    add(x['ar'])
            elif t in ('order', 'trace'):
                for x in st['items']:
                    if t == 'order' or MARKS.search(x):  # copying words have no vowel marks: the voice would guess
                        add(x)
            elif t == 'drill':
                for x in st['example'] + [m for it in st['items'] for m in it['model']]:
                    add(x)
            elif t == 'table':
                for x in [y for row in st['rows'] for cell in row for y in cell]:
                    add(x)
            elif t == 'sounds':
                for x in [y for p in st['pairs'] for w in p['words'] for y in w]:
                    add(x)
            elif t == 'answer':
                add(st.get('text'))
                for x in st['items']:
                    add(x['q'])
                    add(x['a'])
        for part in l.get('rule', []):
            for e in part['e']:
                add(e.get('say') or e['ar'])
    return [{'key': k, **v} for k, v in out.items()]


TANWIN = {'\u064c': '\u064f\u0646\u0652', '\u064d': '\u0650\u0646\u0652', '\u064b': '\u064e\u0646\u0652'}


def spelled(word: str) -> str:
    """بابٌ -> بابُنْ, شَجَرَةٌ -> شَجَرَتُنْ, كِتابًا -> كِتابَنْ: the voice often drops the ending of a single word."""
    w = re.sub('[.!؟،:]+$', '', word.strip())
    m = re.fullmatch('([\u0621-\u065f\u0670]+?)(\u0629?)(\u0651?)([\u064b-\u064d])([\u0627\u0649]?)', w)
    if not m:
        return ''
    return m[1] + ('\u062a' if m[2] else '') + m[3] + TANWIN[m[4]]


def level2():
    """python3 tools/tts/make_list.py b2 -> tools/tts/b2.json: level 2 without the texts already recorded, and
    second takes of single words with the ending spelled out (key-b) for both levels, to pick the better one."""
    clips = json.loads((ROOT / 'public/audio/manifest.json').read_text())
    items = {}
    for f in sorted((ROOT / 'public/content/b2').glob('b2u*.json')):
        for i in played(json.loads(f.read_text())['lessons']):
            if DIGITS(items.setdefault(i['key'], i)['text']) != DIGITS(i['text']):
                clash.add(i['key'])
    items = {k: {**i, 'text': clean(i['text'])} for k, i in items.items()
             if k not in clips and k not in clash and re.search('[\u0621-\u063a\u0641-\u064a]', i['text'])}
    words = dict(items)
    for f in sorted((ROOT / 'public/content/b1').glob('b1u*.json')):
        for i in collect(json.loads(f.read_text())['lessons']):
            if i['key'] in clips:
                words.setdefault(i['key'], i)
    b = [{'key': k + '-b', 'text': spelled(i['text']), 'voice': i['voice']} for k, i in words.items() if spelled(i['text'])]
    # single corrections the owner heard in the alphabet lesson: several takes each
    fix = {audio_key('سُ'): ['سُو', 'سُ.', 'سُوْ!', 'سو', 'سُسُ', 'صُ'], audio_key('بَا'): ['بَا.', 'با', 'بَآ', 'بَاا', 'بَا بَا', 'بَابَا'],
           audio_key('أَخٌ'): ['أَخُنْ', 'أَخُن', 'أَخٌ', 'أَخُونْ']}
    c = [{'key': f'{k}-t{n}', 'text': t, 'voice': NARRATOR} for k, ts in fix.items() for n, t in enumerate(ts, 1)]
    res = list(items.values()) + b + c
    (Path(__file__).parent / 'b2.json').write_text(json.dumps(res, ensure_ascii=False, indent=0))
    print('level 2', len(items), 'second takes', len(b), 'corrections', len(c), 'chars', sum(len(i['text']) for i in res), 'longest', max(len(i['text']) for i in res))


def level(lv: str):
    """python3 tools/tts/make_list.py b3 -> tools/tts/b3.json: a new level (played texts without a recording);
    single words with a case ending are sent spelled out at once (the voice drops it otherwise)."""
    clips = json.loads((ROOT / 'public/audio/manifest.json').read_text())
    items = {}
    others = [p for p in ('b1', 'b2', 'b3', 'b4') if p < lv]  # texts of earlier lists are voiced there
    done = {i['key'] for p in others if (Path(__file__).parent / f'{p}.json').exists() for i in json.loads((Path(__file__).parent / f'{p}.json').read_text())}
    for f in sorted((ROOT / f'public/content/{lv}').glob(f'{lv}u*.json')):
        for i in played(json.loads(f.read_text())['lessons']):
            if DIGITS(items.setdefault(i['key'], i)['text']) != DIGITS(i['text']):
                clash.add(i['key'])
    res = []
    for k, i in items.items():
        if k in clips or k in done or k in clash or not re.search('[\u0621-\u063a\u0641-\u064a]', i['text']):
            continue
        t = re.sub(r'(?<=[^\s(])\s*\((?!\s*[0-9٠-٩]+\s*\))', '، (', i['text'])  # a pause before what stands in brackets
        t = clean(re.sub(r'\s*×\s*', '، ', t).replace('•', ' '))
        if len(MARKS.sub('', t)) < 2:
            continue
        res.append({**i, 'text': spelled(t) or t})
    (Path(__file__).parent / f'{lv}.json').write_text(json.dumps(res, ensure_ascii=False, indent=0))
    print(lv, len(res), 'texts', sum(len(i['text']) for i in res), 'chars, longest', max(len(i['text']) for i in res), 'same but for digits', len(clash))


def missing():
    """python3 tools/tts/make_list.py missing -> tools/tts/b1-missing.json: every text of level 1 without a recording"""
    clips = json.loads((ROOT / 'public/audio/manifest.json').read_text())
    items = {i['key']: i for f in sorted((ROOT / 'public/content/b1').glob('b1u*.json')) for i in collect(json.loads(f.read_text())['lessons'])}
    items = [i for k, i in items.items() if k not in clips and re.search('[\u0621-\u063a\u0641-\u064a]', i['text'])]
    (Path(__file__).parent / 'b1-missing.json').write_text(json.dumps(items, ensure_ascii=False, indent=1))
    print('missing', len(items))


if __name__ == '__main__':
    if sys.argv[1:] == ['missing']:
        sys.exit(missing())
    if sys.argv[1:] == ['b2']:
        sys.exit(level2())
    if sys.argv[1:] in (['b3'], ['b4']):
        sys.exit(level(sys.argv[1]))
    unit, *ns = sys.argv[1:]
    data = json.loads((ROOT / f'public/content/{unit[:unit.index("u")]}/{unit}.json').read_text())
    lessons = [l for l in data['lessons'] if not ns or str(l['n']) in ns]
    items = collect(lessons)
    name = f'{unit}-l{"-".join(ns)}' if ns else unit
    (Path(__file__).parent / f'{name}.json').write_text(json.dumps(items, ensure_ascii=False, indent=1))
    print(name, len(items), 'texts', sum(len(i['text']) for i in items), 'chars')
