"""Word forms ("Формы слова"): pre-generated conjugation / declension tables with every form split into
coloured parts: r = root letter, p = pattern letter, x = prefix, s = suffix/ending, q = separate particle.
Run by build.py -> public/content/forms.json. Only regular (sound) verbs and nouns for now; weak verbs later.
"""
import json, os, re, unicodedata

HARAKAT = "\u064b\u064c\u064d\u064e\u064f\u0650\u0651\u0652\u0670"
SUN = set("تثدذرزسشصضطظلن")
HAMZA = {"أ": "ء", "إ": "ء", "ؤ": "ء", "ئ": "ء", "آ": "ء", "ء": "ء"}


def clusters(s):
    out = []
    for ch in s:
        if ch in HARAKAT and out:
            out[-1] += ch
        else:
            out.append(ch)
    return out


def strip(s):
    return "".join(c for c in s if c not in HARAKAT)


def stem(text, root):
    """Split a stem into root / pattern pieces by matching the root letters in order.
    A hollow root's و/ي may show up as ا; an assimilated first و/ي may be missing (يَضَعُ)."""
    rl = [HAMZA.get(c, c) for c in root]
    i, segs = 0, []
    for cl in clusters(text):
        base = HAMZA.get(cl[0], cl[0])
        hit = i < len(rl) and (base == rl[i] or (cl[0] == "ا" and rl[i] in "وي" and 0 < i < len(rl) - 1))
        if not hit and i == 0 and len(rl) > 1 and rl[0] in "وي" and base == rl[1]:
            i, hit = 1, True
        if hit:
            i += 1
        segs.append(["r" if hit else "p", cl])
    return merge(segs)


def merge(segs):
    out = []
    for t, s in segs:
        if not s:
            continue
        if out and out[-1][0] == t:
            out[-1][1] += s
        else:
            out.append([t, s])
    return out


def X(s):
    return ["x", s]


def S(s):
    return ["s", s]


def Q(s):
    return ["q", s + " "]


def join(base_segs, suf):
    """Append an ending, fixing the hamza seat of a final أ (قَرَأ + وا -> قَرَؤوا)."""
    segs = [list(x) for x in base_segs]
    last = segs[-1]
    core = suf.lstrip(HARAKAT)
    if last[1].endswith("أ") and suf:
        if core.startswith("و"):
            last[1] = last[1][:-1] + "ؤ"
        elif core.startswith("ي"):
            last[1] = last[1][:-1] + "ئ"
        elif core.startswith("ا") and suf[0] not in "\u0652":
            last[1] = last[1][:-1]
            suf = "آ" + core[1:]
    return merge(segs + [S(suf)] if suf else segs)


# ---------------- persons ----------------
PERSONS = [
    ("أَنا", "я", "I"), ("نَحْنُ", "мы", "we"), ("أَنْتَ", "ты (м.)", "you (m.)"), ("أَنْتِ", "ты (ж.)", "you (f.)"),
    ("أَنْتُما", "вы двое", "you two"), ("أَنْتُمْ", "вы (м.)", "you (m. pl.)"), ("أَنْتُنَّ", "вы (ж.)", "you (f. pl.)"),
    ("هُوَ", "он", "he"), ("هِيَ", "она", "she"), ("هُما", "они двое (м.)", "they two (m.)"), ("هُما", "они двое (ж.)", "they two (f.)"),
    ("هُمْ", "они (м.)", "they (m.)"), ("هُنَّ", "они (ж.)", "they (f.)"),
]
PAST_SUF = ["ْتُ", "ْنا", "ْتَ", "ْتِ", "ْتُما", "ْتُمْ", "ْتُنَّ", "َ", "َتْ", "َا", "َتا", "وا", "ْنَ"]
PRES = [("أ", "ُ"), ("ن", "ُ"), ("ت", "ُ"), ("ت", "ينَ"), ("ت", "انِ"), ("ت", "ونَ"), ("ت", "ْنَ"),
        ("ي", "ُ"), ("ت", "ُ"), ("ي", "انِ"), ("ت", "انِ"), ("ي", "ونَ"), ("ي", "ْنَ")]
JUSS = {"ُ": "ْ", "ينَ": "ي", "انِ": "ا", "ونَ": "وا", "ْنَ": "ْنَ"}
SUBJ = {"ُ": "َ", "ينَ": "ي", "انِ": "ا", "ونَ": "وا", "ْنَ": "ْنَ"}
IMP = [(2, "ْ"), (3, "ي"), (4, "ا"), (5, "وا"), (6, "ْنَ")]
OBJ = [("ني", "меня", "me"), ("كَ", "тебя (м.)", "you (m.)"), ("كِ", "тебя (ж.)", "you (f.)"), ("هُ", "его", "him / it"),
       ("ها", "её", "her / it"), ("نا", "нас", "us"), ("كُمْ", "вас", "you (pl.)"), ("هُمْ", "их", "them")]

# id, root, past base, present base, present prefix vowel, imperative prefix, ru, en, transitive
VERBS = [
    ("katab", "كتب", "كَتَب", "كْتُب", "َ", "اُ", "писать", "to write", True),
    ("daras", "درس", "دَرَس", "دْرُس", "َ", "اُ", "учиться, изучать", "to study", True),
    ("dhahab", "ذهب", "ذَهَب", "ذْهَب", "َ", "اِ", "идти, уходить", "to go", False),
    ("sharib", "شرب", "شَرِب", "شْرَب", "َ", "اِ", "пить", "to drink", True),
    ("qara", "قرء", "قَرَأ", "قْرَأ", "َ", "اِ", "читать", "to read", True),
    ("sami", "سمع", "سَمِع", "سْمَع", "َ", "اِ", "слышать", "to hear", True),
    ("ghasal", "غسل", "غَسَل", "غْسِل", "َ", "اِ", "мыть, стирать", "to wash", True),
    ("kanas", "كنس", "كَنَس", "كْنُس", "َ", "اُ", "подметать", "to sweep", True),
    ("amil", "عمل", "عَمِل", "عْمَل", "َ", "اِ", "работать, делать", "to work", False),
    ("sakan", "سكن", "سَكَن", "سْكُن", "َ", "اُ", "жить (проживать)", "to live (reside)", False),
    ("dakhal", "دخل", "دَخَل", "دْخُل", "َ", "اُ", "входить", "to enter", True),
    ("talab", "طلب", "طَلَب", "طْلُب", "َ", "اُ", "просить, заказывать", "to ask for, order", True),
    ("jalas", "جلس", "جَلَس", "جْلِس", "َ", "اِ", "садиться, сидеть", "to sit", False),
    ("rakib", "ركب", "رَكِب", "رْكَب", "َ", "اِ", "ехать, садиться (в транспорт)", "to ride", True),
    ("nazar", "نظر", "نَظَر", "نْظُر", "َ", "اُ", "смотреть", "to look", False),
    ("bada", "بدء", "بَدَأ", "بْدَأ", "َ", "اِ", "начинать", "to start", True),
    ("akal", "ءكل", "أَكَل", "أْكُل", "َ", "", "есть (кушать)", "to eat", True),
    ("wada", "وضع", "وَضَع", "ضَع", "َ", "", "класть, ставить", "to put", True),
    ("shahad", "شهد", "شاهَد", "شاهِد", "ُ", "", "смотреть (ТВ, матч)", "to watch", True),
    ("intazar", "نظر", "اِنْتَظَر", "نْتَظِر", "َ", "اِ", "ждать", "to wait", True),
    ("istayqaz", "يقظ", "اِسْتَيْقَظ", "سْتَيْقِظ", "َ", "اِ", "просыпаться", "to wake up", False),
    ("tawadda", "وضء", "تَوَضَّأ", "تَوَضَّأ", "َ", "", "совершать омовение", "to do wudu", False),
]
IMP_OVERRIDE = {"akal": "كُل"}


def T(ru, en, ar=""):
    return {"ru": ru, "en": en, "ar": ar}


def plabel(i):
    a, r, e = PERSONS[i]
    return {"ar": a, "ru": r, "en": e}


def pres_form(root, base, pv, i, sufmap=None):
    pre, suf = PRES[i]
    if sufmap:
        suf = sufmap[suf]
    st = stem(base, root)
    if pre == "أ" and base.startswith("أْ"):   # أَ + أْكُلُ -> آكُلُ
        st = stem(base[2:], root[1:] if root.startswith("ء") else root)
        return join([X("آ")] + st, suf)
    return join([X(pre + pv)] + st, suf)


def verb(v):
    vid, root, past, pres, pv, imp_pre, ru, en, trans = v
    tables = []
    tables.append({"id": "past", "title": T("Прошедшее время", "Past tense", "الماضي"),
                   "rows": [{"label": plabel(i), "cells": [join(stem(past, root), PAST_SUF[i])]} for i in range(13)]})
    tables.append({"id": "pres", "title": T("Настоящее время", "Present tense", "المُضارِع"),
                   "rows": [{"label": plabel(i), "cells": [pres_form(root, pres, pv, i)]} for i in range(13)]})
    tables.append({"id": "fut", "title": T("Будущее время (سَـ)", "Future (سَـ)", "المُسْتَقْبَل"),
                   "rows": [{"label": plabel(i), "cells": [merge([X("سَ")] + pres_form(root, pres, pv, i))]} for i in range(13)]})
    if vid in IMP_OVERRIDE:
        ib = stem(IMP_OVERRIDE[vid], root)
    else:
        ib = ([X(imp_pre)] if imp_pre else []) + stem(pres, root)
    tables.append({"id": "imp", "title": T("Повелительное наклонение", "Imperative", "الأَمْر"),
                   "rows": [{"label": plabel(i), "cells": [join(ib, suf)]} for i, suf in IMP]})
    tables.append({"id": "neg", "title": T("Отрицание", "Negation", "النَّفْي"),
                   "cols": [T("не делает (لا)", "doesn't (لا)"), T("не сделал (لَمْ)", "didn't (لَمْ)"), T("не сделает (لَنْ)", "won't (لَنْ)")],
                   "rows": [{"label": plabel(i), "cells": [[Q("لا")] + pres_form(root, pres, pv, i), [Q("لَمْ")] + pres_form(root, pres, pv, i, JUSS),
                                                           [Q("لَنْ")] + pres_form(root, pres, pv, i, SUBJ)]} for i in range(13)]})
    if trans:
        base3 = pres_form(root, pres, pv, 7)   # يَكْتُبُ
        rows = []
        for suf, r, e in OBJ:
            segs = [list(x) for x in base3]
            if segs[-1][0] == "s":           # the ending ُ stays, the pronoun follows
                if segs[-2][1].endswith("أ"):
                    segs[-2][1] = segs[-2][1][:-1] + "ؤ"
            rows.append({"label": {"ar": "", "ru": r, "en": e}, "cells": [merge(segs + [S(suf)])]})
        tables.append({"id": "obj", "title": T("С местоимением-дополнением (он … )", "With an object pronoun (he …s)", "مَعَ الضَّمير"),
                       "rows": rows})
    lemma = "".join(t for _, t in pres_form(root, pres, pv, 7))
    return {"id": "v_" + vid, "pos": "verb", "ar": lemma, "past": "".join(t for _, t in join(stem(past, root), "َ")),
            "ru": ru, "en": en, "root": " ".join(root.replace("ء", "ء")), "tables": tables}


# ---------------- nouns ----------------
# id, singular (no case ending), root, gender, plural, plural type (sm sound masc / sf sound fem / br broken / dp broken diptote), ru, en
NOUNS = [
    ("kitab", "كِتاب", "كتب", "m", "كُتُب", "br", "книга", "book"),
    ("bayt", "بَيْت", "بيت", "m", "بُيوت", "br", "дом", "house"),
    ("masjid", "مَسْجِد", "سجد", "m", "مَساجِد", "dp", "мечеть", "mosque"),
    ("talib", "طالِب", "طلب", "m", "طُلّاب", "br", "студент", "student"),
    ("taliba", "طالِبَة", "طلب", "f", "", "sf", "студентка", "student (f.)"),
    ("mudarris", "مُدَرِّس", "درس", "m", "", "sm", "учитель", "teacher"),
    ("mudarrisa", "مُدَرِّسَة", "درس", "f", "", "sf", "учительница", "teacher (f.)"),
    ("muallim", "مُعَلِّم", "علم", "m", "", "sm", "учитель, преподаватель", "teacher"),
    ("muhandis", "مُهَنْدِس", "هندس", "m", "", "sm", "инженер", "engineer"),
    ("tabib", "طَبيب", "طبب", "m", "أَطِبّاء", "dp", "врач", "doctor"),
    ("sadiq", "صَديق", "صدق", "m", "أَصْدِقاء", "dp", "друг", "friend"),
    ("ghurfa", "غُرْفَة", "غرف", "f", "غُرَف", "br", "комната", "room"),
    ("shaqqa", "شَقَّة", "شقق", "f", "شُقَق", "br", "квартира", "flat"),
    ("madrasa", "مَدْرَسَة", "درس", "f", "مَدارِس", "dp", "школа", "school"),
    ("sayyara", "سَيّارَة", "سير", "f", "", "sf", "машина", "car"),
    ("hissa", "حِصَّة", "حصص", "f", "حِصَص", "br", "урок (в расписании)", "lesson, period"),
    ("yawm", "يَوْم", "يوم", "m", "أَيّام", "br", "день", "day"),
    ("shahr", "شَهْر", "شهر", "m", "أَشْهُر", "br", "месяц", "month"),
    ("jamia", "جامِعَة", "جمع", "f", "", "sf", "университет", "university"),
    ("maktaba", "مَكْتَبَة", "كتب", "f", "", "sf", "библиотека", "library"),
    ("mukhtabar", "مُخْتَبَر", "خبر", "m", "", "sf", "лаборатория", "laboratory"),
    ("bab", "باب", "بوب", "m", "أَبْواب", "br", "дверь", "door"),
    ("qalam", "قَلَم", "قلم", "m", "أَقْلام", "br", "ручка, карандаш", "pen"),
    ("mitaf", "مِعْطَف", "عطف", "m", "مَعاطِف", "dp", "пальто", "coat"),
    ("matam", "مَطْعَم", "طعم", "m", "مَطاعِم", "dp", "ресторан", "restaurant"),
    ("matbakh", "مَطْبَخ", "طبخ", "m", "مَطابِخ", "dp", "кухня", "kitchen"),
    ("hafila", "حافِلَة", "حفل", "f", "", "sf", "автобус", "bus"),
]
CASES = [T("Именительный", "Nominative", "الرَّفْع"), T("Винительный", "Accusative", "النَّصْب"), T("Родительный", "Genitive", "الجَرّ")]
POSS = [("ي", "мой", "my"), ("كَ", "твой (м.)", "your (m.)"), ("كِ", "твой (ж.)", "your (f.)"), ("هُ", "его", "his"), ("ها", "её", "her"),
        ("نا", "наш", "our"), ("كُمْ", "ваш (м.)", "your (pl. m.)"), ("كُنَّ", "ваш (ж.)", "your (pl. f.)"), ("هُمْ", "их (м.)", "their (m.)"), ("هُنَّ", "их (ж.)", "their (f.)")]
NUM_M = ["ثَلاثَةُ", "أَرْبَعَةُ", "خَمْسَةُ", "سِتَّةُ", "سَبْعَةُ", "ثَمانِيَةُ", "تِسْعَةُ", "عَشَرَةُ"]   # with masculine nouns
NUM_F = ["ثَلاثُ", "أَرْبَعُ", "خَمْسُ", "سِتُّ", "سَبْعُ", "ثَماني", "تِسْعُ", "عَشْرُ"]               # with feminine nouns


def body(sg, root):
    """Stem pieces; a final ة becomes a suffix piece."""
    if sg.endswith("ة"):
        return stem(sg[:-2] if sg[-2] in HARAKAT else sg[:-1], root), sg[-2:] if sg[-2] in HARAKAT else "ة"
    return stem(sg, root), ""


def definite(segs):
    segs = [list(x) for x in segs]
    first = segs[0]
    if first[1][0] in SUN:
        first[1] = first[1][0] + "\u0651" + first[1][1:]
    return [X("ال")] + segs


def noun(n):
    nid, sg, root, g, pl, pt, ru, en = n
    st, fem = body(sg, root)
    sg_full = merge(st + ([S(fem)] if fem else []))
    alif = "" if fem else "ا"
    ends_indef = ["ٌ", "ً" + alif, "ٍ"]
    ends_def = ["ُ", "َ", "ِ"]
    t1 = {"id": "case", "title": T("Падеж и определённость", "Case and definiteness", "الإِعْراب"),
          "cols": [T("неопределённое", "indefinite"), T("с ال", "with ال")],
          "rows": [{"label": CASES[i], "cells": [join(sg_full, ends_indef[i]), join(definite(sg_full), ends_def[i])]} for i in range(3)]}
    # dual
    dual_base = merge(st + ([S("َت")] if fem else []))
    if pt == "sm":
        pl_nom, pl_obl = join(st, "ونَ"), join(st, "ينَ")
    elif pt == "sf":
        pl_nom, pl_obl = join(st, "اتٌ"), join(st, "اتٍ")
    else:
        ps = stem(pl, root)
        if pt == "dp":
            pl_nom, pl_obl = join(ps, "ُ"), join(ps, "َ")
        else:
            pl_nom, pl_obl = join(ps, "ٌ"), join(ps, "ٍ")
    t2 = {"id": "num", "title": T("Число", "Number", "العَدَد"),
          "cols": [T("именительный", "nominative"), T("вин. / род.", "acc. / gen.")],
          "rows": [{"label": T("единственное", "singular", "المُفْرَد"), "cells": [join(sg_full, "ٌ"), join(sg_full, "ٍ")]},
                   {"label": T("двойственное", "dual", "المُثَنّى"), "cells": [join(dual_base, "انِ"), join(dual_base, "َيْنِ")]},
                   {"label": T("множественное", "plural", "الجَمْع"), "cells": [pl_nom, pl_obl]}]}
    poss_base = merge(st + ([S("َت")] if fem else []))
    t3 = {"id": "poss", "title": T("Мой, твой, его… (притяжательные окончания)", "My, your, his… (possessive endings)", "الضَّمائِرُ المُتَّصِلَة"),
          "rows": [{"label": {"ar": "", "ru": r, "en": e}, "cells": [join(poss_base, "ي" if s == "ي" else "ُ" + s)]} for s, r, e in POSS]}
    # numbers 1-10
    if pt == "sm":
        pl_gen = join(st, "ينَ")
    elif pt == "sf":
        pl_gen = join(st, "اتٍ")
    else:
        pl_gen = join(stem(pl, root), "َ" if pt == "dp" else "ٍ")
    nums = NUM_M if g == "m" else NUM_F
    rows = [{"label": T("1", "1"), "cells": [join(sg_full, "ٌ") + [Q("")] + [["q", "واحِدٌ" if g == "m" else "واحِدَةٌ"]]]},
            {"label": T("2", "2"), "cells": [join(dual_base, "انِ") + [Q("")] + [["q", "اِثْنانِ" if g == "m" else "اِثْنَتانِ"]]]}]
    rows += [{"label": T(str(k + 3), str(k + 3)), "cells": [[Q(nums[k])] + pl_gen]} for k in range(8)]
    t4 = {"id": "count", "title": T("Счёт 1–10", "Counting 1–10", "العَدَد ١–١٠"), "rows": rows,
          "note": T("С 3 до 10 число берёт «обратный» род: для слова мужского рода — с ة (ثَلاثَةُ), для женского — без ة (ثَلاثُ). Существительное — во множественном числе, в родительном падеже.",
                    "From 3 to 10 the number takes the opposite gender: with ة for masculine nouns (ثَلاثَةُ), without for feminine (ثَلاثُ). The noun is plural, genitive.")}
    return {"id": "n_" + nid, "pos": "noun", "ar": sg, "g": g, "ru": ru, "en": en, "root": " ".join(root), "tables": [t1, t2, t3, t4]}


FOLD = str.maketrans({"أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا", "ى": "ي", "ة": "ه"})


def key(s):
    k = strip(s).translate(FOLD).strip(" ؟.!")
    k = k[2:] if k.startswith("ال") else k
    return k


def first_unit(words, *cands):
    keys = {strip(c).replace("ال", "", 1) if strip(c).startswith("ال") else strip(c) for c in cands}
    for w in words:
        a = strip(w["ar"]).rstrip("؟.!")
        a = a[2:] if a.startswith("ال") else a
        a = a.rstrip("ٌٍ")
        if a in keys:
            return w["unit"]
    return None


def build(content_dir):
    words = json.load(open(os.path.join(content_dir, "words.json"), encoding="utf-8"))
    items = []
    for v in VERBS:
        it = verb(v)
        it["unit"] = first_unit(words, it["ar"], it["past"]) or "b1u07"
        it["keys"] = sorted({key(it["ar"]), key(it["past"])})
        items.append(it)
    for n in NOUNS:
        it = noun(n)
        it["unit"] = first_unit(words, n[1], n[1] + "ٌ") or "b1u07"
        it["keys"] = [key(n[1])]
        items.append(it)
    roots = {}
    for it in items:
        roots.setdefault(it["root"], []).append(it["id"])
    for it in items:
        it["family"] = [i for i in roots[it["root"]] if i != it["id"]]
    json.dump({"items": items}, open(os.path.join(content_dir, "forms.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print("forms:", len(items), "words")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build(os.path.join(here, "..", "public", "content"))
