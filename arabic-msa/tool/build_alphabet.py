"""Builds A1 Unit 0, Lesson 1: the Arabic alphabet (all 28 letters).

Run from the app folder:  python3 tool/build_alphabet.py
Writes assets/content/a1/unit-00/unit.json and lesson-01.json.
Every Arabic string is fully vowelled; "tl" holds Latin (en) and Cyrillic (ru)
transliteration. Audio ids are placeholders until recordings exist.
"""
import json, os

def L(en, ru, ar=None):
    d = {"en": en, "ru": ru}
    if ar: d["ar"] = ar
    return d

def item(ar, tle, tlr, en, ru, audio=None):
    d = {"ar": ar, "tl": {"en": tle, "ru": tlr}, "en": en, "ru": ru}
    if audio: d["audioId"] = audio
    return d

# letter, Arabic name, Latin name, Cyrillic name, sound (en), sound (ru)
LETTERS = [
 ("ا", "أَلِف", "alif", "алиф", "ā (long a); also a seat for hamza", "долгое а; также опора для хамзы"),
 ("ب", "بَاء", "bāʾ", "ба", "b, as in “book”", "б"),
 ("ت", "تَاء", "tāʾ", "та", "t", "т"),
 ("ث", "ثَاء", "thāʾ", "са", "th, as in “think”", "межзубный с, как англ. th в think"),
 ("ج", "جِيم", "jīm", "джим", "j, as in “jam”", "дж"),
 ("ح", "حَاء", "ḥāʾ", "ха", "ḥ: a strong breathy h from the throat", "гортанное х: сильный выдох без хрипа"),
 ("خ", "خَاء", "khāʾ", "ха", "kh, like “ch” in Scottish “loch”", "х, как в слове «хлеб»"),
 ("د", "دَال", "dāl", "даль", "d", "д"),
 ("ذ", "ذَال", "dhāl", "заль", "th, as in “this”", "межзубный з, как англ. th в this"),
 ("ر", "رَاء", "rāʾ", "ра", "r, rolled", "р"),
 ("ز", "زَاي", "zāy", "зай", "z", "з"),
 ("س", "سِين", "sīn", "син", "s", "с"),
 ("ش", "شِين", "shīn", "шин", "sh", "ш"),
 ("ص", "صَاد", "ṣād", "сад", "ṣ: a heavy (emphatic) s", "твёрдое («тяжёлое») с"),
 ("ض", "ضَاد", "ḍād", "дад", "ḍ: a heavy (emphatic) d", "твёрдое д"),
 ("ط", "طَاء", "ṭāʾ", "та", "ṭ: a heavy (emphatic) t", "твёрдое т"),
 ("ظ", "ظَاء", "ẓāʾ", "за", "ẓ: a heavy “th” as in “this”", "твёрдый межзубный з"),
 ("ع", "عَيْن", "ʿayn", "ʿайн", "ʿ: a voiced sound squeezed in the throat (no English match)", "ʿ: звонкий звук из гортани (в русском нет)"),
 ("غ", "غَيْن", "ghayn", "гайн", "gh, like a French r", "гортанное г, как французское r"),
 ("ف", "فَاء", "fāʾ", "фа", "f", "ф"),
 ("ق", "قَاف", "qāf", "каф", "q: a deep k from the back of the throat", "глубокое к из глубины горла"),
 ("ك", "كَاف", "kāf", "каф", "k", "к"),
 ("ل", "لَام", "lām", "лям", "l", "ль"),
 ("م", "مِيم", "mīm", "мим", "m", "м"),
 ("ن", "نُون", "nūn", "нун", "n", "н"),
 ("ه", "هَاء", "hāʾ", "ха", "h, as in “house”", "лёгкое х, как англ. h в house"),
 ("و", "وَاو", "wāw", "вав", "w; also long ū", "в (как англ. w); также долгое у"),
 ("ي", "يَاء", "yāʾ", "йа", "y; also long ī", "й; также долгое и"),
]

letters = [item(f"{l}   {name}", tle, tlr, en, ru, audio=f"a1-u00-l01-letter-{i+1:02d}")
           for i, (l, name, tle, tlr, en, ru) in enumerate(LETTERS)]
letters.append(item("ء   هَمْزَة", "hamza", "хамза", "ʾ: a short catch in the throat (glottal stop); sits on ا و ي or alone",
                    "ʾ: короткая смычка в горле; пишется над ا و ي или отдельно", audio="a1-u00-l01-letter-29"))

words = [
 item("بَاب", "bāb", "баб", "door", "дверь"),
 item("بَيْت", "bayt", "бейт", "house", "дом"),
 item("كِتَاب", "kitāb", "китаб", "book", "книга"),
 item("قَلَم", "qalam", "калам", "pen", "ручка"),
 item("وَلَد", "walad", "валяд", "boy", "мальчик"),
 item("بِنْت", "bint", "бинт", "girl", "девочка"),
 item("شَمْس", "shams", "шамс", "sun", "солнце"),
 item("قَمَر", "qamar", "камар", "moon", "луна"),
 item("وَرْد", "ward", "вард", "roses", "розы"),
 item("سُكَّر", "sukkar", "суккар", "sugar", "сахар"),
]

lesson = {
 "id": "a1-u00-l01", "level": "A1", "unit": 0, "lesson": 1,
 "title": L("The Arabic alphabet", "Арабский алфавит", "الحُرُوفُ العَرَبِيَّةُ"),
 "grammarFocus": [],
 "estimatedMinutes": 60, "published": True,
 "sections": [
  {"type": "warmup", "title": L("Warm-up", "Разминка", "تمهيد"),
   "prompts": [
     L("Arabic is written from right to left. Which other languages do you know that are written this way?",
       "Арабский пишут справа налево. Какие ещё языки так пишут?"),
     L("Look at the word كِتَاب (book). How many letters can you count?",
       "Посмотрите на слово كِتَاب (книга). Сколько букв вы видите?")],
   "liveNote": L("Tutor: 3 minutes. Show the word كِتَاب, point out that it is read from the right, and that the small marks are vowels.",
                 "Преподаватель: 3 минуты. Покажите слово كِتَاب: читаем справа, маленькие значки — гласные.")},

  {"type": "vocabulary", "label": L("Alphabet", "Алфавит", "الأبجدية"), "title": L("The 28 letters", "28 букв", "الحروف"),
   "items": letters,
   "use": {"live": L("Go through the letters with your tutor: say each name and sound aloud.",
                     "Пройдите буквы с преподавателем: произносите название и звук каждой."),
           "selfStudy": L("Read each letter's name and sound aloud. Then practise with “Memorize words”.",
                          "Произнесите название и звук каждой буквы. Затем потренируйтесь в «Учить слова».")}},

  {"type": "grammar", "title": L("How Arabic writing works", "Как устроено арабское письмо", "الكتابة"),
   "points": [
    {"heading": L("Right to left, consonants first", "Справа налево, сначала согласные"),
     "explanation": L("Arabic has 28 letters and is written from right to left. The letters are consonants and long vowels (ا و ي). Short vowels are small marks above or below a letter, called harakat. Books for adults usually leave them out; this course shows them, and you can switch them off with “Vowel marks”.",
                      "В арабском 28 букв, пишут справа налево. Буквы обозначают согласные и долгие гласные (ا و ي). Краткие гласные — это маленькие значки над или под буквой (огласовки, харакат). Во взрослых книгах их обычно не пишут; в этом курсе они есть, и их можно выключить кнопкой «Огласовки»."),
     "examples": [item("كِتَاب", "kitāb", "китаб", "book: read from the right, k-i-t-ā-b", "книга: читаем справа, к-и-т-а-б")]},
    {"heading": L("Letters join, and change shape", "Буквы соединяются и меняют форму"),
     "explanation": L("Inside a word most letters join to the letter after them, so each letter has up to four shapes: on its own, at the end, in the middle and at the start of a word. The core of the letter stays the same; the joining strokes change.",
                      "Внутри слова большинство букв соединяются со следующей, поэтому у буквы до четырёх форм: отдельная, в конце, в середине и в начале слова. Основа буквы остаётся, меняются соединительные штрихи."),
     "table": [[L("Isolated", "Отдельно", "منفصلة"), L("Start", "В начале", "في الأول"), L("Middle", "В середине", "في الوسط"), L("End", "В конце", "في الآخر")],
               ["ب", "بـ", "ـبـ", "ـب"],
               ["ج", "جـ", "ـجـ", "ـج"],
               ["ع", "عـ", "ـعـ", "ـع"],
               ["ه", "هـ", "ـهـ", "ـه"],
               ["ي", "يـ", "ـيـ", "ـي"]],
     "examples": [item("بَيْت", "bayt", "бейт", "house: ب at the start, ي in the middle, ت at the end", "дом: ب в начале, ي в середине, ت в конце")]},
    {"heading": L("Six letters never join forward", "Шесть букв не соединяются вперёд"),
     "explanation": L("ا د ذ ر ز و join to the letter before them, but never to the letter after them. After one of these six, the next letter starts fresh, as if at the beginning of a word.",
                      "ا د ذ ر ز و соединяются с предыдущей буквой, но никогда со следующей. После них следующая буква пишется как в начале слова."),
     "examples": [item("وَرْد", "ward", "вард", "roses: none of the three letters join", "розы: ни одна из трёх букв не соединяется"),
                  item("دَار", "dār", "дар", "home: د and ا do not join forward", "дом: د и ا не соединяются вперёд")]},
    {"heading": L("Short vowels and other marks", "Краткие гласные и другие значки"),
     "explanation": L("Three short vowels, plus marks for “no vowel”, a doubled letter and the -n endings.",
                      "Три краткие гласные и значки для «нет гласной», удвоения и окончаний на -н."),
     "table": [[L("Mark", "Значок", "العلامة"), L("Name", "Название", "الاسم"), L("Sound", "Звук", "الصوت"), L("Example", "Пример", "مثال"), L("Read as", "Читается", "النطق")],
               ["بَ", L("fatḥa", "фатха", "فَتْحَة"), L("a", "а", "a"), "بَ", L("ba", "ба", "ba")],
               ["بِ", L("kasra", "касра", "كَسْرَة"), L("i", "и", "i"), "بِ", L("bi", "би", "bi")],
               ["بُ", L("ḍamma", "дамма", "ضَمَّة"), L("u", "у", "u"), "بُ", L("bu", "бу", "bu")],
               ["بْ", L("sukūn", "сукун", "سُكُون"), L("no vowel", "нет гласной", "—"), "قَلْب", L("qalb", "кальб", "qalb")],
               ["بّ", L("shadda", "шадда", "شَدَّة"), L("doubled", "удвоение", "—"), "سُكَّر", L("sukkar", "суккар", "sukkar")],
               ["بٌ  بً  بٍ", L("tanwīn", "танвин", "تَنْوِين"), L("-un · -an · -in", "-ун · -ан · -ин", "un · an · in"), "كِتَابٌ", L("kitābun", "китабун", "kitābun")]],
     "examples": [item("بَا", "bā", "ба̄", "long a: fatḥa + ا", "долгое а: фатха + ا"),
                  item("بُو", "bū", "бӯ", "long u: ḍamma + و", "долгое у: дамма + و"),
                  item("بِي", "bī", "бӣ", "long i: kasra + ي", "долгое и: касра + ي")]},
   ]},

  {"type": "listening", "title": L("Listen to the sounds", "Послушайте звуки", "استماع"),
   "items": [
     {"title": L("All 28 letters, one by one", "Все 28 букв по порядку", "الحروف كلها"), "audioId": "a1-u00-l01-l1", "audioUrl": ""},
     {"title": L("Similar sounds: ح / ه · س / ص · ك / ق · ت / ط · د / ض", "Похожие звуки: ح / ه · س / ص · ك / ق · ت / ط · د / ض",
                 "أصوات متشابهة"), "audioId": "a1-u00-l01-l2", "audioUrl": ""}],
   "use": {"live": L("Tutor: say each pair and let the student point to the letter they hear.",
                     "Преподаватель: произносите пары, ученик показывает букву, которую слышит."),
           "selfStudy": L("Recordings are coming soon. Until then, practise the pairs with the letter list above.",
                          "Записи скоро появятся. Пока потренируйте пары по списку букв выше.")}},

  {"type": "vocabulary", "title": L("First words to read", "Первые слова для чтения", "كلمات للقراءة"),
   "items": words,
   "use": {"live": L("Read each word letter by letter with your tutor, then as a whole.",
                     "Прочитайте каждое слово по буквам с преподавателем, затем целиком."),
           "selfStudy": L("Cover the transliteration and try to read each word yourself first.",
                          "Закройте транслитерацию и попробуйте прочитать каждое слово сами.")}},

  {"type": "quiz", "title": L("Check yourself", "Проверьте себя", "اختبار"),
   "items": [
     {"kind": "mcq", "question": L("Which letter is shīn (sh)?", "Какая буква — шин (ш)?"), "options": ["س", "ش", "ص"], "answer": 1},
     {"kind": "mcq", "question": L("Which letter is the heavy (emphatic) s?", "Какая буква — твёрдое с?"), "options": ["س", "ث", "ص"], "answer": 2},
     {"kind": "mcq", "question": L("Which letter never joins to the letter after it?", "Какая буква не соединяется со следующей?"), "options": ["ب", "د", "م"], "answer": 1},
     {"kind": "mcq", "question": L("Which one is read “bu”?", "Что читается «бу»?"), "options": ["بَ", "بِ", "بُ"], "answer": 2},
     {"kind": "mcq", "question": L("Which mark doubles a letter?", "Какой значок удваивает букву?"), "options": ["بْ", "بّ", "بٌ"], "answer": 1},
     {"kind": "mcq", "question": L("Which word means “moon”?", "Какое слово значит «луна»?"), "options": ["شَمْس", "قَمَر", "قَلَم"], "answer": 1},
     {"kind": "trueFalse", "statement": L("Arabic is written from left to right.", "Арабский пишут слева направо."), "answer": False},
     {"kind": "trueFalse", "statement": L("Short vowels are small marks above or below a letter.", "Краткие гласные — маленькие значки над или под буквой."), "answer": True},
   ]},

  {"type": "writing", "title": L("Write", "Письмо", "كتابة"), "check": "selfCheck",
   "prompt": L("Copy these words by hand on paper, from right to left: بَاب · بَيْت · وَرْد · قَمَر. Then write them here with the letter buttons.",
               "Перепишите эти слова от руки на бумаге, справа налево: بَاب · بَيْت · وَرْد · قَمَر. Затем наберите их здесь кнопками с буквами."),
   "modelAnswer": "بَاب  بَيْت  وَرْد  قَمَر",
   "selfCheckList": [L("I wrote from right to left.", "Я писал(а) справа налево."),
                     L("ب and ي joined to the next letter.", "ب и ي соединились со следующей буквой."),
                     L("و ر د did not join to the next letter.", "و ر د не соединились со следующей буквой.")]},

  {"type": "homework", "title": L("Homework", "Домашнее задание", "واجب"),
   "task": L("Write the 28 letters in order, three times, saying each name aloud. Then find the letters that differ only in their dots (for example ب ت ث ن ي).",
             "Напишите 28 букв по порядку три раза, называя каждую вслух. Затем найдите буквы, которые отличаются только точками (например ب ت ث ن ي).",
             "اكتب الحروف الثمانية والعشرين بالترتيب ثلاث مرات.")},
 ]}

unit = {"id": "a1-u00", "level": "A1", "unit": 0,
        "title": L("The alphabet", "Алфавит", "الحُرُوف"),
        "summary": L("Start here: the 28 letters, how they join, and the vowel marks. Then go on to Unit 1.",
                     "Начните здесь: 28 букв, как они соединяются, и огласовки. Затем переходите к разделу 1."),
        "canDo": [L("I can name and recognise the 28 letters.", "Я знаю и узнаю 28 букв."),
                  L("I can read short words with vowel marks.", "Я читаю короткие слова с огласовками."),
                  L("I know which letters do not join forward.", "Я знаю, какие буквы не соединяются вперёд.")],
        "lessons": ["a1-u00-l01"]}

here = os.path.join(os.path.dirname(__file__), "..", "assets", "content", "a1", "unit-00")
os.makedirs(here, exist_ok=True)
json.dump(lesson, open(os.path.join(here, "lesson-01.json"), "w"), ensure_ascii=False, indent=1)
json.dump(unit, open(os.path.join(here, "unit.json"), "w"), ensure_ascii=False, indent=1)
print("wrote", here)
