"""Tiny authoring helpers for lesson files. Write lessons as Python calls, run build.py, get JSON in public/content.

Arabic is always written fully vowelled. Transliteration is written once, in Latin; the Cyrillic version is made
from it by cyr() so the two never disagree. Pass a 5th item (a Cyrillic string) to override a single phrase.
"""
import re

# ---------------------------------------------------------------- Latin -> Cyrillic transliteration
_DI = {'dh': 'з', 'th': 'с', 'kh': 'х', 'sh': 'ш', 'gh': 'г', 'ay': 'ей', 'aw': 'ау'}
_ONE = {
    'ā': 'а', 'ī': 'и', 'ū': 'у', 'a': 'а', 'i': 'и', 'u': 'у', 'b': 'б', 't': 'т', 'j': 'дж', 'ḥ': 'х', 'd': 'д',
    'r': 'р', 'z': 'з', 's': 'с', 'ṣ': 'с', 'ḍ': 'д', 'ṭ': 'т', 'ẓ': 'з', 'ʿ': 'ʿ', 'f': 'ф', 'q': 'к', 'k': 'к',
    'l': 'л', 'm': 'м', 'n': 'н', 'h': 'х', 'w': 'в', 'y': 'й', 'ʾ': 'ʼ', 'e': 'е', 'o': 'о', 'c': 'к', 'g': 'г', 'p': 'п', 'v': 'в', 'x': 'кс',
}


def cyr(lat: str) -> str:
    out = []
    i = 0
    while i < len(lat):
        ch = lat[i]
        low = lat[i:i + 2].lower()
        if low in _DI:
            c = _DI[low]
            out.append(c.capitalize() if ch.isupper() else c)
            i += 2
            continue
        if ch.lower() in _ONE:
            c = _ONE[ch.lower()]
            if c == 'ʼ' and (i == 0 or lat[i - 1] in ' -'):
                c = ''  # a word-initial hamza is not written
            out.append(c.capitalize() if ch.isupper() else c)
        else:
            out.append(ch)
        i += 1
    s = ''.join(out)
    s = re.sub(r'([Йй])а', lambda m: 'Я' if m.group(1) == 'Й' else 'я', s)
    s = re.sub(r'([Йй])у', lambda m: 'Ю' if m.group(1) == 'Й' else 'ю', s)
    return s


# ---------------------------------------------------------------- building blocks
def ph(ar, tl, en, ru, tl_ru=None):
    return {'ar': ar, 'tl': {'en': tl, 'ru': tl_ru or cyr(tl)}, 'en': en, 'ru': ru}


def _p(t):
    return ph(*t)


def L(en, ru=None, ar=None):
    d = {'en': en}
    if ru is not None:
        d['ru'] = ru
    if ar is not None:
        d['ar'] = ar
    return d


_TITLES = {
    'warmup': ('تَمْهِيد', 'Warm-up', 'Разминка'),
    'vocabulary': ('كَلِمَات', 'Words', 'Слова'),
    'dialogue': ('حِوَار', 'Role-play', 'Диалог'),
    'grammar': ('قَوَاعِد', 'Grammar', 'Грамматика'),
    'quiz': ('تَدْرِيب', 'Practice', 'Практика'),
    'reading': ('قِرَاءَة', 'Reading', 'Чтение'),
    'listening': ('اِسْتِمَاع', 'Listening', 'Аудирование'),
    'speaking': ('مُحَادَثَة', 'Speaking', 'Говорение'),
    'writing': ('كِتَابَة', 'Writing', 'Письмо'),
    'matching': ('لُعْبَة', 'Game', 'Игра'),
    'homework': ('وَاجِب', 'Homework', 'Домашнее задание'),
    'video': ('فِيدْيُو', 'Video', 'Видео'),
}


def _title(kind, title=None):
    if title:
        return title
    ar, en, ru = _TITLES[kind]
    return L(en, ru, ar)


def warmup(*prompts, live=None, title=None):
    d = {'type': 'warmup', 'title': _title('warmup', title), 'prompts': [L(*p) for p in prompts]}
    if live:
        d['liveNote'] = L(*live)
    return d


def words(*items, title=None, use=None):
    d = {'type': 'vocabulary', 'title': _title('vocabulary', title), 'items': [_p(t) for t in items]}
    return d


def dialogue(setting, *lines, title=None):
    return {
        'type': 'roleplayDialogue', 'title': _title('dialogue', title), 'setting': L(*setting),
        'lines': [dict(ph(*t[1:]), speaker=t[0]) for t in lines],
    }


def cell(c):
    return L(*c) if isinstance(c, tuple) else c


def gp(head, text, table=None, ex=None):
    d = {'heading': L(*head), 'explanation': L(*text)}
    if table:
        d['table'] = [[cell(c) for c in row] for row in table]
    if ex:
        d['examples'] = [_p(t) for t in ex]
    return d


def grammar(*points, title=None):
    return {'type': 'grammar', 'title': _title('grammar', title), 'points': list(points)}


def mcq(q, options, answer):
    """q = (arabic_or_'', english, russian). answer = index of the right option."""
    ar, en, ru = q
    d = {'en': en, 'ru': ru}
    if ar:
        d['ar'] = ar
    return {'kind': 'mcq', 'question': d, 'options': options, 'answer': answer}


def tf(ar, en, ru, truth):
    return {'kind': 'trueFalse', 'statement': {'ar': ar, 'en': en, 'ru': ru}, 'answer': truth}


def order(prompt, words_, answer):
    return {'kind': 'order', 'prompt': L(*prompt), 'words': words_, 'answer': answer}


def gap(prompt, before, after, answers):
    d = {'kind': 'gap', 'prompt': L(*prompt), 'answer': answers if isinstance(answers, list) else [answers]}
    if before:
        d['before'] = before
    if after:
        d['after'] = after
    return d


def quiz(*items, title=None):
    return {'type': 'quiz', 'title': _title('quiz', title), 'items': list(items)}


def reading(ar, tl, tr, glossary=(), questions=(), title=None):
    d = {
        'type': 'reading', 'title': _title('reading', title), 'text': {'ar': ar},
        'tl': {'en': tl, 'ru': cyr(tl)}, 'translation': L(*tr),
    }
    if glossary:
        d['glossary'] = [_p(t) for t in glossary]
    if questions:
        d['questions'] = list(questions)
    return d


def listening(ar, title_item, questions=(), title=None):
    """title_item = (arabic, english, russian) shown above the player; ar = the text the voice reads."""
    t_ar, t_en, t_ru = title_item
    return {
        'type': 'listening', 'title': _title('listening', title),
        'items': [{'title': L(t_en, t_ru, t_ar), 'transcript': {'ar': ar}, 'questions': list(questions)}],
    }


def speaking(task, *turns, title=None):
    """turn = (speaker, ar, tl, en, ru, model_answer)"""
    out = []
    for t in turns:
        d = dict(ph(*t[1:5]), speaker=t[0])
        if len(t) > 5 and t[5]:
            d['modelAnswer'] = t[5]
        out.append(d)
    return {'type': 'speaking', 'title': _title('speaking', title), 'task': L(*task), 'turns': out}


def writing(prompt, model=None, checks=(), title=None):
    d = {'type': 'writing', 'title': _title('writing', title), 'prompt': L(*prompt)}
    if model:
        d['modelAnswer'] = model
    if checks:
        d['selfCheckList'] = [L(*c) for c in checks]
    return d


def matching(*pairs, title=None):
    return {'type': 'matching', 'title': _title('matching', title), 'pairs': [list(p) for p in pairs]}


def homework(task):
    return {'type': 'homework', 'title': _title('homework'), 'task': L(*task)}


def video(desc, title=None):
    return {'type': 'video', 'title': _title('video', title), 'description': L(*desc)}


def lesson(level, unit, n, title, minutes, sections, grammar_focus=()):
    """title = (arabic, english, russian)"""
    ar, en, ru = title
    fixed = []
    for sec in sections:  # a matching game written inside quiz(...) becomes its own section after the quiz
        if sec['type'] == 'quiz' and any(i.get('type') == 'matching' for i in sec['items']):
            games = [i for i in sec['items'] if i.get('type') == 'matching']
            sec = dict(sec, items=[i for i in sec['items'] if i.get('type') != 'matching'])
            fixed.append(sec)
            fixed.extend(games)
        else:
            fixed.append(sec)
    sections = fixed
    return {
        'id': f'{level}-u{unit:02d}-c{n:02d}', 'title': L(en, ru, ar), 'estimatedMinutes': minutes,
        'grammarFocus': [L(*g) for g in grammar_focus], 'sections': sections,
    }


def unit(title, summary, can_do):
    ar, en, ru = title
    return {'title': L(en, ru, ar), 'summary': L(*summary), 'canDo': [L(*c) for c in can_do]}
