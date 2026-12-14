#!/usr/bin/env python3
"""Make the starter "Additional materials" for every lesson: two PDFs each.

  python3 tool/make_materials.py

For each lesson in assets/content/index.json this writes

  web/materials/<lessonId>-grammar.pdf   Grammar practice
  web/materials/<lessonId>-reading.pdf   Reading practice

and adds both to the lesson's "handouts" list (marked "starter": true), so
they show under "Additional materials" after Homework. The files ship with
the web app (Firebase Hosting serves web/), so they cost nothing in Storage.
Running the script again rebuilds the PDFs and never duplicates entries.

The exercises are built from the lesson's own material (grammar points,
dialogue, reading text, words) but in new formats for paper practice:
gap fill with a word bank, translation, word order, find-the-word, who says
it, matching sentences, discussion. Each PDF ends with an answer key.

Needs: pip install reportlab
"""
import json, os, random, re, sys

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
CONTENT = os.path.join(ROOT, 'assets', 'content')
OUT = os.path.join(ROOT, 'web', 'materials')
CFG = json.load(open(os.path.join(ROOT, 'assets', 'config', 'app_config.json'), encoding='utf-8'))
APP = CFG['appName']
TARGET = CFG['targetLanguage']['code']

# Brand colours ("Lale 2"): brick red and charcoal.
RED = HexColor('#A3262A')
INK = HexColor('#24201F')
MUTED = HexColor('#6B6360')
SOFT = HexColor('#F6ECEA')
LINE = HexColor('#E3D9D6')

FONTS = os.path.join(ROOT, 'assets', 'fonts')
pdfmetrics.registerFont(TTFont('Body', os.path.join(FONTS, 'Figtree-Regular.ttf')))
pdfmetrics.registerFont(TTFont('BodyMed', os.path.join(FONTS, 'Figtree-Medium.ttf')))
pdfmetrics.registerFont(TTFont('BodyBold', os.path.join(FONTS, 'Figtree-Bold.ttf')))
pdfmetrics.registerFont(TTFont('Head', os.path.join(FONTS, 'BricolageGrotesque-Bold.ttf')))
pdfmetrics.registerFontFamily('Body', normal='Body', bold='BodyBold', italic='Body', boldItalic='BodyBold')

S = {
    'title': ParagraphStyle('title', fontName='Head', fontSize=22, leading=26, textColor=INK, spaceAfter=2),
    'sub': ParagraphStyle('sub', fontName='Body', fontSize=10.5, leading=14, textColor=MUTED),
    'h2': ParagraphStyle('h2', fontName='Head', fontSize=14, leading=18, textColor=RED, spaceBefore=12, spaceAfter=4),
    'h3': ParagraphStyle('h3', fontName='BodyBold', fontSize=11.5, leading=15, textColor=INK, spaceBefore=6, spaceAfter=2),
    'body': ParagraphStyle('body', fontName='Body', fontSize=10.5, leading=15, textColor=INK, alignment=TA_LEFT),
    'inst': ParagraphStyle('inst', fontName='Body', fontSize=9.5, leading=13, textColor=MUTED, spaceAfter=6),
    'item': ParagraphStyle('item', fontName='Body', fontSize=10.5, leading=17, textColor=INK, leftIndent=14, firstLineIndent=-14),
    'text': ParagraphStyle('text', fontName='Body', fontSize=11, leading=17, textColor=INK),
    'key': ParagraphStyle('key', fontName='Body', fontSize=9.5, leading=13, textColor=INK, leftIndent=12, firstLineIndent=-12),
    'small': ParagraphStyle('small', fontName='Body', fontSize=8.5, leading=11, textColor=MUTED),
}
BLANK = '_' * 14


def esc(t):
    return (str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))


def tx(v, lang='en'):
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        return v.get(lang) or v.get('en') or next((x for x in v.values() if isinstance(x, str) and x), '')
    return ''


def words(s):
    return re.findall(r"[\wçğıöşüâîûÇĞİÖŞÜÂÎÛ']+", s)


def fold(w):
    return w.replace('İ', 'i').replace('I', 'ı').lower()


def sentences(text):
    parts = re.split(r'(?<=[.!?…])\s+', text.replace('\n', ' ').strip())
    return [p.strip() for p in parts if len(words(p)) >= 3]


def header(story, kind, L, level_name):
    story.append(Paragraph(esc(APP) + ' · ' + esc(kind), S['sub']))
    story.append(Paragraph(esc(tx(L['title'], TARGET)), S['title']))
    sub = f"{esc(L['level'])} {esc(level_name)} · Unit {L['unit']} · Lesson {L['lesson']} · {esc(tx(L['title'], 'en'))}"
    story.append(Paragraph(sub, S['sub']))
    story.append(Paragraph('Name: ______________________    Date: ____________', S['sub']))
    story.append(Spacer(1, 6))


def box(flowables, bg=SOFT):
    t = Table([[flowables]], colWidths=[174 * mm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), bg),
        ('BOX', (0, 0), (-1, -1), 0.6, LINE),
        ('LEFTPADDING', (0, 0), (-1, -1), 10), ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    return t


def grid(rows):
    cells = [[Paragraph(('<b>%s</b>' if r == 0 else '%s') % esc(c), S['body']) for c in row] for r, row in enumerate(rows)]
    n = max(len(r) for r in cells)
    for r in cells:
        r += [''] * (n - len(r))
    t = Table(cells, hAlign='LEFT')
    t.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, LINE),
        ('BACKGROUND', (0, 0), (-1, 0), SOFT),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    return t


def word_bank(items):
    return box([Paragraph('<b>Word bank:</b>  ' + '   ·   '.join(esc(w) for w in items), S['body'])])


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Body', 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(18 * mm, 10 * mm, f'{APP} · {doc.kind} · {doc.lesson_id}')
    canvas.drawRightString(192 * mm, 10 * mm, str(canvas.getPageNumber()))
    canvas.setStrokeColor(RED)
    canvas.setLineWidth(2)
    canvas.line(18 * mm, 287 * mm, 192 * mm, 287 * mm)
    canvas.restoreState()


def build(path, kind, lesson_id, story):
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm,
                            bottomMargin=16 * mm, title=f'{kind} – {lesson_id}', author=APP)
    doc.kind, doc.lesson_id = kind, lesson_id
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


# ---------------------------------------------------------------- helpers

def lesson_sentences(L):
    """(Turkish, English, speaker) sentences from the dialogue and reading."""
    out = []
    for s in L['sections']:
        if s['type'] in ('roleplayDialogue', 'dialogue'):
            for ln in s.get('lines', []):
                t, e = ln.get(TARGET, ''), ln.get('en', '')
                if t and e and ln.get('speaker') != 'pamuk' and 3 <= len(words(t)) <= 16:
                    out.append((t, e, ln.get('speaker', '')))
        if s['type'] == 'reading':
            ts, es = sentences(s.get('text', '')), sentences(tx(s.get('translation'), 'en'))
            if len(ts) == len(es):
                out += [(a, b, '') for a, b in zip(ts, es) if len(words(a)) <= 18]
    return out


def grammar_points(L):
    return [p for s in L['sections'] if s['type'] == 'grammar' for p in s.get('points', [])]


def grammar_tokens(points):
    toks = set()
    for p in points:
        for ex in p.get('examples', []):
            toks |= {fold(w) for w in words(ex.get(TARGET, ''))}
        for row in p.get('table', [])[1:]:
            for cell in row:
                toks |= {fold(w) for w in words(str(cell))}
    return {t for t in toks if len(t) >= 5}


def target_token(sentence, gtoks):
    """The word in [sentence] most likely to show the lesson's grammar: one
    sharing its ending (last 4 letters) with a word in the grammar examples."""
    ends = {t[-4:] for t in gtoks}
    best = None
    for w in words(sentence):
        f = fold(w)
        if len(f) >= 5 and f[-4:] in ends and not w[0].isupper():
            if best is None or len(w) > len(best):
                best = w
    return best


def blank_out(sentence, word):
    return re.sub(r'(?<![\wçğıöşü])' + re.escape(word) + r'(?![\wçğıöşü])', BLANK, sentence, count=1)


# ---------------------------------------------------------------- grammar PDF

def grammar_pdf(L, level_name, path, rnd):
    story = []
    header(story, 'Grammar practice', L, level_name)
    points = grammar_points(L)
    focus = L.get('grammarFocus', [])
    if focus:
        story.append(box([Paragraph('<b>Focus:</b> ' + esc(' · '.join(focus)), S['body'])]))

    # Rule summary
    story.append(Paragraph('Rule summary', S['h2']))
    for p in points:
        part = [Paragraph(esc(tx(p.get('heading'))), S['h3']), Paragraph(esc(tx(p.get('explanation'))), S['body'])]
        if p.get('table'):
            part += [Spacer(1, 4), grid(p['table'])]
        for ex in p.get('examples', [])[:3]:
            part.append(Paragraph(f"<font name='BodyBold'>{esc(ex.get(TARGET, ''))}</font> <font color='#6B6360'>– {esc(ex.get('en', ''))}</font>", S['item']))
        story.append(KeepTogether(part))

    gtoks = grammar_tokens(points)
    sents = lesson_sentences(L)
    scored = [(s, target_token(s[0], gtoks)) for s in sents]
    with_target = [(s, w) for s, w in scored if w]
    rnd.shuffle(with_target)
    key = []

    # A. Gap fill with a word bank
    gap = with_target[:6]
    if len(gap) >= 3:
        story.append(Paragraph('A. Fill in the gaps', S['h2']))
        story.append(Paragraph('Use the words in the box. Each word is used once. / Kutudaki kelimeleri kullanın.', S['inst']))
        bank = [w for _, w in gap]
        rnd.shuffle(bank)
        story.append(word_bank(bank))
        story.append(Spacer(1, 6))
        for i, ((t, e, _), w) in enumerate(gap, 1):
            story.append(Paragraph(f'{i}. {esc(blank_out(t, w))}', S['item']))
        key.append(('A', [w for _, w in gap]))
    used = {s[0] for s, _ in gap}

    # B. Translate into the target language
    rest = [s for s, _ in with_target[6:]] + [s for s in sents if s[0] not in used and s not in [x for x, _ in with_target]]
    trans = [s for s in rest if s[0] not in used][:5]
    if len(trans) < 3:
        trans = [(ex.get(TARGET, ''), ex.get('en', ''), '') for p in points for ex in p.get('examples', [])][:5]
    if trans:
        story.append(Paragraph('B. Translate into Turkish', S['h2']))
        story.append(Paragraph('Use this lesson\'s grammar. / Bu dersin dil bilgisini kullanın.', S['inst']))
        for i, (t, e, _) in enumerate(trans, 1):
            story.append(Paragraph(f'{i}. {esc(e)}', S['item']))
            story.append(Paragraph('&nbsp;&nbsp;&nbsp;' + '_' * 70, S['item']))
        key.append(('B', [t for t, _, _ in trans]))
        used |= {t for t, _, _ in trans}

    # C. Word order: sentences from the dialogue / text not used above (the
    # grammar examples are printed in the rule summary, so they'd give the
    # answers away). Examples are only a fallback.
    shown_ex = {ex.get(TARGET, '') for p in points for ex in p.get('examples', [])[:3]}
    pool = [t for (t, _, _), _w in with_target[6:]] + [t for t, _, _ in sents]
    pool += [ex.get(TARGET, '') for p in points for ex in p.get('examples', []) if ex.get(TARGET, '') not in shown_ex]
    order = []
    for t in pool:
        if t and t not in used and t not in order and 3 <= len(words(t)) <= 9:
            order.append(t)
    order = order[:5]
    if order:
        story.append(Paragraph('C. Put the words in order', S['h2']))
        story.append(Paragraph('Write the sentence. / Cümleyi yazın.', S['inst']))
        for i, s in enumerate(order, 1):
            ws = s.rstrip('.!?…').split()
            shuffled = ws[:]
            for _ in range(5):
                rnd.shuffle(shuffled)
                if shuffled != ws:
                    break
            story.append(Paragraph(f'{i}. ' + ' / '.join(esc(w.strip(',')) for w in shuffled), S['item']))
            story.append(Paragraph('&nbsp;&nbsp;&nbsp;' + '_' * 70, S['item']))
        key.append(('C', order))

    # D. Your turn
    story.append(Paragraph('D. Your turn', S['h2']))
    topics = [tx(p.get('heading')) for p in points][:4]
    story.append(Paragraph('Write one sentence of your own for each point. Read them to your tutor. / Her konu için kendi cümlenizi yazın.', S['inst']))
    for i, t in enumerate(topics, 1):
        story.append(Paragraph(f'{i}. <b>{esc(t)}</b>', S['item']))
        story.append(Paragraph('&nbsp;&nbsp;&nbsp;' + '_' * 70, S['item']))

    answer_key(story, key, 'D: answers will vary. Your tutor checks them.')
    build(path, 'Grammar practice', L['id'], story)


# ---------------------------------------------------------------- reading PDF

def reading_pdf(L, level_name, path, rnd, cast):
    story = []
    header(story, 'Reading practice', L, level_name)
    reading = next((s for s in L['sections'] if s['type'] == 'reading'), None)
    dialogue = next((s for s in L['sections'] if s['type'] in ('roleplayDialogue', 'dialogue')), None)
    vocab = [w for s in L['sections'] if s['type'] == 'vocabulary' for w in s.get('items', [])]
    key = []

    if reading:
        title, text = tx(reading.get('title'), TARGET), reading.get('text', '')
        gloss = reading.get('glossary', []) + vocab
    else:
        title = tx(dialogue.get('title'), TARGET)
        lines = [ln for ln in dialogue.get('lines', []) if ln.get(TARGET)]
        text = '\n'.join(f"{cast.get(ln.get('speaker'), ln.get('speaker', ''))}: {ln[TARGET]}" for ln in lines)
        gloss = vocab

    story.append(Paragraph('Read the text', S['h2']))
    if title:
        story.append(Paragraph(f'<b>{esc(title)}</b>', S['h3']))
    paras = [p for p in text.split('\n') if p.strip()]
    story.append(box([Paragraph(esc(p), S['text']) for p in paras], bg=HexColor('#FFFFFF')))

    # A. Find the word
    toks = words(text)
    found = []
    seen = set()
    for g in gloss:
        w = g.get(TARGET, '')
        if not w or ' ' in w.strip() or len(w) < 3 or fold(w) in seen:
            continue
        stem = fold(w)[:max(3, len(w) - 2)] if len(w) > 4 else fold(w)
        hit = next((t for t in toks if fold(t).startswith(stem)), None)
        if hit:
            found.append((g.get('en', ''), hit))
            seen.add(fold(w))
    rnd.shuffle(found)
    found = found[:8]
    if len(found) >= 3:
        story.append(Paragraph('A. Find the word', S['h2']))
        story.append(Paragraph('Find a word in the text with this meaning. Write it as it is in the text. / Bu anlamdaki kelimeyi metinde bulun.', S['inst']))
        for i, (en, _) in enumerate(found, 1):
            story.append(Paragraph(f'{i}. {esc(en)}  →  ' + '_' * 22, S['item']))
        key.append(('A', [w for _, w in found]))

    # B. Who says it? (dialogue) / Which sentence? (reading)
    if not reading:
        lines = [ln for ln in dialogue.get('lines', []) if ln.get('en') and ln.get('speaker') not in (None, '', 'pamuk')]
        rnd.shuffle(lines)
        lines = lines[:6]
        speakers = sorted({cast.get(ln['speaker'], ln['speaker']) for ln in dialogue.get('lines', []) if ln.get('speaker') not in (None, '', 'pamuk')})
        if lines:
            story.append(Paragraph('B. Who says it?', S['h2']))
            story.append(Paragraph('Read the English and write who says it in the text. / Bunu kim söylüyor?', S['inst']))
            story.append(word_bank(speakers))
            story.append(Spacer(1, 6))
            for i, ln in enumerate(lines, 1):
                story.append(Paragraph(f'{i}. "{esc(ln["en"])}"  →  ' + '_' * 16, S['item']))
            key.append(('B', [cast.get(ln['speaker'], ln['speaker']) for ln in lines]))
    else:
        ts, es = sentences(text), sentences(tx(reading.get('translation'), 'en'))
        if len(ts) == len(es) and len(ts) >= 3:
            idx = list(range(len(ts)))
            rnd.shuffle(idx)
            idx = idx[:5]
            story.append(Paragraph('B. Which sentence?', S['h2']))
            story.append(Paragraph('Copy the sentence from the text that means this. / Bu anlama gelen cümleyi metinden yazın.', S['inst']))
            for i, k in enumerate(idx, 1):
                story.append(Paragraph(f'{i}. {esc(es[k])}', S['item']))
                story.append(Paragraph('&nbsp;&nbsp;&nbsp;' + '_' * 70, S['item']))
            key.append(('B', [ts[k] for k in idx]))
        elif reading.get('questions'):
            qs = reading['questions'][:5]
            story.append(Paragraph('B. Answer in full sentences', S['h2']))
            story.append(Paragraph('Answer without looking at the options. / Tam cümleyle cevaplayın.', S['inst']))
            ans = []
            for i, q in enumerate(qs, 1):
                qt = tx(q.get('question') or q.get('statement'), TARGET)
                if q.get('kind') == 'trueFalse':
                    qt += '  (Doğru mu, yanlış mı? Neden?)'
                    ans.append('Doğru' if q.get('answer') else 'Yanlış')
                else:
                    opts = q.get('options', [])
                    a = q.get('answer', 0)
                    ans.append(opts[a] if isinstance(a, int) and a < len(opts) else '')
                story.append(Paragraph(f'{i}. {esc(qt)}', S['item']))
                story.append(Paragraph('&nbsp;&nbsp;&nbsp;' + '_' * 70, S['item']))
            key.append(('B', ans))

    # C. Gap fill: one passage with words taken out
    sent_list = sentences(' '.join(p.split(': ', 1)[-1] for p in paras))
    passage = sent_list[:8]
    bank = []
    out_s = []
    targets = {fold(w) for _, w in found}
    for s in passage:
        cand = [w for w in words(s) if fold(w) in targets and w not in bank]
        if not cand:
            cand = [w for w in words(s) if len(w) >= 6 and not w[0].isupper() and w not in bank]
        if cand and len(bank) < 7:
            w = max(cand, key=len)
            bank.append(w)
            out_s.append(blank_out(s, w).replace(BLANK, f'({len(bank)}) {BLANK}', 1))
        else:
            out_s.append(s)
    if len(bank) >= 3:
        story.append(Paragraph('C. Complete the text from memory', S['h2']))
        story.append(Paragraph('Cover the text above. Fill in the gaps with the words in the box. / Yukarıdaki metni kapatın ve boşlukları doldurun.', S['inst']))
        shown = bank[:]
        rnd.shuffle(shown)
        story.append(word_bank(shown))
        story.append(Spacer(1, 6))
        story.append(Paragraph(esc(' '.join(out_s)), S['text']))
        key.append(('C', bank))

    # D. Talk or write
    warm = next((s for s in L['sections'] if s['type'] == 'warmup'), None)
    prompts = [tx(p) for p in (warm or {}).get('prompts', [])][:2]
    story.append(Paragraph('D. Talk or write', S['h2']))
    story.append(Paragraph('Answer in Turkish, in 3–5 sentences. / Türkçe, 3–5 cümleyle cevaplayın.', S['inst']))
    items = ['Retell the text in your own words.'] + prompts
    for i, p in enumerate(items, 1):
        story.append(Paragraph(f'{i}. {esc(p)}', S['item']))
    for _ in range(4):
        story.append(Paragraph('&nbsp;&nbsp;&nbsp;' + '_' * 70, S['item']))

    answer_key(story, key, 'D: answers will vary.')
    build(path, 'Reading practice', L['id'], story)


def answer_key(story, key, note):
    story.append(PageBreak())
    story.append(Paragraph('Answer key', S['h2']))
    for part, answers in key:
        story.append(Paragraph(f'<b>{part}.</b> ' + '  '.join(f'{i}. {esc(a)}' for i, a in enumerate(answers, 1)), S['key']))
        story.append(Spacer(1, 4))
    story.append(Paragraph(note, S['small']))


# ------------------------------------------------- alphabet lesson PDF
# The alphabet lesson has no sentences to build the usual grammar sheet
# from, so it gets its own: letters, missing letters, capitals, vowels.

def alphabet_pdf(L, level_name, path, rnd):
    story = []
    header(story, 'Grammar practice', L, level_name)
    points = grammar_points(L)
    story.append(Paragraph('The Turkish alphabet', S['h2']))
    if points and points[0].get('table'):
        story.append(grid([[r[0], r[1], r[3]] for r in points[0]['table']]))
    for p in points[1:]:
        part = [Paragraph(esc(tx(p.get('heading'))), S['h3']), Paragraph(esc(tx(p.get('explanation'))), S['body'])]
        story.append(KeepTogether(part))
    key = []

    words_ = [('ç', '_ay', 'tea'), ('ı', 'k_z', 'girl'), ('ö', 'g_z', 'eye'), ('ş', '_eker', 'sugar'),
              ('ğ', 'da_', 'mountain'), ('c', '_ami', 'mosque'), ('ü', '_züm', 'grapes'), ('i', '_ki', 'two'),
              ('ş', 'te_ekkürler', 'thanks'), ('ı', 'hay_r', 'no')]
    story.append(Paragraph('A. Write the missing letter', S['h2']))
    story.append(Paragraph('Use the letters in the box. / Eksik harfi yazın.', S['inst']))
    story.append(word_bank(['c', 'ç', 'ğ', 'ı', 'i', 'ö', 'ş', 'ü']))
    for i, (_, w, en) in enumerate(words_, 1):
        story.append(Paragraph(f'{i}. {esc(w.replace("_", " ___ "))}   <font color="#6B6360">({esc(en)})</font>', S['item']))
    key.append(('A', [a for a, _, _ in words_]))

    pairs = ['İ', 'ı', 'Ş', 'ç', 'Ğ', 'ö', 'Ü', 'I']
    other = {'İ': 'i', 'ı': 'I', 'Ş': 'ş', 'ç': 'Ç', 'Ğ': 'ğ', 'ö': 'Ö', 'Ü': 'ü', 'I': 'ı'}
    story.append(Paragraph('B. Capital or small?', S['h2']))
    story.append(Paragraph('Write the other form of each letter. Careful with the dots! / Büyük ya da küçük harfini yazın.', S['inst']))
    story.append(Paragraph('   '.join(f'{i}. {esc(x)} → ____' for i, x in enumerate(pairs, 1)), S['item']))
    key.append(('B', [other[x] for x in pairs]))

    vow = [('çay', 'back'), ('kedi', 'front'), ('okul', 'back'), ('göz', 'front'), ('kız', 'back'),
           ('üzüm', 'front'), ('su', 'back'), ('şeker', 'front')]
    story.append(Paragraph('C. Back or front vowel?', S['h2']))
    story.append(Paragraph('Look at the last vowel of each word. Back: a ı o u. Front: e i ö ü. / Son ünlü kalın mı, ince mi?', S['inst']))
    for i, (w, _) in enumerate(vow, 1):
        story.append(Paragraph(f'{i}. {esc(w)}  →  back / front', S['item']))
    key.append(('C', [v for _, v in vow]))

    spell = ['çay', 'şeker', 'dağ', 'İstanbul']
    names = {'çay': 'çe, a, ye', 'şeker': 'şe, e, ke, e, re', 'dağ': 'de, a, yumuşak ge',
             'İstanbul': 'i, se, te, a, ne, be, u, le'}
    part = [Paragraph('D. Spell it', S['h2']),
            Paragraph('Write the letter names, then say them aloud. Last: spell your own name. / Harf harf yazın.', S['inst'])]
    for i, w in enumerate(spell + ['your name'], 1):
        part.append(Paragraph(f'{i}. {esc(w)}:  ' + '_' * 50, S['item']))
    story.append(KeepTogether(part))
    key.append(('D', [names[w] for w in spell] + ['answers will vary']))

    answer_key(story, key, 'Letter names: a, be, ce, çe, de, e, fe, ge, yumuşak ge, he, ı, i, je, ke, le, me, ne, o, ö, pe, re, se, şe, te, u, ü, ve, ye, ze.')
    build(path, 'Grammar practice', L['id'], story)


# ---------------------------------------------------------------- main

def main():
    os.makedirs(OUT, exist_ok=True)
    index = json.load(open(os.path.join(CONTENT, 'index.json'), encoding='utf-8'))
    cast_raw = json.load(open(os.path.join(CONTENT, index.get('cast', 'cast.json')), encoding='utf-8'))
    cast = {k: v.get('name', k) for k, v in cast_raw.items()}
    level_names = {lv['id']: tx(lv['name']) for lv in CFG['levelSystem']['levels']}
    n = 0
    for rel in index['lessons']:
        p = os.path.join(CONTENT, rel)
        L = json.load(open(p, encoding='utf-8'))
        rnd = random.Random(L['id'])  # same lesson → same exercises every run
        lid = L['id']
        g, r = f'{lid}-grammar.pdf', f'{lid}-reading.pdf'
        make = alphabet_pdf if L.get('worksheet') == 'alphabet' else grammar_pdf
        make(L, level_names.get(L['level'], ''), os.path.join(OUT, g), rnd)
        reading_pdf(L, level_names.get(L['level'], ''), os.path.join(OUT, r), rnd, cast)
        starter = [
            {'title': 'Grammar practice', 'url': f'/materials/{g}', 'fileName': g, 'starter': True},
            {'title': 'Reading practice', 'url': f'/materials/{r}', 'fileName': r, 'starter': True},
        ]
        own = [h for h in L.get('handouts', []) if not h.get('starter')]
        L['handouts'] = starter + own
        json.dump(L, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        open(p, 'a', encoding='utf-8').write('\n')
        n += 1
    print(f'{n} lessons, {2 * n} PDFs in web/materials')


if __name__ == '__main__':
    main()
