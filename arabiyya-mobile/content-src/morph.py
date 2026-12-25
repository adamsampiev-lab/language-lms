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
        weak = cl[0] == "ا" and i < len(rl) and rl[i] in "وي" and 0 < i < len(rl) - 1 and rl[i] not in strip(text)
        hit = i < len(rl) and (base == rl[i] or weak)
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
    ("darras", "درس", "دَرَّس", "دَرِّس", "ُ", "", "преподавать", "to teach", True),
    ("kharaj", "خرج", "خَرَج", "خْرُج", "َ", "اُ", "выходить", "to go out", False),
    ("tarak", "ترك", "تَرَك", "تْرُك", "َ", "اُ", "оставлять", "to leave (sth)", True),
    ("hadar", "حضر", "حَضَر", "حْضُر", "َ", "اُ", "приходить, присутствовать", "to attend, come", False),
    ("ahdar", "حضر", "أَحْضَر", "حْضِر", "ُ", "أَ", "приносить, привозить", "to bring", True),
    ("takallam", "كلم", "تَكَلَّم", "تَكَلَّم", "َ", "", "говорить", "to speak", False),
    ("intaqal", "نقل", "اِنْتَقَل", "نْتَقِل", "َ", "اِ", "переезжать", "to move", False),
    ("tazawwaj", "زوج", "تَزَوَّج", "تَزَوَّج", "َ", "", "жениться", "to marry", True),
    ("fatah", "فتح", "فَتَح", "فْتَح", "َ", "اِ", "открывать", "to open", True),
    ("faqad", "فقد", "فَقَد", "فْقِد", "َ", "اِ", "терять", "to lose", True),
    ("ghadar", "غدر", "غادَر", "غادِر", "ُ", "", "покидать, вылетать", "to leave, depart", True),
    ("shaar", "شعر", "شَعَر", "شْعُر", "َ", "اُ", "чувствовать", "to feel", False),
    ("itamar", "عمر", "اِعْتَمَر", "عْتَمِر", "َ", "اِ", "совершать умру", "to perform umrah", False),
    ("halaq", "حلق", "حَلَق", "حْلِق", "َ", "اِ", "брить", "to shave", True),
    ("labis", "لبس", "لَبِس", "لْبَس", "َ", "اِ", "надевать", "to put on", True),
    ("khala", "خلع", "خَلَع", "خْلَع", "َ", "اِ", "снимать (одежду)", "to take off", True),
    ("dhabah", "ذبح", "ذَبَح", "ذْبَح", "َ", "اِ", "резать (жертву)", "to slaughter", True),
    ("qabal", "قبل", "قابَل", "قابِل", "ُ", "", "встречаться (с кем-то)", "to meet", True),
    ("nasah", "نصح", "نَصَح", "نْصَح", "َ", "اِ", "советовать", "to advise", True),
    ("fahas", "فحص", "فَحَص", "فْحَص", "َ", "اِ", "осматривать", "to examine", True),
    ("safar", "سفر", "سافَر", "سافِر", "ُ", "", "путешествовать, ехать", "to travel", False),
    ("saad", "سعد", "ساعَد", "ساعِد", "ُ", "", "помогать", "to help", True),
    ("iqtarab", "قرب", "اِقْتَرَب", "قْتَرِب", "َ", "اِ", "приближаться", "to approach", False),
    ("irtafa", "رفع", "اِرْتَفَع", "رْتَفِع", "َ", "اِ", "подниматься", "to rise", False),
    ("taghayyab", "غيب", "تَغَيَّب", "تَغَيَّب", "َ", "", "отсутствовать", "to be absent", False),
    ("wasal", "وصل", "وَصَل", "صِل", "َ", "", "прибывать", "to arrive", False),
]
# words of Level 2: a word is left out while its unit is not in words.json
VERBS_2 = [
    # level 2, unit 1
    ("ittaba", "تبع", "اِتَّبَع", "تَّبِع", "َ", "اِ", "соблюдать, следовать", "to follow", True),
    ("ahsan", "حسن", "أَحْسَن", "حْسِن", "ُ", "أَ", "делать хорошо", "to do well", True),
    ("ikhtalaf", "خلف", "اِخْتَلَف", "خْتَلِف", "َ", "اِ", "отличаться", "to differ", False),
    ("akhadh", "ءخذ", "أَخَذ", "أْخُذ", "َ", "", "брать; начинать", "to take; to begin", True),
    ("asbah", "صبح", "أَصْبَح", "صْبِح", "ُ", "أَ", "становиться", "to become", False),
    ("itaqad", "عقد", "اِعْتَقَد", "عْتَقِد", "َ", "اِ", "думать, считать", "to think, believe", False),
    ("tashabah", "شبه", "تَشابَه", "تَشابَه", "َ", "", "быть похожими", "to be alike", False),
    ("taqaddam", "قدم", "تَقَدَّم", "تَقَدَّم", "َ", "", "продвигаться, развиваться", "to advance", False),
    ("hawal", "حول", "حاوَل", "حاوِل", "ُ", "", "пытаться", "to try", True),
    ("hadath", "حدث", "حَدَث", "حْدُث", "َ", "اُ", "случаться, происходить", "to happen", False),
    ("hadhdhar", "حذر", "حَذَّر", "حَذِّر", "ُ", "", "предостерегать", "to warn", True),
    ("zahar", "ظهر", "ظَهَر", "ظْهَر", "َ", "اِ", "появляться, выясняться", "to appear", False),
    ("alaj", "علج", "عالَج", "عالِج", "ُ", "", "лечить", "to treat (a patient)", True),
    ("fakkar", "فكر", "فَكَّر", "فَكِّر", "ُ", "", "думать", "to think", False),
    ("maras", "مرس", "مارَس", "مارِس", "ُ", "", "заниматься (спортом)", "to do, practise", True),
    ("najah", "نجح", "نَجَح", "نْجَح", "َ", "اِ", "добиваться успеха", "to succeed", False),
    ("naqas", "نقص", "نَقَص", "نْقُص", "َ", "اُ", "уменьшаться", "to decrease", False),
    ("wajad", "وجد", "وَجَد", "جِد", "َ", "", "находить", "to find", True),
    ("amar", "ءمر", "أَمَر", "أْمُر", "َ", "", "велеть, приказывать", "to order, tell to", True),
    ("faal", "فعل", "فَعَل", "فْعَل", "َ", "اِ", "делать", "to do", True),
    ("ibtaad", "بعد", "اِبْتَعَد", "بْتَعِد", "َ", "اِ", "держаться подальше", "to keep away", False),
    # level 2, unit 2
    ("ghayyar", "غير", "غَيَّر", "غَيِّر", "ُ", "", "менять", "to change", True),
    ("qasad", "قصد", "قَصَد", "قْصِد", "َ", "اِ", "иметь в виду", "to mean", False),
    ("sadaq", "صدق", "صَدَق", "صْدُق", "َ", "اُ", "говорить правду", "to tell the truth", False),
    ("naqash", "نقش", "ناقَش", "ناقِش", "ُ", "", "обсуждать", "to discuss", True),
    ("laib", "لعب", "لَعِب", "لْعَب", "َ", "اِ", "играть", "to play", False),
    ("sabah", "سبح", "سَبَح", "سْبَح", "َ", "اِ", "плавать", "to swim", False),
    ("nasab", "نصب", "نَصَب", "نْصِب", "َ", "اِ", "ставить (палатку)", "to pitch (a tent)", True),
    ("hamal", "حمل", "حَمَل", "حْمِل", "َ", "اِ", "нести", "to carry", True),
    # level 2, unit 3
    ("haqqaq", "حقق", "حَقَّق", "حَقِّق", "ُ", "", "осуществлять, приносить", "to achieve, bring about", True),
    ("raja", "رجع", "رَجَع", "رْجِع", "َ", "اِ", "возвращаться", "to return", False),
    ("ajaz", "عجز", "عَجَز", "عْجِز", "َ", "اِ", "быть не в силах", "to be unable", False),
    ("sahir", "سهر", "سَهِر", "سْهَر", "َ", "اِ", "не спать допоздна", "to stay up late", False),
    ("taghayyar", "غير", "تَغَيَّر", "تَغَيَّر", "َ", "", "меняться", "to change", False),
    # level 2, unit 4
    ("rahal", "رحل", "رَحَل", "رْحَل", "َ", "اِ", "переезжать, уезжать", "to move, leave", False),
    ("hajar", "هجر", "هاجَر", "هاجِر", "ُ", "", "переселяться", "to migrate", False),
    ("wajah", "وجه", "واجَه", "واجِه", "ُ", "", "сталкиваться с", "to face", True),
    ("adrak", "درك", "أَدْرَك", "دْرِك", "ُ", "أَ", "понимать, осознавать", "to realise", True),
    ("balagh", "بلغ", "بَلَغ", "بْلُغ", "َ", "اُ", "достигать", "to reach", True),
    ("ishtahar", "شهر", "اِشْتَهَر", "شْتَهِر", "َ", "اِ", "быть известным", "to be famous", False),
    ("inataf", "عطف", "اِنْعَطَف", "نْعَطِف", "َ", "اِ", "поворачивать", "to turn", False),
    ("ittajah", "وجه", "اِتَّجَه", "تَّجِه", "َ", "اِ", "направляться", "to head, go", False),
    # level 2, unit 5
    ("qaddam", "قدم", "قَدَّم", "قَدِّم", "ُ", "", "подавать, представлять", "to submit, present", True),
    ("iltahaq", "لحق", "اِلْتَحَق", "لْتَحِق", "َ", "اِ", "поступать, присоединяться", "to join, enrol", False),
    ("raghib", "رغب", "رَغِب", "رْغَب", "َ", "اِ", "желать", "to wish", False),
    ("hasal", "حصل", "حَصَل", "حْصُل", "َ", "اُ", "получать", "to get, obtain", False),
    ("wafaq", "وفق", "وافَق", "وافِق", "ُ", "", "соглашаться", "to agree", False),
    ("intashar", "نشر", "اِنْتَشَر", "نْتَشِر", "َ", "اِ", "распространяться", "to spread", False),
    ("taaththar", "ءثر", "تَأَثَّر", "تَأَثَّر", "َ", "", "испытывать влияние", "to be influenced", False),
    ("tarjam", "ترجم", "تَرْجَم", "تَرْجِم", "ُ", "", "переводить", "to translate", True),
    ("taakhkhar", "ءخر", "تَأَخَّر", "تَأَخَّر", "َ", "", "отставать, опаздывать", "to fall behind, be late", False),
    ("ashraf", "شرف", "أَشْرَف", "شْرِف", "ُ", "أَ", "следить, руководить", "to supervise", False),
    ("waffar", "وفر", "وَفَّر", "وَفِّر", "ُ", "", "обеспечивать", "to provide", True),
    # level 2, unit 6
    ("takharraj", "خرج", "تَخَرَّج", "تَخَرَّج", "َ", "", "оканчивать (университет)", "to graduate", False),
    ("nazzaf", "نظف", "نَظَّف", "نَظِّف", "ُ", "", "убирать, чистить", "to clean", True),
    ("afsad", "فسد", "أَفْسَد", "فْسِد", "ُ", "أَ", "портить", "to spoil", True),
    ("aslah", "صلح", "أَصْلَح", "صْلِح", "ُ", "أَ", "исправлять, чинить", "to put right, repair", True),
    ("ightarab", "غرب", "اِغْتَرَب", "غْتَرِب", "َ", "اِ", "уезжать на чужбину", "to go abroad to live", False),
    ("sahib", "صحب", "صَحِب", "صْحَب", "َ", "اِ", "брать с собой, сопровождать", "to take along", True),
    ("hafaz", "حفظ", "حافَظ", "حافِظ", "ُ", "", "сохранять", "to preserve", False),
    ("itamad", "عمد", "اِعْتَمَد", "عْتَمِد", "َ", "اِ", "полагаться", "to depend", False),
    ("ihtatab", "حطب", "اِحْتَطَب", "حْتَطِب", "َ", "اِ", "собирать дрова", "to gather firewood", False),
    ("tasaddaq", "صدق", "تَصَدَّق", "تَصَدَّق", "َ", "", "подавать милостыню", "to give charity", False),
    ("amsak", "مسك", "أَمْسَك", "مْسِك", "ُ", "أَ", "держать", "to hold", True),
    ("dafa", "دفع", "دَفَع", "دْفَع", "َ", "اِ", "платить, отдавать", "to pay, hand over", True),
    ("mana", "منع", "مَنَع", "مْنَع", "َ", "اِ", "отказывать, запрещать", "to refuse, forbid", True),
    # level 2, unit 7
    ("taallam", "علم", "تَعَلَّم", "تَعَلَّم", "َ", "", "учиться, изучать", "to learn", True),
    ("fahim", "فهم", "فَهِم", "فْهَم", "َ", "اِ", "понимать", "to understand", True),
    ("hafiz", "حفظ", "حَفِظ", "حْفَظ", "َ", "اِ", "учить наизусть, хранить", "to memorise, keep", True),
    ("aqrad", "قرض", "أَقْرَض", "قْرِض", "ُ", "أَ", "давать взаймы", "to lend", True),
    ("iqtarad", "قرض", "اِقْتَرَض", "قْتَرِض", "َ", "اِ", "заимствовать", "to borrow", True),
    ("izdahar", "زهر", "اِزْدَهَر", "زْدَهِر", "َ", "اِ", "расцветать", "to flourish", False),
    ("hajar_u", "هجر", "هَجَر", "هْجُر", "َ", "اُ", "покидать, оставлять", "to abandon", True),
    ("istamal", "عمل", "اِسْتَعْمَل", "سْتَعْمِل", "َ", "اِ", "использовать", "to use", True),
    ("harab", "حرب", "حارَب", "حارِب", "ُ", "", "бороться, воевать", "to fight", True),
    ("shajja", "شجع", "شَجَّع", "شَجِّع", "ُ", "", "поощрять", "to encourage", True),
    # level 2, unit 8
    ("manah", "منح", "مَنَح", "مْنَح", "َ", "اِ", "вручать, даровать", "to award, grant", True),
    ("khadam", "خدم", "خَدَم", "خْدِم", "َ", "اِ", "служить", "to serve", True),
    ("inqasam", "قسم", "اِنْقَسَم", "نْقَسِم", "َ", "اِ", "делиться", "to be divided", False),
    ("sharak", "شرك", "شارَك", "شارِك", "ُ", "", "участвовать", "to take part", True),
    ("alan", "علن", "أَعْلَن", "عْلِن", "ُ", "أَ", "объявлять", "to announce", True),
    ("ishtarak", "شرك", "اِشْتَرَك", "شْتَرِك", "َ", "اِ", "участвовать", "to take part", False),
    # level 2, unit 9
    ("rabat", "ربط", "رَبَط", "رْبِط", "َ", "اِ", "связывать", "to connect", True),
    ("baath", "بعث", "بَعَث", "بْعَث", "َ", "اِ", "отправлять", "to send", True),
    ("arsal", "رسل", "أَرْسَل", "رْسِل", "ُ", "أَ", "посылать", "to send", True),
    ("rafad", "رفض", "رَفَض", "رْفُض", "َ", "اُ", "отвергать", "to reject", True),
    ("farad", "فرض", "فَرَض", "فْرِض", "َ", "اِ", "навязывать", "to impose", True),
    ("malak", "ملك", "مَلَك", "مْلِك", "َ", "اِ", "владеть", "to own", True),
    ("tajawwal", "جول", "تَجَوَّل", "تَجَوَّل", "َ", "", "прогуливаться", "to walk around", False),
    ("istakhdam", "خدم", "اِسْتَخْدَم", "سْتَخْدِم", "َ", "اِ", "использовать", "to use", True),
    ("sana", "صنع", "صَنَع", "صْنَع", "َ", "اِ", "делать, производить", "to make", True),
    ("tahaddath", "حدث", "تَحَدَّث", "تَحَدَّث", "َ", "", "беседовать", "to talk", False),
    # level 2, unit 10
    ("ightasal", "غسل", "اِغْتَسَل", "غْتَسِل", "َ", "اِ", "мыться, купаться", "to bathe", False),
    ("tatahhar", "طهر", "تَطَهَّر", "تَطَهَّر", "َ", "", "очищаться", "to purify oneself", False),
    ("qabil", "قبل", "قَبِل", "قْبَل", "َ", "اِ", "принимать", "to accept", True),
    ("takarrar", "كرر", "تَكَرَّر", "تَكَرَّر", "َ", "", "повторяться", "to be repeated", False),
    ("nazal", "نزل", "نَزَل", "نْزِل", "َ", "اِ", "спускаться", "to come down", False),
    ("lahaz", "لحظ", "لاحَظ", "لاحِظ", "ُ", "", "замечать", "to notice", True),
    ("anfaq", "نفق", "أَنْفَق", "نْفِق", "ُ", "أَ", "тратить", "to spend", True),
    ("haraq", "حرق", "حَرَق", "حْرِق", "َ", "اِ", "сжигать", "to burn", True),
    ("tanawal", "نول", "تَناوَل", "تَناوَل", "َ", "", "принимать (пищу, лекарство)", "to have (food, medicine)", True),
    ("ijtama", "جمع", "اِجْتَمَع", "جْتَمِع", "َ", "اِ", "собираться", "to meet, gather", False),
]
IMP_OVERRIDE = {"akal": "كُل", "akhadh": "خُذ", "amar": "مُر"}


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
    tables.append({"id": "past", "short": T("Прошедшее", "Past", "الماضِي"), "title": T("Прошедшее время", "Past tense", "الماضي"),
                   "rows": [{"label": plabel(i), "cells": [join(stem(past, root), PAST_SUF[i])]} for i in range(13)]})
    tables.append({"id": "pres", "short": T("Настоящее", "Present", "المُضارِع"), "title": T("Настоящее время", "Present tense", "المُضارِع"),
                   "rows": [{"label": plabel(i), "cells": [pres_form(root, pres, pv, i)]} for i in range(13)]})
    tables.append({"id": "fut", "short": T("Будущее", "Future", "المُسْتَقْبَل"), "title": T("Будущее время (سَـ)", "Future (سَـ)", "المُسْتَقْبَل"),
                   "rows": [{"label": plabel(i), "cells": [merge([X("سَ")] + pres_form(root, pres, pv, i))]} for i in range(13)]})
    if vid in IMP_OVERRIDE:
        ib = stem(IMP_OVERRIDE[vid], root)
    else:
        ib = ([X(imp_pre)] if imp_pre else []) + stem(pres, root)
    tables.append({"id": "imp", "short": T("Приказ", "Command", "الأَمْر"), "title": T("Повелительное наклонение", "Imperative", "الأَمْر"),
                   "rows": [{"label": plabel(i), "cells": [join(ib, suf)]} for i, suf in IMP]})
    tables.append({"id": "neg", "short": T("Отрицание", "Negative", "النَّفْي"), "title": T("Отрицание", "Negation", "النَّفْي"),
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
        tables.append({"id": "obj", "short": T("Меня, тебя", "Me, you", "مَعَ الضَّمير"), "title": T("С местоимением-дополнением", "With an object pronoun", "مَعَ الضَّمير"),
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
    ("sadiqa", "صَديقَة", "صدق", "f", "", "sf", "подруга", "friend (f.)"),
    ("tabiba", "طَبيبَة", "طبب", "f", "", "sf", "врач (ж.)", "doctor (f.)"),
    ("muallima", "مُعَلِّمَة", "علم", "f", "", "sf", "учительница", "teacher (f.)"),
    ("sura", "صورَة", "صور", "f", "صُوَر", "br", "фотография, картина", "picture"),
    ("usra", "أُسْرَة", "ءسر", "f", "أُسَر", "br", "семья", "family"),
    ("jadd", "جَدّ", "جدد", "m", "أَجْداد", "br", "дедушка", "grandfather"),
    ("jadda", "جَدَّة", "جدد", "f", "", "sf", "бабушка", "grandmother"),
    ("walid", "والِد", "ولد", "m", "", "sm", "отец", "father"),
    ("walida", "والِدَة", "ولد", "f", "", "sf", "мать", "mother"),
    ("shajara", "شَجَرَة", "شجر", "f", "أَشْجار", "br", "дерево", "tree"),
    ("amm", "عَمّ", "عمم", "m", "أَعْمام", "br", "дядя (брат отца)", "uncle"),
    ("amma", "عَمَّة", "عمم", "f", "", "sf", "тётя (сестра отца)", "aunt"),
    ("nazzara", "نَظّارَة", "نظر", "f", "", "sf", "очки", "glasses"),
    ("hammam", "حَمّام", "حمم", "m", "", "sf", "ванная", "bathroom"),
    ("raqm", "رَقْم", "رقم", "m", "أَرْقام", "br", "номер", "number"),
    ("dawr", "دَوْر", "دور", "m", "أَدْوار", "br", "этаж", "floor"),
    ("arika", "أَريكَة", "ءرك", "f", "أَرائِك", "dp", "кресло, диван", "sofa"),
    ("sajjada", "سَجّادَة", "سجد", "f", "", "sf", "ковёр", "carpet"),
    ("sarir", "سَرير", "سرر", "m", "أَسِرَّة", "br", "кровать", "bed"),
    ("thallaja", "ثَلّاجَة", "ثلج", "f", "", "sf", "холодильник", "fridge"),
    ("furn", "فُرْن", "فرن", "m", "أَفْران", "br", "духовка", "oven"),
    ("sahifa", "صَحيفَة", "صحف", "f", "صُحُف", "br", "газета", "newspaper"),
    ("maida", "مائِدَة", "ميد", "f", "مَوائِد", "dp", "стол (накрытый)", "dining table"),
    ("zawja", "زَوْجَة", "زوج", "f", "", "sf", "жена", "wife"),
    ("zawj", "زَوْج", "زوج", "m", "أَزْواج", "br", "муж", "husband"),
    ("munabbih", "مُنَبِّه", "نبه", "m", "", "sf", "будильник", "alarm clock"),
    ("musafir", "مُسافِر", "سفر", "m", "", "sm", "путешественник", "traveller"),
    ("taira", "طائِرَة", "طير", "f", "", "sf", "самолёт", "plane"),
    ("saff", "صَفّ", "صفف", "m", "صُفوف", "br", "класс", "class"),
    ("ikhtibar", "اِخْتِبار", "خبر", "m", "", "sf", "экзамен, контрольная", "test"),
    ("lawha", "لَوْحَة", "لوح", "f", "", "sf", "доска; картина", "board; painting"),
    ("sharika", "شَرِكَة", "شرك", "f", "", "sf", "компания, фирма", "company"),
    ("saa", "ساعَة", "سوع", "f", "", "sf", "час; часы", "hour; clock"),
    ("saydali", "صَيْدَلِيّ", "صيدل", "m", "", "sm", "фармацевт", "pharmacist"),
    ("mumarrid", "مُمَرِّض", "مرض", "m", "", "sm", "медбрат", "nurse"),
    ("tayyar", "طَيّار", "طير", "m", "", "sm", "пилот", "pilot"),
    ("tifl", "طِفْل", "طفل", "m", "أَطْفال", "br", "ребёнок", "child"),
    ("mihna", "مِهْنَة", "مهن", "f", "مِهَن", "br", "профессия", "profession"),
    ("mujam", "مُعْجَم", "عجم", "m", "مَعاجِم", "dp", "словарь", "dictionary"),
    ("daftar", "دَفْتَر", "دفتر", "m", "دَفاتِر", "dp", "тетрадь", "notebook"),
    ("qamis", "قَميص", "قمص", "m", "قُمْصان", "br", "рубашка", "shirt"),
    ("thawb", "ثَوْب", "ثوب", "m", "أَثْواب", "br", "тоб (длинная рубаха)", "thobe"),
    ("qism", "قِسْم", "قسم", "m", "أَقْسام", "br", "отдел", "department"),
    ("mizalla", "مِظَلَّة", "ظلل", "f", "", "sf", "зонт", "umbrella"),
    ("khayma", "خَيْمَة", "خيم", "f", "خِيام", "br", "палатка, шатёр", "tent"),
    ("rihla", "رِحْلَة", "رحل", "f", "", "sf", "поездка, путешествие", "trip"),
    ("madina", "مَدينَة", "مدن", "f", "مُدُن", "br", "город", "city"),
    ("mushkila", "مُشْكِلَة", "شكل", "f", "مَشاكِل", "dp", "проблема", "problem"),
    ("qitar", "قِطار", "قطر", "m", "", "sf", "поезд", "train"),
    ("hiwaya", "هِوايَة", "هوي", "f", "", "sf", "увлечение, хобби", "hobby"),
    ("majalla", "مَجَلَّة", "جلل", "f", "", "sf", "журнал", "magazine"),
    ("marid", "مَعْرِض", "عرض", "m", "مَعارِض", "dp", "выставка", "exhibition"),
    ("kalima", "كَلِمَة", "كلم", "f", "", "sf", "слово", "word"),
    ("lugha", "لُغَة", "لغو", "f", "", "sf", "язык", "language"),
    ("tabi", "طابَع", "طبع", "m", "طَوابِع", "dp", "марка", "stamp"),
    ("tadhkira", "تَذْكِرَة", "ذكر", "f", "تَذاكِر", "dp", "билет", "ticket"),
    ("muwazzaf", "مُوَظَّف", "وظف", "m", "", "sm", "служащий", "employee"),
    ("funduq", "فُنْدُق", "فندق", "m", "فَنادِق", "dp", "гостиница", "hotel"),
    ("haqiba", "حَقيبَة", "حقب", "f", "حَقائِب", "dp", "сумка, чемодан", "bag"),
    ("lawn", "لَوْن", "لون", "m", "أَلْوان", "br", "цвет", "colour"),
    ("rajul", "رَجُل", "رجل", "m", "رِجال", "br", "мужчина", "man"),
    ("mawid", "مَوْعِد", "وعد", "m", "مَواعِد", "dp", "назначенное время, приём", "appointment"),
    ("qalb", "قَلْب", "قلب", "m", "قُلوب", "br", "сердце", "heart"),
    ("sadr", "صَدْر", "صدر", "m", "صُدور", "br", "грудь", "chest"),
    ("shakhs", "شَخْص", "شخص", "m", "أَشْخاص", "br", "человек", "person"),
    ("id", "عيد", "عود", "m", "أَعْياد", "br", "праздник", "feast, holiday"),
    ("nahr", "نَهْر", "نهر", "m", "أَنْهار", "br", "река", "river"),
    ("fariq", "فَريق", "فرق", "m", "فِرَق", "br", "команда", "team"),
    ("mazraa", "مَزْرَعَة", "زرع", "f", "مَزارِع", "dp", "ферма", "farm"),
    ("mathaf", "مَتْحَف", "تحف", "m", "مَتاحِف", "dp", "музей", "museum"),
    ("jabal", "جَبَل", "جبل", "m", "جِبال", "br", "гора", "mountain"),
    ("asima", "عاصِمَة", "عصم", "f", "عَواصِم", "dp", "столица", "capital"),
    ("bahr", "بَحْر", "بحر", "m", "بِحار", "br", "море", "sea"),
    ("mudir", "مُدير", "دور", "m", "", "sm", "директор", "director"),
    ("dabit", "ضابِط", "ضبط", "m", "ضُبّاط", "br", "офицер", "officer"),
    ("janah", "جَناح", "جنح", "m", "أَجْنِحَة", "br", "павильон, секция", "wing, pavilion"),
]
NOUNS_2 = [
    # level 2, unit 1
    ("marad", "مَرَض", "مرض", "m", "أَمْراض", "br", "болезнь", "illness"),
    ("batn", "بَطْن", "بطن", "m", "بُطون", "br", "живот", "stomach, belly"),
    ("hala", "حالَة", "حول", "f", "", "sf", "состояние", "condition, state"),
    ("qissa", "قِصَّة", "قصص", "f", "قِصَص", "br", "история, рассказ", "story"),
    ("mahall", "مَحَلّ", "حلل", "m", "", "sf", "магазин", "shop"),
    ("alama", "عَلامَة", "علم", "f", "", "sf", "признак, знак", "sign"),
    ("marra", "مَرَّة", "مرر", "f", "", "sf", "раз", "time, once"),
    ("amr", "أَمْر", "ءمر", "m", "أُمور", "br", "дело, вопрос", "matter"),
    # level 2, unit 2
    ("balad", "بَلَد", "بلد", "m", "بِلاد", "br", "страна", "country"),
    ("utla", "عُطْلَة", "عطل", "f", "عُطَل", "br", "отпуск, каникулы", "holiday"),
    ("uslub", "أُسْلوب", "سلب", "m", "أَساليب", "br", "способ, образ", "way, style"),
    ("hadaf", "هَدَف", "هدف", "m", "أَهْداف", "br", "цель", "aim"),
    ("aql", "عَقْل", "عقل", "m", "عُقول", "br", "ум, разум", "mind"),
    ("jism", "جِسْم", "جسم", "m", "أَجْسام", "br", "тело", "body"),
    ("fikra", "فِكْرَة", "فكر", "f", "أَفْكار", "br", "мысль, идея", "idea"),
    ("hadiqa", "حَديقَة", "حدق", "f", "حَدائِق", "br", "сад, парк", "garden, park"),
    ("ghaba", "غابَة", "غيب", "f", "", "sf", "лес", "forest"),
    ("mukhayyam", "مُخَيَّم", "خيم", "m", "", "sf", "лагерь", "camp"),
    # level 2, unit 3
    ("haqiqa", "حَقيقَة", "حقق", "f", "حَقائِق", "br", "правда, истина", "truth, fact"),
    ("khilaf", "خِلاف", "خلف", "m", "", "sf", "разногласие", "disagreement"),
    ("shakhsiyya", "شَخْصِيَّة", "شخص", "f", "", "sf", "личность, характер", "personality, character"),
    ("marhala", "مَرْحَلَة", "رحل", "f", "مَراحِل", "br", "этап, период", "stage"),
    ("sabab", "سَبَب", "سبب", "m", "أَسْباب", "br", "причина", "reason"),
    ("nizam", "نِظام", "نظم", "m", "أَنْظِمَة", "br", "устройство, порядок", "system, order"),
    ("mujtama", "مُجْتَمَع", "جمع", "m", "", "sf", "общество", "society"),
    ("alaqa", "عَلاقَة", "علق", "f", "", "sf", "связь, отношения", "relationship"),
    ("qawl", "قَوْل", "قول", "m", "أَقْوال", "br", "слова, высказывание", "saying"),
    # level 2, unit 4
    ("masna", "مَصْنَع", "صنع", "m", "مَصانِع", "br", "завод", "factory"),
    ("shari", "شارِع", "شرع", "m", "شَوارِع", "br", "улица", "street"),
    ("tariq", "طَريق", "طرق", "m", "طُرُق", "br", "дорога", "road, way"),
    ("dawla", "دَوْلَة", "دول", "f", "دُوَل", "br", "государство", "state, country"),
    ("qarn", "قَرْن", "قرن", "m", "قُرون", "br", "век", "century"),
    ("hukuma", "حُكومَة", "حكم", "f", "", "sf", "правительство", "government"),
    ("masrif", "مَصْرِف", "صرف", "m", "مَصارِف", "br", "банк", "bank"),
    ("imara", "عِمارَة", "عمر", "f", "", "sf", "многоэтажный дом", "building"),
    ("saydaliyya", "صَيْدَلِيَّة", "صدل", "f", "", "sf", "аптека", "pharmacy"),
    # level 2, unit 5
    ("amid", "عَميد", "عمد", "m", "عُمَداء", "br", "декан", "dean"),
    ("fursa", "فُرْصَة", "فرص", "f", "فُرَص", "br", "возможность", "opportunity"),
    ("ilm", "عِلْم", "علم", "m", "عُلوم", "br", "знание, наука", "knowledge, science"),
    ("jamal", "جَمَل", "جمل", "m", "جِمال", "br", "верблюд", "camel"),
    ("shahada", "شَهادَة", "شهد", "f", "", "sf", "аттестат, диплом", "certificate, degree"),
    ("hadara", "حَضارَة", "حضر", "f", "", "sf", "цивилизация", "civilisation"),
    ("alim", "عالِم", "علم", "m", "عُلَماء", "br", "учёный", "scholar, scientist"),
    ("mahad", "مَعْهَد", "عهد", "m", "مَعاهِد", "br", "институт", "institute"),
    ("fard", "فَرْد", "فرد", "m", "أَفْراد", "br", "отдельный человек", "individual"),
    # level 2, unit 6
    ("muqabala", "مُقابَلَة", "قبل", "f", "", "sf", "собеседование, встреча", "interview, meeting"),
    ("natija", "نَتيجَة", "نتج", "f", "نَتائِج", "br", "результат", "result"),
    ("shart", "شَرْط", "شرط", "m", "شُروط", "br", "условие", "condition"),
    ("wazifa", "وَظيفَة", "وظف", "f", "وَظائِف", "br", "должность, дело", "job, function"),
    ("ratib", "راتِب", "رتب", "m", "رَواتِب", "br", "зарплата", "salary"),
    ("majal", "مَجال", "جول", "m", "", "sf", "область, сфера", "field"),
    ("watan", "وَطَن", "وطن", "m", "أَوْطان", "br", "родина", "homeland"),
    ("habl", "حَبْل", "حبل", "m", "حِبال", "br", "верёвка", "rope"),
    ("dirham", "دِرْهَم", "درهم", "m", "دَراهِم", "br", "дирхам", "dirham"),
    # level 2, unit 7
    ("qaida", "قاعِدَة", "قعد", "f", "قَواعِد", "br", "правило", "rule"),
    ("idhaa", "إِذاعَة", "ذيع", "f", "", "sf", "радио", "radio"),
    ("sawt", "صَوْت", "صوت", "m", "أَصْوات", "br", "звук, голос", "sound, voice"),
    ("nasiha", "نَصيحَة", "نصح", "f", "نَصائِح", "br", "совет", "advice"),
    ("qabila", "قَبيلَة", "قبل", "f", "قَبائِل", "br", "племя", "tribe"),
    ("lahja", "لَهْجَة", "لهج", "f", "لَهَجات", "br", "диалект", "dialect"),
    ("lafz", "لَفْظ", "لفظ", "m", "أَلْفاظ", "br", "слово, выражение", "word, expression"),
    ("shab", "شَعْب", "شعب", "m", "شُعوب", "br", "народ", "people, nation"),
    ("harf", "حَرْف", "حرف", "m", "حُروف", "br", "буква", "letter"),
    ("era", "عَصْر", "عصر", "m", "عُصور", "br", "эпоха, век", "era, age"),
    ("umma", "أُمَّة", "أمم", "f", "أُمَم", "br", "нация, община", "nation"),
    # level 2, unit 8
    ("jaiza", "جائِزَة", "جوز", "f", "جَوائِز", "br", "награда, премия", "prize"),
    ("musabaqa", "مُسابَقَة", "سبق", "f", "", "sf", "конкурс, соревнование", "competition"),
    ("dir", "دِرْع", "درع", "m", "دُروع", "br", "почётный щит", "award shield"),
    ("lajna", "لَجْنَة", "لجن", "f", "لِجان", "br", "комиссия", "committee"),
    ("muassasa", "مُؤَسَّسَة", "أسس", "f", "", "sf", "фонд, учреждение", "foundation"),
    ("malik", "مَلِك", "ملك", "m", "مُلوك", "br", "король", "king"),
    ("sifa", "صِفَة", "وصف", "f", "", "sf", "качество, свойство", "quality"),
    ("nashat", "نَشاط", "نشط", "m", "أَنْشِطَة", "br", "занятие, деятельность", "activity"),
    ("bitaqa", "بِطاقَة", "بطق", "f", "", "sf", "карточка", "card"),
    ("mablagh", "مَبْلَغ", "بلغ", "m", "مَبالِغ", "br", "сумма", "sum"),
    ("haflx", "حَفْل", "حفل", "m", "", "sf", "праздник, вечер", "party, ceremony"),
    ("adab", "أَدَب", "أدب", "m", "آداب", "br", "литература; воспитанность", "literature; good manners"),
    # level 2, unit 9
    ("shabaka", "شَبَكَة", "شبك", "f", "", "sf", "сеть", "network"),
    ("shasha", "شاشَة", "شوش", "f", "", "sf", "экран", "screen"),
    ("hasub", "حاسوب", "حسب", "m", "حَواسيب", "br", "компьютер", "computer"),
    ("faida", "فائِدَة", "فيد", "f", "فَوائِد", "br", "польза", "use, benefit"),
    ("risala", "رِسالَة", "رسل", "f", "رَسائِل", "br", "письмо", "letter"),
    ("unwan", "عُنْوان", "عنون", "m", "عَناوين", "br", "адрес; заглавие", "address; title"),
    ("markaz", "مَرْكَز", "ركز", "m", "مَراكِز", "br", "центр", "centre"),
    ("bahth", "بَحْث", "بحث", "m", "بُحوث", "br", "исследование", "research"),
    ("qarra", "قارَّة", "قرر", "f", "", "sf", "континент", "continent"),
    ("wasila", "وَسيلَة", "وسل", "f", "وَسائِل", "br", "средство", "means"),
    ("araba", "عَرَبَة", "عرب", "f", "", "sf", "повозка", "cart"),
    ("safina", "سَفينَة", "سفن", "f", "سُفُن", "br", "корабль", "ship"),
    ("khabar", "خَبَر", "خبر", "m", "أَخْبار", "br", "новость", "news"),
    ("nadwa", "نَدْوَة", "ندو", "f", "", "sf", "встреча-обсуждение, семинар", "seminar"),
    ("dayf", "ضَيْف", "ضيف", "m", "ضُيوف", "br", "гость", "guest"),
    ("hujja", "حُجَّة", "حجج", "f", "حُجَج", "br", "довод", "argument"),
    ("janib", "جانِب", "جنب", "m", "جَوانِب", "br", "сторона", "side"),
    ("harb", "حَرْب", "حرب", "f", "حُروب", "br", "война", "war"),
    # level 2, unit 10
    ("itr", "عِطْر", "عطر", "m", "عُطور", "br", "духи", "perfume"),
    ("naw", "نَوْع", "نوع", "m", "أَنْواع", "br", "вид", "kind"),
    ("jasad", "جَسَد", "جسد", "m", "أَجْساد", "br", "тело", "body"),
    ("maskan", "مَسْكَن", "سكن", "m", "مَساكِن", "br", "жильё", "home, dwelling"),
    ("bia", "بيئَة", "بوأ", "f", "", "sf", "окружающая среда", "environment"),
    ("ibada", "عِبادَة", "عبد", "f", "", "sf", "поклонение", "worship"),
    ("wajh", "وَجْه", "وجه", "m", "وُجوه", "br", "лицо", "face"),
    ("wasakh", "وَسَخ", "وسخ", "m", "أَوْساخ", "br", "грязь", "dirt"),
    ("akla", "أَكْلَة", "أكل", "f", "", "sf", "блюдо", "dish"),
    ("alam", "أَلَم", "ألم", "m", "آلام", "br", "боль", "pain"),
    ("amil", "عامِل", "عمل", "m", "عُمّال", "br", "работник", "worker"),
    ("tabaq", "طَبَق", "طبق", "m", "أَطْباق", "br", "тарелка, блюдо", "plate"),
    ("kub", "كوب", "كوب", "m", "أَكْواب", "br", "стакан, чашка", "cup"),
    ("makan", "مَكان", "كون", "m", "أَماكِن", "br", "место", "place"),
    ("hawiya", "حاوِيَة", "حوي", "f", "", "sf", "контейнер для мусора", "bin"),
]
CASES = [T("Именительный", "Nominative", "الرَّفْع"), T("Винительный", "Accusative", "النَّصْب"), T("Родительный", "Genitive", "الجَرّ")]
POSS = [("ي", "мой", "my"), ("كَ", "твой (м.)", "your (m.)"), ("كِ", "твой (ж.)", "your (f.)"), ("هُ", "его", "his"), ("ها", "её", "her"),
        ("نا", "наш", "our"), ("كُمْ", "ваш (м.)", "your (pl. m.)"), ("كُنَّ", "ваш (ж.)", "your (pl. f.)"), ("هُمْ", "их (м.)", "their (m.)"), ("هُنَّ", "их (ж.)", "their (f.)")]
NUM_M = ["ثَلاثَةُ", "أَرْبَعَةُ", "خَمْسَةُ", "سِتَّةُ", "سَبْعَةُ", "ثَمانِيَةُ", "تِسْعَةُ", "عَشَرَةُ"]   # with masculine nouns
NUM_F = ["ثَلاثُ", "أَرْبَعُ", "خَمْسُ", "سِتُّ", "سَبْعُ", "ثَماني", "تِسْعُ", "عَشْرُ"]               # with feminine nouns


def body(sg, root):
    """Stem pieces; a final ة becomes a suffix piece."""
    if sg.endswith("ة"):
        if sg.endswith("\u064e\u0651ة"):  # قِصَّة: the vowel goes with the ة, the shadda stays on the root
            return stem(sg[:-3] + "\u0651", root), "\u064eة"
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
    t1 = {"id": "case", "short": T("Падежи", "Cases", "الإِعْراب"), "title": T("Падеж и определённость", "Case and definiteness", "الإِعْراب"),
          "cols": [{**T("неопределённое", "indefinite", "نَكِرَة"), "sub": T("без الـ", "without الـ", "بِدونِ الـ")},
                   {**T("определённое", "definite", "مَعْرِفَة"), "sub": T("с الـ", "with الـ", "مَعَ الـ")}],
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
    t2 = {"id": "num", "short": T("Число", "Number", "العَدَد"), "title": T("Число", "Number", "العَدَد"),
          "cols": [T("именительный", "nominative"), T("вин. / род.", "acc. / gen.")],
          "rows": [{"label": T("единственное", "singular", "المُفْرَد"), "cells": [join(sg_full, "ٌ"), join(sg_full, "ٍ")]},
                   {"label": T("двойственное", "dual", "المُثَنّى"), "cells": [join(dual_base, "انِ"), join(dual_base, "َيْنِ")]},
                   {"label": T("множественное", "plural", "الجَمْع"), "cells": [pl_nom, pl_obl]}]}
    poss_base = merge(st + ([S("َت")] if fem else []))
    t3 = {"id": "poss", "short": T("Мой, твой", "My, your", "الضَّمائِر"), "title": T("Мой, твой, его… (притяжательные окончания)", "My, your, his… (possessive endings)", "الضَّمائِرُ المُتَّصِلَة"),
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
    t4 = {"id": "count", "short": T("Счёт 1–10", "Count 1–10", "العَدّ ١–١٠"), "title": T("Счёт 1–10", "Counting 1–10", "العَدَد ١–١٠"), "rows": rows,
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
    for v in VERBS + VERBS_2:
        it = verb(v)
        found = first_unit(words, it["ar"]) or first_unit(words, it["past"])
        if not found and v in VERBS_2:
            continue
        it["unit"] = found or "b1u07"
        it["keys"] = sorted({key(it["ar"]), key(it["past"])})
        items.append(it)
    for n in NOUNS + NOUNS_2:
        it = noun(n)
        found = first_unit(words, n[1], n[1] + "ٌ")
        if not found and n in NOUNS_2:
            continue
        it["unit"] = found or "b1u07"
        pl = next(r for t in it["tables"] if t["id"] == "num" for r in t["rows"] if r["label"]["en"] == "plural")["cells"][0]
        it["keys"] = sorted({key(n[1]), key("".join(x for _, x in pl)).rstrip("ٌٍُ")})
        items.append(it)
    roots = {}
    for it in items:
        roots.setdefault(it["root"], []).append(it["id"])
    for it in items:
        it["family"] = [i for i in roots[it["root"]] if i != it["id"]]
    json.dump({"items": items}, open(os.path.join(content_dir, "forms.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("forms:", len(items), "words")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    build(os.path.join(here, "..", "public", "content"))
