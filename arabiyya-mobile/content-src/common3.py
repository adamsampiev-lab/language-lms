"""Shared helpers for Levels 3 and 4 (7 lessons in a unit: reading, words, grammar, listening, speaking + essay,
spelling, grammar). A grammar lesson carries its own rule: lesson["rules"] = [R(...), ...] (see rules.py)."""
from common2 import *  # noqa: F401,F403
from common2 import SEC, T, tr, step, x, tf, qa, q3, pairs, cues, ex, text, TF, FIX, SHORT, WARM, SUMMARY, LISTEN_NOTE
from common import SELF
from rules import L, LAB, R

SEC["d"] = ("الإِمْلاءُ", "Правописание", "Spelling")
SEC["r"] = ("القِراءَةُ", "Чтение", "Reading")
LAB.update({
    "kana": L("было, стало", "was, became", "الفِعْلُ النّاسِخُ"), "inna": L("частица", "particle", "الحَرْفُ النّاسِخُ"),
    "ism": L("о ком", "who", "الاِسْمُ"), "khabar": L("что о нём", "what about them", "الخَبَرُ"), "jumla": L("целое предложение", "a whole sentence", "جُمْلَةٌ"),
    "shibh": L("где, когда", "where, when", "شِبْهُ جُمْلَةٍ"), "cond": L("слово условия", "condition word", "أَداةُ الشَّرْطِ"), "if": L("условие", "condition", "فِعْلُ الشَّرْطِ"),
    "then": L("результат", "result", "جَوابُ الشَّرْطِ"), "fa": L("связка فَـ", "the link فَـ", "الفاءُ"), "passive": L("сделано", "was done", "فِعْلٌ مَبْنِيٌّ لِلْمَجْهولِ"),
    "naib": L("с кем, с чем", "to whom, to what", "نائِبُ الفاعِلِ"), "obj1": L("кому, кого", "first object", "المَفْعولُ الأَوَّلُ"), "obj2": L("что, каким", "second object", "المَفْعولُ الثّاني"),
    "obj3": L("третье", "third object", "المَفْعولُ الثّالِثُ"), "same": L("то же слово иначе", "the same, named again", "البَدَلُ"), "base": L("о ком речь", "the one meant", "المُبْدَلُ مِنْهُ"),
    "mutlaq": L("то же действие", "the same action", "المَفْعولُ المُطْلَقُ"), "why": L("зачем, почему", "why", "المَفْعولُ لِأَجْلِهِ"),
    "tamyiz": L("чего, в чём", "of what, in what", "التَّمْييزُ"), "neg": L("нет", "no", "النَّفْيُ"),
    "illa": L("кроме", "except", "أَداةُ الاِسْتِثْناءِ"), "from": L("из кого", "out of whom", "المُسْتَثْنى مِنْهُ"), "but": L("кого исключили", "the one left out", "المُسْتَثْنى"),
    "emph": L("усиление", "emphasis", "التَّوْكيدُ"), "emphd": L("что усиливаем", "what is stressed", "المُؤَكَّدُ"),
})
PAR = ["الأولى", "الثّانِيَةُ", "الثّالِثَةُ", "الرّابِعَةُ", "الخامِسَةُ", "السّادِسَةُ", "السّابِعَةُ", "الثّامِنَةُ", "التّاسِعَةُ", "العاشِرَةُ", "الحادِيَةَ عَشْرَةَ", "الثّانِيَةَ عَشْرَةَ"]
ONE = (T("القِسْمُ الأَوَّلُ: اِسْتَمِعْ.", "Часть 1: послушайте.", "Part 1: listen."), T("القِسْمُ الثّاني: اِسْتَمِعْ.", "Часть 2: послушайте.", "Part 2: listen."))


def pre(page, img, *items):
    return step("answer", WARM, page, alone=True, img=img, items=[qa(*i) for i in items])


def true(sec, n, page, *items):
    """(sentence, True) or (sentence, False, the corrected sentence): the choice, then the corrections."""
    out = [step("choice", x(sec, n, *TF), page, items=[tf(i[0], i[1]) for i in items])]
    fix = [qa(i[0], i[2]) for i in items if not i[1] and len(i) > 2]
    if fix:
        out.append(step("answer", x(sec, n, *FIX), page, items=fix))
    return out


def short(sec, n, page, *items, img=None):
    note = {"note": LISTEN_NOTE} if sec == "l" else {}
    if img:
        note["img"] = img
    return step("answer", x(sec, n, *SHORT), page, items=[qa(*i) for i in items], **note)


def cause(n, page, *ps):
    return step("match", x("c", n, "صِلِ السَّبَبَ بِالنَّتيجَةِ.", "соедините причину и результат.", "match the cause and the result."), page, pairs=pairs(*ps))


def ideas(n, page, *ps, ar="صِلِ الفِقْرَةَ بِفِكْرَتِها الرَّئيسَةِ."):
    """(number of the paragraph, main idea)"""
    return step("match", x("c", n, ar, "соедините абзац и его главную мысль.", "match the paragraph with its main idea."), page,
                pairs=pairs(*[("الفِقْرَةُ " + PAR[k - 1], i) for k, i in ps]))


def syn(n, page, *ps, more=False, title=None):
    t = title or ("هاتِ مُرادِفَ الكَلِمَةِ مِنَ النَّصِّ.", "соедините слово с его синонимом из текста.", "match the word with its synonym from the text.")
    return step("match", x("v", n, *t), page, pairs=pairs(*ps))


def anti(n, page, *ps):
    return syn(n, page, *ps, title=("هاتِ مُضادَّ الكَلِمَةِ مِنَ النَّصِّ.", "соедините слово с противоположным по смыслу.", "match the word with its opposite."))


def defs(n, page, *ps):
    return step("match", x("v", n, "صِلِ الكَلِمَةَ بِتَعْريفِها.", "соедините слово и его объяснение.", "match the word with its definition."), page, pairs=pairs(*ps))


def gap(sec, n, page, *items, ar="اِخْتَرِ الكَلِمَةَ المُناسِبَةَ.", ru="выберите подходящее слово.", en="choose the right word.", **kw):
    """(sentence with …, [right, wrong, wrong])"""
    return step("choice", x(sec, n, ar, ru, en), page, items=[q3(q, o) for q, o in items], **kw)


def like(n, page, example, *ps, sec="v"):
    """New sentences on the pattern of the example; the answers are samples."""
    return step("drill", x(sec, n, "اِقْرَأِ العِبارَةَ، ثُمَّ انْسُجْ عَلى مِنْوالِها.", "составьте предложение по образцу.", "make a sentence on the pattern."), page, note=SELF, example=example, items=cues(*ps))


def drill(sec, n, page, ar, ru, en, example, *ps, **kw):
    return step("drill", x(sec, n, ar, ru, en), page, example=example, items=cues(*ps), **kw)


def listen(k, page, img, ar, ru, en):
    return {**text(ONE[k - 1], page, img, ar, ru, en), "listen": True}


def pick(n, page, *items, sec="l"):
    return step("choice", x(sec, n, "اِخْتَرِ الجَوابَ الصَّحيحَ.", "выберите правильный ответ.", "choose the right answer."), page, items=[q3(q, o) for q, o in items])


def talk(n, page, *items, ar="تَبادَلِ الأَسْئِلَةَ وَالأَجْوِبَةَ مَعَ زَميلِكَ.", ru="спросите друг друга.", en="ask each other.", img=None, sec="k"):
    return step("answer", x(sec, n, ar, ru, en), page, note=SELF, items=[qa(*i) for i in items], **({"img": img} if img else {}))


def better(n, page, *items, img=None):
    return talk(n, page, *items, ar="أَيُّهُما أَفْضَلُ؟ وَلِماذا؟", ru="что лучше и почему?", en="which is better, and why?", img=img)


def compare(n, page, *items, img=None):
    return talk(n, page, *items, ar="قارِنْ بَيْنَ الاِثْنَيْنِ.", ru="сравните.", en="compare.", img=img)


def essay(n, page, ar, ru, en, *items, img=None):
    return talk(n, page, *items, ar=ar, ru=ru, en=en, img=img, sec="w")


def table(page, *rows, title=SUMMARY):
    return step("table", title, page, rows=[[[c] if isinstance(c, str) else c for c in r] for r in rows])


def note(title, page, ar, ru, en):
    return text(T(*title), page, None, ar, ru, en)


def flat(*steps):
    """Helpers that give two steps come as lists."""
    out = []
    for s in steps:
        out += s if isinstance(s, list) else [s]
    return out


def task(ru, en):
    return [(ru, en, "write")]


def hear(n, page, *items):
    """Dictation: the word is heard, the right spelling is picked. (word or sentence, [right, wrong, ...])"""
    return step("choice", x("d", n, "اِسْتَمِعْ، ثُمَّ اخْتَرِ الكِتابَةَ الصَّحيحَةَ.", "диктант: послушайте и выберите правильное написание.", "dictation: listen and choose the right spelling."), page,
                items=[{**q3(q, o), "hideText": True} for q, o in items])


def spell(n, page, *items, ar="اِخْتَرِ الكِتابَةَ الصَّحيحَةَ.", ru="выберите правильное написание.", en="choose the right spelling."):
    return gap("d", n, page, *items, ar=ar, ru=ru, en=en)


def order(sec, n, page, *sents, ar="رَتِّبِ الأَحْداثَ كَما جاءَتْ في القِصَّةِ.", ru="расставьте события по порядку.", en="put the events in the right order."):
    """The sentences are given in the right order; the page shows them mixed."""
    k = len(sents)
    mix = [sents[i] for i in ([4, 1, 5, 2, 0, 3][:6] if k == 6 else [3, 0, 4, 1, 2] if k == 5 else [(i * 3 + 2) % k for i in range(k)] if k % 3 else [(i * 2 + 1) % k if k % 2 else (i + k // 2) % k for i in range(k)])]
    assert sorted(mix) == sorted(sents), "order(): the mixed list lost a sentence"
    return step("order", x(sec, n, ar, ru, en), page, items=list(sents), start=mix)
