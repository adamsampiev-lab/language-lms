#!/usr/bin/env python3
"""Adds starter grammar practice questions to every lesson's grammar section.

    python3 tool/make_practice.py            # fill sections that have none
    python3 tool/make_practice.py --force    # rebuild all generated sets

Each grammar section gets a "practice" list. One item is one sentence with
one gap, written in curly brackets, plus wrong options for "pick the word":

    {"tr": "Her gece {okurum}.", "en": "I read every night.",
     "wrong": ["okursun", "okur"], "auto": true}

The tutor edits the list in the Tutor area as plain lines:
    Her gece {okurum}. = I read every night. | okursun, okur

Where the questions come from (all from the lesson itself):
  1. the grammar tables: "oku- · ben → {okurum}", wrong = other forms in
     the same row or column;
  2. the grammar examples and the lesson's dialogue and reading sentences:
     the gap is a word that appears in a table or carries an ending named in
     the explanation (e.g. -(y)ken, -mAz). Wrong options are the same word
     with the wrong vowel harmony, or other answers from the same topic.

Sets the tutor has edited (items without "auto") are never overwritten.
The app builds the "put the words in order" questions from these
sentences when a student practises, so nothing else is stored.
"""

import json, os, random, re, sys

ROOT = os.path.join(os.path.dirname(__file__), '..')
CONTENT = os.path.join(ROOT, 'assets', 'content')
TARGET = 'tr'
MAX_ITEMS = 14
# Hand-written questions for topics with too few usable sentences.
EXTRA = {k: v for k, v in json.load(open(os.path.join(os.path.dirname(__file__), 'practice_extra.json'))).items()
         if not k.startswith('_')}

# o/ö are left alone: they appear in endings that never change (-yor).
BACK_FRONT = {'a': 'e', 'e': 'a', 'ı': 'i', 'i': 'ı', 'u': 'ü', 'ü': 'u'}
ROUND = {'ı': 'u', 'u': 'ı', 'i': 'ü', 'ü': 'i'}
VOWELS = set('aeıioöuü')


def words(s):
    return re.findall(r"[\wçğıöşüâîûÇĞİÖŞÜÂÎÛ']+", s)


def fold(w):
    return w.replace('İ', 'i').replace('I', 'ı').lower()


def tx(v, lang='en'):
    if isinstance(v, dict):
        return v.get(lang) or v.get('en') or ''
    return v or ''


def sentences(text):
    parts = re.split(r'(?<=[.!?…])\s+', text.replace('\n', ' ').strip())
    return [p.strip() for p in parts if len(words(p)) >= 3]


def suffix_patterns(text):
    """Regexes for endings written like -(y)ken, -mAz, -(I)yordu, -lI."""
    pats = []
    for m in re.finditer(r"(?<![\w])-\(?[a-zçğıöşüAIDC()]+", text):
        raw = m.group(0)[1:]
        core = re.sub(r'\([^)]*\)', '', raw)
        if len(core) < 2:
            continue
        rx = ''
        i = 0
        while i < len(raw):
            ch = raw[i]
            if ch == '(':
                j = raw.find(')', i)
                if j < 0:
                    break
                inner = raw[i + 1:j]
                rx += '(?:' + ''.join(conv(c) for c in inner) + ')?'
                i = j + 1
                continue
            if ch == ')':
                i += 1
                continue
            rx += conv(ch)
            i += 1
        pats.append(re.compile(rx))
    return pats


def conv(c):
    return {'A': '[ae]', 'I': '[ıiuü]', 'D': '[dt]', 'C': '[cç]'}.get(c, re.escape(c))


SKIP_HEAD = re.compile(r'mean|english|translat|example|use|note|when', re.I)


STOP = {'positive', 'negative', 'question', 'yes', 'no', 'formal', 'informal'}


def ok_cell(cell):
    return cell.lower() not in STOP and 3 <= len(cell) <= 30 and 1 <= len(words(cell)) <= 2 and not re.search(r'[()/…=+]', cell) \
        and not cell.startswith('-')


def table_forms(points):
    """{folded cell: (row, column, table)} for one-word cells."""
    out = {}
    for p in points:
        t = p.get('table') or []
        for r, row in enumerate(t[1:], 1):
            for c, cell in enumerate(row[1:], 1):
                cell = str(cell).strip()
                if ok_cell(cell) and c < len(t[0]) and not SKIP_HEAD.search(str(t[0][c])):
                    out.setdefault(fold(cell), (r, c, t))
    return out


def harmony_wrong(w, start, end):
    """The word with the vowels of [start:end] switched (wrong harmony)."""
    outs = []
    for table in (BACK_FRONT, ROUND):
        chars = list(w)
        changed = False
        for i in range(start, end):
            if chars[i] in table:
                chars[i] = table[chars[i]]
                changed = True
        if changed:
            outs.append(''.join(chars))
    return outs


def pick_gap(sentence, forms, pats):
    """(word, wrong-option candidates) for the best gap, or None."""
    best = None
    for pos, w in enumerate(words(sentence)):
        f = fold(w)
        if len(f) < 3:
            continue
        if f in forms:
            r, c, t = forms[f]
            same = [str(x) for x in t[r][1:] if fold(str(x)) != f]
            col = [str(row[c]) for row in t[1:] if c < len(row) and fold(str(row[c])) != f]
            score = 3
            cand = same + col
            span = None
        else:
            score, cand, span = 0, [], None
            for p in pats:
                for m in p.finditer(f):
                    if m.start() < 2 or m.end() - m.start() < 2:
                        continue
                    s = 2 if m.end() == len(f) else 1
                    if s > score:
                        score, span = s, (m.start(), m.end())
            if not score:
                continue
            cand = harmony_wrong(w, *span)
        if w[0].isupper() and sentence.strip().find(w) > 0:
            continue  # a name in mid-sentence
        # On a tie, the later word wins: Turkish puts the verb (where most
        # endings are) at the end.
        if best is None or (score, pos) > (best[0], best[3]):
            best = (score, w, cand, pos)
    return None if best is None else (best[1], best[2])


def clean_wrong(answer, cand, pool, rng):
    seen = {fold(answer)}
    out = []
    for c in cand:
        c = c.strip()
        if c and fold(c) not in seen and ok_cell(c) and len(words(c)) == len(words(answer)):
            seen.add(fold(c))
            out.append(c)
        if len(out) == 2:
            return out
    # Other answers from the same topic, only if they end alike (same kind
    # of word), so the wrong option is a real alternative.
    end = fold(answer)[-2:]
    others = sorted({p for p in pool if fold(p) not in seen and fold(p)[-2:] == end
                     and len(words(p)) == len(words(answer))})
    rng.shuffle(others)
    for o in others:
        out.append(o)
        seen.add(fold(o))
        if len(out) == 2:
            break
    return out


def lesson_sentences(L):
    out = []
    for s in L['sections']:
        if s['type'] in ('roleplayDialogue', 'dialogue'):
            for ln in s.get('lines', []):
                t, e = ln.get(TARGET, ''), ln.get('en', '')
                if t and e and 3 <= len(words(t)) <= 12:
                    out.append((t, e))
        if s['type'] == 'reading':
            ts, es = sentences(s.get('text', '')), sentences(tx(s.get('translation')))
            if len(ts) == len(es):
                out += [(a, b) for a, b in zip(ts, es) if 3 <= len(words(a)) <= 14]
    return out


def make_items(L, sec, rng):
    points = sec.get('points', [])
    forms = table_forms(points)
    text = ' '.join(tx(p.get('heading')) + ' ' + tx(p.get('explanation')) for p in points)
    text += ' ' + ' '.join(L.get('grammarFocus', []))
    pats = suffix_patterns(text)

    raw = []  # (tr with gap, en, wrong candidates, answer)
    # 1. Example sentences first: they were written for this rule.
    for p in points:
        for ex in p.get('examples', []):
            t, e = ex.get(TARGET, ''), ex.get('en', '')
            g = pick_gap(t, forms, pats) if t else None
            if g:
                raw.append((t, e, g[1], g[0]))
    # 2. Sentences from the lesson's dialogue and reading.
    used = {r[0] for r in raw}
    extra = []
    for t, e in lesson_sentences(L):
        if t in used:
            continue
        g = pick_gap(t, forms, pats)
        if g:
            extra.append((t, e, g[1], g[0]))
    rng.shuffle(extra)
    raw += extra[:max(0, 10 - len(raw))]
    # 3. Table drills, to fill up.
    drills = []
    for p in points:
        t = p.get('table') or []
        if len(t) < 2:
            continue
        head = t[0]
        for row in t[1:]:
            for c, cell in enumerate(row[1:], 1):
                cell = str(cell).strip()
                if c >= len(head) or not ok_cell(cell) or SKIP_HEAD.search(str(head[c])):
                    continue
                rh, ch = str(row[0]).strip(), str(head[c]).strip()
                if not rh or not ch or len(rh) > 24 or len(ch) > 24:
                    continue
                cand = [str(x) for k, x in enumerate(row[1:], 1)
                        if str(x).strip() != cell and k < len(head) and not SKIP_HEAD.search(str(head[k]))]
                h = tx(p.get('heading')).strip()
                lead = f'{h}: ' if h and len(h) <= 28 else ''
                sep = ' ' if ch.startswith('+') else ' · '
                drills.append((f'{lead}{rh}{sep}{ch} → ', '', cand, cell))
    rng.shuffle(drills)
    raw += drills[:max(3, MAX_ITEMS - len(raw))] if drills else []

    pool = [r[3] for r in raw]
    items, seen = [], set()
    for t, e, cand, ans in raw[:MAX_ITEMS]:
        if t.endswith('→ '):
            gapped = t + '{' + ans + '}'
        else:
            gapped = re.sub(r'(?<![\wçğıöşü])' + re.escape(ans) + r'(?![\wçğıöşü])', '{' + ans + '}', t, count=1)
        if '{' not in gapped or gapped in seen:
            continue
        seen.add(gapped)
        item = {'tr': gapped, 'en': e, 'wrong': clean_wrong(ans, cand, pool, rng), 'auto': True}
        if not e:
            del item['en']
        items.append(item)
    for t, e, *wrong in EXTRA.get(L['id'], []):
        if t not in seen:
            seen.add(t)
            items.append({'tr': t, 'en': e, 'wrong': wrong, 'auto': True})
    return items


def main():
    force = '--force' in sys.argv
    index = json.load(open(os.path.join(CONTENT, 'index.json')))
    total, thin = 0, []
    for unit_path in index['units']:
        udir = os.path.join(CONTENT, os.path.dirname(unit_path))
        unit = json.load(open(os.path.join(CONTENT, unit_path)))
        for lid in unit['lessons']:
            path = os.path.join(udir, f"lesson-{lid.split('-l')[-1]}.json")
            L = json.load(open(path))
            changed = False
            for sec in L['sections']:
                if sec.get('type') != 'grammar':
                    continue
                old = sec.get('practice') or []
                if old and (not force or any(not it.get('auto') for it in old)):
                    total += len(old)
                    continue
                items = make_items(L, sec, random.Random(L['id']))
                sec['practice'] = items
                total += len(items)
                changed = True
                if len(items) < 6:
                    thin.append((L['id'], len(items)))
            if changed:
                with open(path, 'w') as f:
                    json.dump(L, f, ensure_ascii=False, indent=2)
                    f.write('\n')
    print(f'{total} practice questions')
    if thin:
        print('thin topics:', thin)


if __name__ == '__main__':
    main()
