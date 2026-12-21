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
FEMALE_NAMES = {'خديجة', 'مريم', 'فاطمة', 'زينب', 'عائشة', 'سارة', 'هند', 'ليلى', 'نورة', 'هدى', 'أمل', 'ندى', 'إلهام', 'سعاد', 'أسماء', 'رقية', 'حفصة'}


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
    return n in FEMALE_NAMES or n.endswith('ة')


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
    return [{'key': k, **v} for k, v in out.items()]


if __name__ == '__main__':
    unit, *ns = sys.argv[1:]
    data = json.loads((ROOT / f'public/content/{unit[:unit.index("u")]}/{unit}.json').read_text())
    lessons = [l for l in data['lessons'] if not ns or str(l['n']) in ns]
    items = collect(lessons)
    name = f'{unit}-l{"-".join(ns)}' if ns else unit
    (Path(__file__).parent / f'{name}.json').write_text(json.dumps(items, ensure_ascii=False, indent=1))
    print(name, len(items), 'texts', sum(len(i['text']) for i in items), 'chars')
