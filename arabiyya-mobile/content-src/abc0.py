"""Lesson 0 of Level 1, Unit 1: the alphabet (owner 2026-12-25). Recognise and read letters; writing them
by hand stays in lesson 9 of units 1-6, similar sounds in lesson 6. Free, optional, without homework.

One step type, "abc"; `part` names the section (table, how, letters, marks, read, check). A step may hold
letter cards, notes with examples, words to read aloud (the reading is under a button) and a quiz."""
from lib import T, tr, step, lesson

NOJOIN = "ادذرزو"
# letter: name, (ru, en) short name, (ru, en) sound, example word (as recorded), (ru, en), picture
A = {
    "ا": ("أَلِفْ", ("алиф", "alif"), ("долгое «а»; ещё держит на себе хамзу: أ", "a long “aa”; it also carries the hamza: أ"), "أَخٌ", ("брат", "brother"), "p29_4"),
    "ب": ("باءْ", ("ба", "baa"), ("«б»", "“b”"), "بابٌ", ("дверь", "door"), "u3_w_door"),
    "ت": ("تاءْ", ("та", "taa"), ("мягкое «т», без выдоха", "“t” as in “tea”"), "تَمْرٌ", ("финики", "dates"), "u5_w_dates"),
    "ث": ("ثاءْ", ("са", "thaa"), ("кончик языка между зубами, как в английском think", "“th” as in “think”"), "ثَوْبٌ", ("длинная рубаха", "long robe"), "u9_w_thobe"),
    "ج": ("جيمْ", ("джим", "jeem"), ("слитное мягкое «дж»", "“j” as in “jam”"), "جَدٌّ", ("дедушка", "grandfather"), "u2_w_grandpa"),
    "ح": ("حاءْ", ("ха", "haa"), ("сильный выдох из середины горла, без хрипа", "a strong breathy “h” from the middle of the throat"), "حَليبٌ", ("молоко", "milk"), "u5_w_milk"),
    "خ": ("خاءْ", ("хо", "khaa"), ("хриплое твёрдое «х»", "“ch” as in Scottish “loch”"), "خُبْزٌ", ("хлеб", "bread"), "u5_w_bread"),
    "د": ("دالْ", ("даль", "daal"), ("«д»", "“d”"), "دَفْتَرٌ", ("тетрадь", "notebook"), "u9_w_notebook"),
    "ذ": ("ذالْ", ("заль", "dhaal"), ("кончик языка между зубами, как в английском this", "“th” as in “this”"), "ذاهِبٌ", ("идущий", "going"), "u6_w_going"),
    "ر": ("راءْ", ("ра", "raa"), ("«р», кончик языка дрожит", "a rolled “r”"), "رَجُلٌ", ("мужчина", "man"), "u14_w_man"),
    "ز": ("زايْ", ("зай", "zaay"), ("звонкое «з»", "“z”"), "زَوْجٌ", ("муж", "husband"), "u5_w_husband"),
    "س": ("سينْ", ("син", "seen"), ("«с»", "“s”"), "سَيّارَةٌ", ("машина", "car"), "u4_w_car"),
    "ش": ("شينْ", ("шин", "sheen"), ("«ш», мягче русского", "“sh”"), "شَجَرَةٌ", ("дерево", "tree"), "u2_w_tree"),
    "ص": ("صادْ", ("сод", "saad"), ("твёрдое глубокое «с», язык поднят к нёбу", "a heavy, deep “s”"), "صورَةٌ", ("картина", "picture"), "u2_w_picture"),
    "ض": ("ضادْ", ("дод", "daad"), ("твёрдое глубокое «д»", "a heavy, deep “d”"), "ضابِطٌ", ("офицер", "officer"), "u13_w_officer"),
    "ط": ("طاءْ", ("то", "taa (heavy)"), ("твёрдое глубокое «т»", "a heavy, deep “t”"), "طائِرَةٌ", ("самолёт", "plane"), "u6_w_plane"),
    "ظ": ("ظاءْ", ("зо", "zaa (heavy)"), ("твёрдое «з», кончик языка между зубами", "a heavy “th” as in “this”"), "الظُّهْرُ", ("полуденная молитва", "the noon prayer"), "u6_w_dhuhr"),
    "ع": ("عَيْنْ", ("айн", "ayn"), ("звонкий звук из середины горла, в русском его нет", "a voiced sound from the middle of the throat, not found in English"), "عِنَبٌ", ("виноград", "grapes"), "u5_w_grapes"),
    "غ": ("غَيْنْ", ("гайн", "ghayn"), ("звонкая пара к خ, похожа на картавое «р»", "like a French “r”"), "غُرْفَةٌ", ("комната", "room"), "u2_w_room"),
    "ف": ("فاءْ", ("фа", "faa"), ("«ф»", "“f”"), "فُنْدُقٌ", ("гостиница", "hotel"), "u13_w_hotel"),
    "ق": ("قافْ", ("коф", "qaaf"), ("глубокое «к» от самого корня языка", "a “k” made far back in the mouth"), "قَلَمٌ", ("ручка", "pen"), "u9_w_pen"),
    "ك": ("كافْ", ("кяф", "kaaf"), ("мягкое «к»", "“k”"), "كِتابٌ", ("книга", "book"), "u4_w_book"),
    "ل": ("لامْ", ("лям", "laam"), ("мягкое «л»", "“l” as in “light”"), "لَحْمٌ", ("мясо", "meat"), "u5_w_meat"),
    "م": ("ميمْ", ("мим", "meem"), ("«м»", "“m”"), "مَسْجِدٌ", ("мечеть", "mosque"), "u2_w_mosque"),
    "ن": ("نونْ", ("нун", "noon"), ("«н»", "“n”"), "نَظّارَةٌ", ("очки", "glasses"), "u2_w_glasses"),
    "ه": ("هاءْ", ("ха (лёгкое)", "haa (light)"), ("лёгкий выдох, как в английском home", "“h” as in “home”"), "هِوايَةٌ", ("увлечение", "hobby"), "u12_w_hobby"),
    "و": ("واوْ", ("вав", "waaw"), ("«w» губами, как в английском we, или долгое «у»", "“w”, or a long “oo”"), "والِدٌ", ("отец", "father"), "u2_w_father"),
    "ي": ("ياءْ", ("йа", "yaa"), ("«й» или долгое «и»", "“y”, or a long “ee”"), "يَقْرَأُ", ("читает", "he reads"), "u2_w_reads"),
}


def forms(c):
    """Alone, at the start, in the middle, at the end."""
    return [c, c, "ـ" + c, "ـ" + c] if c in NOJOIN else [c, c + "ـ", "ـ" + c + "ـ", "ـ" + c]


def card(c):
    name, nm, snd, w, m, img = A[c]
    return {"l": c, "say": name, "name": {"ar": name, **tr(*nm)}, "snd": tr(*snd), "forms": forms(c),
            "word": {"ar": w, "m": tr(*m), "img": img}}


def rot(right, others, k):
    """The right option at place k among the others (the app does not shuffle)."""
    o = list(others)
    k %= len(o) + 1
    return o[:k] + [right] + o[k:], k


def find(c, others, k):
    name, nm = A[c][0], A[c][1]
    opts, a = rot(c, others, k)
    return {"ql": T(f"أَيْنَ حَرْفُ: {name}؟", f"Где буква «{nm[0]}»?", f"Which one is “{nm[1]}”?"), "say": name,
            "opts": [{"ar": x} for x in opts], "a": a}


WHERE = {"first": T("ما الحَرْفُ الأَوَّلُ؟", "Какая буква стоит первой?", "Which letter comes first?"),
         "last": T("ما الحَرْفُ الأَخيرُ؟", "Какая буква стоит последней?", "Which letter comes last?"),
         "mid": T("ما الحَرْفُ الثّاني؟", "Какая буква стоит второй?", "Which letter comes second?")}


def inword(word, where, right, others, k):
    opts, a = rot(right, others, k)
    return {"q": word, "ql": WHERE[where], "opts": [{"ar": x} for x in opts], "a": a}


HOWREAD = T("كَيْفَ نَقْرَأُ؟", "Как это читается?", "How do you read this?")


def sound(ar, right, others, k):
    """Read the syllable: options are (ru, en) readings."""
    opts, a = rot(right, others, k)
    return {"q": ar, "ql": HOWREAD, "opts": [{"l": tr(*x)} for x in opts], "a": a}


def pickar(right_rd, right, others, k):
    """Find the written form of a reading."""
    opts, a = rot(right, others, k)
    ru, en = right_rd
    return {"ql": T("أَيْنَ الكِتابَةُ الصَّحيحَةُ؟" + f" ({en})", f"Где написано «{ru}»?", f"Which one says “{en}”?"), "opts": [{"ar": x} for x in opts], "a": a}


def abc(part, title, **kw):
    return step("abc", title, part=part, **kw)


def note(h, p, *x):
    """x: (Arabic, ru reading, en reading)"""
    return {"h": h, "p": p, "x": [{"ar": a, "rd": tr(r, e)} for a, r, e in x]}


def group(letters, quiz):
    dash = " – ".join(letters)
    return abc("letters", T(f"الحُروفُ: {dash}", "Рассмотрите буквы, затем выполните задание.", "Look at the letters, then do the task."),
               letters=[card(c) for c in letters], quiz=quiz)


def read(items):
    return [{"ar": a, "sy": s, "rd": tr(r, e), **({"m": tr(mr, me)} if mr else {})} for a, s, r, e, mr, me in items]


STEPS = [
    abc("table", T("الحُروفُ العَرَبِيَّةُ", "28 букв. Нажмите на букву, чтобы рассмотреть её.", "28 letters. Tap a letter to look at it closely."),
        letters=[card(c) for c in A]),

    abc("how", T("كَيْفَ نَقْرَأُ العَرَبِيَّةَ؟", "Как устроено арабское письмо", "How Arabic writing works"), notes=[
        note(T("مِنَ اليَمينِ إِلى اليَسارِ", "Справа налево", "From right to left"),
             T("نَقْرَأُ وَنَكْتُبُ مِنَ اليَمينِ. لا توجَدُ حُروفٌ كَبيرَةٌ.", "Читаем и пишем справа налево. Больших букв нет: имена и начало предложения пишутся так же.",
               "We read and write from right to left. There are no capital letters: names and the start of a sentence look the same."), ("بابٌ", "баабун", "baabun")),
        note(T("الحُروفُ تَتَّصِلُ", "Буквы соединяются", "Letters join up"),
             T("لِلْحَرْفِ شَكْلٌ في أَوَّلِ الكَلِمَةِ وَوَسَطِها وَآخِرِها.", "Буквы в слове пишутся слитно, поэтому форма немного меняется: в начале, в середине и в конце слова. Точки остаются на месте.",
               "Letters in a word are joined, so the shape changes a little at the start, in the middle and at the end. The dots stay."), ("بَيْتٌ", "байтун", "baytun"), ("كِتابٌ", "китаабун", "kitaabun")),
        note(T("سِتَّةُ حُروفٍ لا تَتَّصِلُ بِما بَعْدَها", "Шесть букв не соединяются со следующей", "Six letters never join the next one"),
             T("ا د ذ ر ز و", "После букв ا د ذ ر ز و слово как будто прерывается. Это одно слово, а не два.", "After ا د ذ ر ز و the word seems to break. It is still one word, not two."),
             ("وَرْدٌ", "вардун", "wardun"), ("دارٌ", "даарун", "daarun")),
        note(T("الحَرَكاتُ", "Огласовки", "Vowel marks"),
             T("العَلاماتُ فَوْقَ الحَرْفِ وَتَحْتَهُ.", "Буквы передают согласные и долгие гласные. Краткие гласные показывают значки над буквой и под ней. В этом курсе они стоят везде.",
               "Letters stand for consonants and long vowels. Short vowels are marks above and below the letter. In this course they are always shown."), ("بَ", "ба", "ba"), ("بِ", "би", "bi"), ("بُ", "бу", "bu")),
    ], quiz=[
        {"ql": T("مِنْ أَيْنَ نَبْدَأُ القِراءَةَ؟", "С какой стороны начинается слово?", "On which side does a word begin?"), "opts": [{"l": T("مِنَ اليَسارِ", "слева", "on the left")}, {"l": T("مِنَ اليَمينِ", "справа", "on the right")}], "a": 1},
        inword("بَيْتٌ", "first", "ب", "تي", 2),
        {"ql": T("أَيُّ حَرْفٍ لا يَتَّصِلُ بِما بَعْدَهُ؟", "Какая буква не соединяется со следующей?", "Which letter does not join the next one?"), "opts": [{"ar": x} for x in "بدسك"], "a": 1},
    ]),

    group("ابتث", [find("ت", "بثا", 1), find("ب", "تثا", 0), find("ث", "تبا", 2), find("ا", "بتث", 3),
                   inword("بابٌ", "first", "ب", "تث", 1), inword("بَيْتٌ", "last", "ت", "بث", 2), inword("كِتابٌ", "mid", "ت", "بث", 0)]),
    group("جحخ", [find("ح", "جخ", 1), find("خ", "حج", 2), find("ج", "خح", 0),
                  inword("خُبْزٌ", "first", "خ", "جح", 1), inword("لَحْمٌ", "mid", "ح", "جخ", 0), inword("شَجَرَةٌ", "mid", "ج", "حخ", 2)]),
    group("دذرز", [find("ر", "دزذ", 2), find("ذ", "درز", 1), find("د", "ذرز", 0), find("ز", "رذد", 3),
                   inword("دَفْتَرٌ", "first", "د", "رذ", 1), inword("زَوْجٌ", "first", "ز", "رذ", 2), inword("تَمْرٌ", "last", "ر", "زد", 0)]),
    group("سشصض", [find("ش", "سضص", 0), find("ص", "ضسش", 2), find("س", "شصض", 1), find("ض", "صشس", 3),
                   inword("سَيّارَةٌ", "first", "س", "شص", 2), inword("مَسْجِدٌ", "mid", "س", "صش", 0), inword("صورَةٌ", "first", "ص", "ضس", 1)]),
    group("طظعغ", [find("ع", "غطظ", 1), find("ط", "ظعغ", 0), find("غ", "عظط", 3), find("ظ", "طغع", 2),
                   inword("غُرْفَةٌ", "first", "غ", "عظ", 2), inword("ضابِطٌ", "last", "ط", "ظع", 1), inword("نَعَمْ", "mid", "ع", "غف", 0)]),
    group("فقكل", [find("ق", "فكل", 2), find("ل", "كفق", 0), find("ف", "قلك", 1), find("ك", "لقف", 3),
                   inword("قَلَمٌ", "first", "ق", "فك", 1), inword("كِتابٌ", "first", "ك", "لق", 0), inword("قَلَمٌ", "mid", "ل", "كف", 2)]),
    group("منه", [find("ن", "مه", 0), find("ه", "نم", 1), find("م", "هن", 2),
                  inword("مَسْجِدٌ", "first", "م", "نه", 1), inword("عِنَبٌ", "mid", "ن", "بت", 2), inword("نَهْرٌ", "mid", "ه", "من", 0)]),
    abc("letters", T("الحُروفُ: و – ي، وَأَشْكالٌ أُخْرى", "Две последние буквы и знаки, которых нет в таблице.", "The last two letters, and signs that are not in the table."),
        letters=[card("و"), card("ي")], notes=[
            note(T("الهَمْزَةُ: ء", "Хамза: ء", "Hamza: ء"), T("أ إ ؤ ئ ء", "Короткая остановка голоса, как в «не-а». Пишется отдельно или на подставке: أ إ ؤ ئ ء. Если хамза снизу (إ), после неё звучит «и».",
                 "A short stop of the voice, as in “uh-oh”. It stands alone or on a carrier: أ إ ؤ ئ ء. When it is below (إ), the vowel after it is “i”."), ("أَخٌ", "ахун", "akhun"), ("إِلى", "илаа", "ilaa")),
            note(T("المَدَّةُ: آ", "Мадда: آ", "Madda: آ"), T("آ = أَا", "Хамза и долгое «а» вместе.", "A hamza and a long “aa” together."), ("الآنَ", "аль-аана", "al-aana")),
            note(T("التّاءُ المَرْبوطَةُ: ة", "Та марбута: ة", "Taa marbuta: ة"), T("في آخِرِ الكَلِمَةِ", "Стоит только в конце слова, чаще женского рода. Читается «т», а при остановке как лёгкое «х».",
                 "Found only at the end of a word, mostly a feminine one. Read “t”, or a light “h” when you stop on it."), ("شَجَرَةٌ", "шаджаратун", "shajaratun")),
            note(T("الأَلِفُ المَقْصورَةُ: ى", "Алиф максура: ى", "Alif maqsura: ى"), T("في آخِرِ الكَلِمَةِ", "Похожа на ي без точек, но читается как долгое «а». Стоит только в конце слова.",
                 "Looks like ي without dots but is read as a long “aa”. Found only at the end of a word."), ("عَلى", "алаа", "alaa")),
        ], quiz=[find("و", "رزي", 1), find("ي", "بنو", 2), inword("وَرْدٌ", "first", "و", "رف", 0), inword("بَيْتٌ", "mid", "ي", "بن", 1), inword("غُرْفَةٌ", "last", "ة", "هت", 2), inword("عَلى", "last", "ى", "ية", 0)]),

    abc("marks", T("الفَتْحَةُ وَالكَسْرَةُ وَالضَّمَّةُ", "Краткие гласные: а, и, у", "Short vowels: a, i, u"), notes=[
        note(T("الفَتْحَةُ: ـَ", "Фатха: ـَ", "Fatha: ـَ"), T("فَوْقَ الحَرْفِ", "Чёрточка над буквой. Краткое «а».", "A stroke above the letter. A short “a”."), ("بَ", "ба", "ba"), ("تَ", "та", "ta"), ("سَ", "са", "sa")),
        note(T("الكَسْرَةُ: ـِ", "Касра: ـِ", "Kasra: ـِ"), T("تَحْتَ الحَرْفِ", "Чёрточка под буквой. Краткое «и».", "A stroke below the letter. A short “i”."), ("بِ", "би", "bi"), ("تِ", "ти", "ti"), ("سِ", "си", "si")),
        note(T("الضَّمَّةُ: ـُ", "Дамма: ـُ", "Damma: ـُ"), T("فَوْقَ الحَرْفِ", "Маленькая و над буквой. Краткое «у».", "A small و above the letter. A short “u”."), ("بُ", "бу", "bu"), ("تُ", "ту", "tu"), ("سُ", "су", "su")),
    ], quiz=[sound("مِ", ("ми", "mi"), [("ма", "ma"), ("му", "mu")], 1), sound("كُ", ("ку", "ku"), [("ка", "ka"), ("ки", "ki")], 2), sound("نَ", ("на", "na"), [("ни", "ni"), ("ну", "nu")], 0),
             pickar(("ли", "li"), "لِ", ["لَ", "لُ"], 2), pickar(("ра", "ra"), "رَ", ["رُ", "رِ"], 1), pickar(("ду", "du"), "دُ", ["دِ", "دَ"], 0)]),
    abc("marks", T("حُروفُ المَدِّ: ا و ي", "Долгие гласные: аа, уу, ии", "Long vowels: aa, oo, ee"), notes=[
        note(T("ـَ + ا", "Фатха и ا", "Fatha and ا"), T("با", "Долгое «а». Тяните вдвое дольше краткого.", "A long “aa”. Hold it twice as long as the short one."), ("بَا", "баа", "baa"), ("مَا", "маа", "maa")),
        note(T("ـُ + و", "Дамма и و", "Damma and و"), T("بو", "Долгое «у».", "A long “oo”."), ("بُو", "буу", "boo"), ("نُو", "нуу", "noo")),
        note(T("ـِ + ي", "Касра и ي", "Kasra and ي"), T("بي", "Долгое «и».", "A long “ee”."), ("بِي", "бии", "bee"), ("فِي", "фии", "fee")),
    ], quiz=[sound("لَا", ("лаа", "laa"), [("ла", "la"), ("луу", "loo")], 1), sound("سُو", ("суу", "soo"), [("су", "su"), ("сии", "see")], 0), sound("دِي", ("дии", "dee"), [("ди", "di"), ("даа", "daa")], 2),
             pickar(("наа", "naa"), "نَا", ["نَ", "نُو"], 1), pickar(("ки (кратко)", "ki (short)"), "كِ", ["كِي", "كَا"], 2)]),
    abc("marks", T("السُّكونُ وَالشَّدَّةُ", "Сукун и шадда", "Sukun and shadda"), notes=[
        note(T("السُّكونُ: ـْ", "Сукун: ـْ", "Sukun: ـْ"), T("لا حَرَكَةَ", "Кружок над буквой: после неё нет гласной.", "A small circle above the letter: no vowel after it."), ("مِنْ", "мин", "min"), ("هَلْ", "халь", "hal")),
        note(T("الشَّدَّةُ: ـّ", "Шадда: ـّ", "Shadda: ـّ"), T("حَرْفانِ", "Буква звучит удвоенно: первая без гласной, вторая с гласной.", "The letter is doubled: the first without a vowel, the second with one."), ("أُمٌّ", "уммун", "ummun"), ("جَدٌّ", "джаддун", "jaddun")),
        note(T("ـَيْ وَـَوْ", "Сочетания «ай» и «ау»", "“ay” and “aw”"), T("بَيْ – بَوْ", "Фатха и ي с сукуном читаются «ай», фатха и و с сукуном читаются «ау».", "Fatha and ي with sukun read “ay”; fatha and و with sukun read “aw”."), ("بَيْتٌ", "байтун", "baytun"), ("ثَوْبٌ", "саубун", "thawbun")),
    ], quiz=[sound("كَمْ", ("кам", "kam"), [("кама", "kama"), ("камма", "kamma")], 0), sound("رَبِّ", ("рабби", "rabbi"), [("раби", "rabi"), ("раб", "rab")], 1), sound("لَيْ", ("лай", "lay"), [("лии", "lee"), ("ла", "la")], 2),
             pickar(("сакка", "sakka"), "سَكَّ", ["سَكَ", "سَكْ"], 1), pickar(("хум", "hum"), "هُمْ", ["هُمَ", "هُمَّ"], 2)]),
    abc("marks", T("التَّنْوينُ وَأَداةُ التَّعْريفِ", "Танвин и артикль الـ", "Tanween and the article الـ"), notes=[
        note(T("التَّنْوينُ: ـٌ ـٍ ـً", "Танвин: ـٌ ـٍ ـً", "Tanween: ـٌ ـٍ ـً"), T("ـُنْ ـِنْ ـَنْ", "Двойной значок в конце слова: к гласной добавляется «н»: «ун», «ин», «ан». С «ан» обычно пишется ещё алиф, он не читается.",
             "A double mark at the end of a word adds an “n”: “un”, “in”, “an”. With “an” there is usually an extra alif, which is not read."), ("كِتابٌ", "китаабун", "kitaabun"), ("كِتابٍ", "китаабин", "kitaabin"), ("كِتابًا", "китаабан", "kitaaban")),
        note(T("الوَقْفُ", "Остановка", "Stopping"), T("نَقِفُ بِالسُّكونِ", "Когда слово последнее в речи, «ун», «ин» и краткая гласная в конце не произносятся: пишем كِتابٌ, говорим «китааб».",
             "When a word is the last one you say, final “un”, “in” and short vowels are dropped: we write كِتابٌ and say “kitaab”.")),
        note(T("الـ القَمَرِيَّةُ", "Артикль «аль»", "The article “al”"), T("القَمَرُ", "Делает слово определённым, как английское the. Перед половиной букв «ль» слышится.", "Makes a word definite, like “the”. Before half of the letters the “l” is heard."), ("القَلَمُ", "аль-каляму", "al-qalamu"), ("البابُ", "аль-баабу", "al-baabu")),
        note(T("الـ الشَّمْسِيَّةُ", "Артикль перед «солнечными» буквами", "The article before “sun” letters"), T("ت ث د ذ ر ز س ش ص ض ط ظ ل ن", "Перед буквами ت ث د ذ ر ز س ش ص ض ط ظ ل ن звук «ль» пропадает, а сама буква удваивается: на ней стоит шадда.",
             "Before ت ث د ذ ر ز س ش ص ض ط ظ ل ن the “l” is not heard and the letter itself is doubled: it has a shadda."), ("الشَّمْسُ", "аш-шамсу", "ash-shamsu"), ("النّورُ", "ан-нууру", "an-nooru")),
    ], quiz=[sound("بَيْتٍ", ("байтин", "baytin"), [("байтун", "baytun"), ("байти", "bayti")], 1), sound("أَخًا", ("ахан", "akhan"), [("ахаа", "akhaa"), ("ахун", "akhun")], 0),
             sound("السَّمَكُ", ("ас-самаку", "as-samaku"), [("аль-самаку", "al-samaku"), ("самакун", "samakun")], 2), sound("القَمَرُ", ("аль-камару", "al-qamaru"), [("ак-камару", "aq-qamaru"), ("камарун", "qamarun")], 1)]),

    abc("read", T("اِقْرَأْ المَقاطِعَ", "Читаем по слогам: прочитайте вслух, потом проверьте себя.", "Read the syllables aloud, then check yourself."), reads=read([
        ("بَابَا", "بَا – بَا", "баа-баа", "baa-baa", "", ""), ("نُورِي", "نُو – رِي", "нуу-рии", "noo-ree", "", ""), ("كَتَبَ", "كَ – تَ – بَ", "ка-та-ба", "ka-ta-ba", "он написал", "he wrote"),
        ("سَمِعَ", "سَ – مِ – عَ", "са-ми-‘а", "sa-mi-‘a", "он услышал", "he heard"), ("مَنْ", "مَنْ", "ман", "man", "кто", "who"), ("هَلْ", "هَلْ", "халь", "hal", "вопросительное слово", "question word"), ("فِي", "فِي", "фии", "fee", "в", "in"),
    ])),
    abc("read", T("اِقْرَأْ الكَلِماتِ", "Первые слова: прочитайте вслух, потом проверьте себя.", "First words: read them aloud, then check yourself."), reads=read([
        ("أَنا", "أَ – نَا", "анаа", "anaa", "я", "I"), ("أَنْتَ", "أَنْ – تَ", "анта", "anta", "ты (мужчине)", "you (to a man)"), ("أَنْتِ", "أَنْ – تِ", "анти", "anti", "ты (женщине)", "you (to a woman)"),
        ("هُوَ", "هُ – وَ", "хува", "huwa", "он", "he"), ("هِيَ", "هِ – يَ", "хия", "hiya", "она", "she"), ("أَخٌ", "أَ – خٌ", "ахун", "akhun", "брат", "brother"),
        ("كِتابٌ", "كِ – تَا – بٌ", "китаабун", "kitaabun", "книга", "a book"), ("بَيْتٌ", "بَيْ – تٌ", "байтун", "baytun", "дом", "a house"), 
    ])),
    abc("read", T("اِقْرَأْ الجُمَلَ", "Первые фразы: они встретятся в уроке 1.", "First phrases: you will meet them in lesson 1."), reads=read([
        ("السَّلامُ عَلَيْكُمْ.", "اَلسَّلَامُ عَلَيْكُمْ", "ас-салааму ‘алейкум", "as-salaamu ‘alaykum", "Мир вам!", "Peace be upon you."),
        ("وَعَلَيْكُمُ السَّلامُ.", "وَعَلَيْكُمُ السَّلَامُ", "ва-‘алейкуму-с-салаам", "wa-‘alaykumu-s-salaam", "И вам мир!", "And upon you be peace."),
        ("ما اسْمُكَ؟", "مَا اسْمُكَ", "ма-смук(а)?", "ma-smuk(a)?", "Как тебя зовут?", "What's your name?"),
        ("كَيْفَ حالُكَ؟", "كَيْفَ حَالُكَ", "кайфа хаалюк(а)?", "kayfa haaluk(a)?", "Как дела?", "How are you?"),
    ])),

    abc("check", T("اِخْتَبِرْ نَفْسَكَ", "Проверьте себя: буквы, огласовки и чтение.", "Check yourself: letters, vowel marks and reading."), quiz=[
        find("ج", "حخع", 2), find("ص", "طضس", 1), find("ق", "فغو", 3), find("ن", "بتي", 0), find("ذ", "دزر", 2), find("ع", "غحه", 1),
        inword("شَمْسٌ", "first", "ش", "سص", 0), inword("طِفْلٌ", "mid", "ف", "قغ", 2), inword("قَهْوَةٌ", "mid", "ه", "مع", 1),
        sound("بِنْتٌ", ("бинтун", "bintun"), [("банатун", "banatun"), ("бинтин", "bintin")], 1), sound("رَسُولٌ", ("расуулун", "rasoolun"), [("расулун", "rasulun"), ("рассулун", "rassulun")], 0),
        sound("سُكَّرٌ", ("суккарун", "sukkarun"), [("сукарун", "sukarun"), ("саккарун", "sakkarun")], 2), sound("النَّهْرُ", ("ан-нахру", "an-nahru"), [("аль-нахру", "al-nahru"), ("нахрун", "nahrun")], 1),
        pickar(("китааб", "kitaab"), "كِتَاب", ["كَاتِب", "كُتُب"], 0),
    ]),
]

L0 = lesson(0, "alphabet", T("الحُروفُ وَالقِراءَةُ", "Алфавит: буквы и чтение", "The alphabet: letters and reading"), [], STEPS)
