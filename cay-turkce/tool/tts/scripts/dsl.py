# Small helpers for the level files. L(lesson id, ...) registers one lesson.
LESSONS, UNITS = {}, {}

def t(title, script, rate=None):
    """One listening track. script: 'who: words' turns separated by newlines."""
    lines = []
    for ln in script.strip().split('\n'):
        who, text = ln.strip().split(': ', 1)
        lines.append({'speaker': who, 'tr': text})
    return {'title': title, 'lines': lines, **({'rate': rate} if rate else {})}

def M(tr, en, options, answer):
    return {'kind': 'mcq', 'question': {'tr': tr, 'en': en}, 'options': options, 'answer': answer}

def TF(tr, en, answer):
    return {'kind': 'trueFalse', 'statement': {'tr': tr, 'en': en}, 'answer': answer}

def U(level, unit, tr, en):
    UNITS[(level, unit)] = {'tr': tr, 'en': en}

def L(lid, *tracks, q=None, pairs=None, title=None, tutor=None, study=None, also=None):
    LESSONS[lid] = {'tracks': list(tracks), 'q': q, 'pairs': pairs, 'title': title, 'tutor': tutor, 'study': study, 'also': also}
