"""All 4 books × 16 units: titles, which scanned part holds them, page ranges (when known).

Book 1 has the same 9-lesson layout in every unit (26 printed pages per unit), so lesson pages are
computed. Books 2-4 get lessons when their units are converted."""
from lib import T

# Units shown to the owner but not yet to students: python3 content-src/build.py leaves them out,
# DRAFTS=1 python3 content-src/build.py puts them in. Take a unit off the list when it is approved.
DRAFTS = {f"b{b}u{n:02d}" for b in (2, 3, 4) for n in range(1, 17)}

LEVELS = {
    1: T("مُبْتَدِئ", "Начальный", "Beginner"),
    2: T("مُتَوَسِّط", "Средний", "Intermediate"),
    3: T("مُتَقَدِّم", "Продвинутый", "Upper intermediate"),
    4: T("مُتَمَيِّز", "Высокий", "Advanced"),
}

TITLES = {
    1: [("التَّحِيَّةُ وَالتَّعارُفُ", "Приветствие и знакомство", "Greetings and introductions"),
        ("الأُسْرَةُ", "Семья", "Family"), ("السَّكَنُ", "Жильё", "Housing"),
        ("الحَياةُ اليَوْمِيَّةُ", "Повседневная жизнь", "Daily life"), ("الطَّعامُ وَالشَّرابُ", "Еда и напитки", "Food and drink"),
        ("الصَّلاةُ", "Молитва", "Prayer"), ("الدِّراسَةُ", "Учёба", "Study"), ("العَمَلُ", "Работа", "Work"),
        ("التَّسَوُّقُ", "Покупки", "Shopping"), ("الجَوُّ", "Погода", "Weather"),
        ("النّاسُ وَالأَماكِنُ", "Люди и места", "People and places"), ("الهِواياتُ", "Хобби", "Hobbies"),
        ("السَّفَرُ", "Путешествия", "Travel"), ("الحَجُّ وَالعُمْرَةُ", "Хадж и умра", "Hajj and Umrah"),
        ("الصِّحَّةُ", "Здоровье", "Health"), ("العُطْلَةُ", "Отпуск", "Holidays")],
    2: [("العِنايَةُ بِالصِّحَّةِ", "Забота о здоровье", "Health care"), ("التَّرْويحُ عَنِ النَّفْسِ", "Отдых", "Recreation"),
        ("الحَياةُ الزَّوْجِيَّةُ", "Семейная жизнь", "Married life"), ("الحَياةُ في المَدينَةِ", "Жизнь в городе", "City life"),
        ("العِلْمُ وَالتَّعَلُّمُ", "Наука и учёба", "Knowledge and learning"), ("المِهَنُ", "Профессии", "Professions"),
        ("اللُّغَةُ العَرَبِيَّةُ", "Арабский язык", "The Arabic language"), ("الجَوائِزُ", "Премии", "Prizes"),
        ("العالَمُ قَرْيَةٌ صَغيرَةٌ", "Мир — маленькая деревня", "The world is a small village"), ("الثَّقافَةُ", "Культура", "Culture"),
        ("الإِسْلامُ", "Ислам", "Islam"), ("الشَّبابُ", "Молодёжь", "Youth"), ("العالَمُ الإِسْلامِيُّ", "Исламский мир", "The Islamic world"),
        ("الأَمْنُ", "Безопасность", "Security"), ("التَّلَوُّثُ", "Загрязнение", "Pollution"), ("الطّاقَةُ", "Энергия", "Energy")],
    3: [("المُعْجِزَةُ الخالِدَةُ", "Вечное чудо", "The eternal miracle"), ("يَوْمٌ في حَياةِ ناشِئٍ", "День из жизни подростка", "A day in a teenager's life"),
        ("أَقَلِّيّاتُنا في العالَمِ", "Мусульманские меньшинства в мире", "Muslim minorities in the world"), ("السُّنَّةُ النَّبَوِيَّةُ", "Сунна Пророка", "The Prophet's Sunnah"),
        ("الأَطْفالُ وَالقِراءَةُ", "Дети и чтение", "Children and reading"), ("هِجْرَةُ العُقولِ", "Утечка мозгов", "Brain drain"),
        ("طابَ نَوْمُكُمْ", "Спокойной ночи (о сне)", "Sleep well"), ("نَوادِرُ وَطُرَفٌ", "Забавные истории", "Anecdotes and jokes"),
        ("المُساواةُ الحَقَّةُ", "Истинное равенство", "True equality"), ("الرِّفْقُ بِالحَيَوانِ", "Доброта к животным", "Kindness to animals"),
        ("الأَمْثالُ العَرَبِيَّةُ", "Арабские пословицы", "Arabic proverbs"), ("الخِلافاتُ الزَّوْجِيَّةُ", "Семейные ссоры", "Marital disputes"),
        ("العَلاقَةُ بَيْنَ الآباءِ وَالأَبْناءِ", "Родители и дети", "Parents and children"), ("الماءُ أَصْلُ الحَياةِ", "Вода — основа жизни", "Water, the source of life"),
        ("وَصِيَّةُ أَبٍ", "Наставление отца", "A father's advice"), ("مِنْ يَوْمِيّاتِ وَليدٍ", "Дневник новорождённого", "A newborn's diary")],
    4: [("مِنْ أَضْرارِ التَّدْخينِ", "О вреде курения", "The harm of smoking"), ("التَّرْويحُ عَنِ النَّفْسِ", "Отдых", "Recreation"),
        ("اخْتِيارُ الزَّوْجَةِ", "Выбор жены", "Choosing a wife"), ("مُدُنٌ مُقَدَّسَةٌ", "Святые города", "Holy cities"),
        ("المَدارِسُ وَالمَعاهِدُ العِلْمِيَّةُ", "Школы и институты", "Schools and academies"), ("كَيْفَ تَخْتارُ مِهْنَتَكَ؟", "Как выбрать профессию", "How to choose your profession"),
        ("بَيْنَ العَرَبِيَّةِ وَالقُرْآنِ", "Арабский язык и Коран", "Arabic and the Quran"), ("عُلَماءُ نالوا جائِزَةَ المَلِكِ فَيْصَل", "Лауреаты премии короля Фейсала", "Scholars who won the King Faisal Prize")]
       + [("العَوْلَمَةُ", "Глобализация", "Globalisation"), ("النَّظافَةُ", "Чистота", "Cleanliness"), ("الباحِثُ عَنِ الحَقيقَةِ", "Искатель истины", "The seeker of truth"), ("طَبَقاتُ الأَصْدِقاءِ", "Какими бывают друзья", "Kinds of friends"), ("آثارُ الثَّقافَةِ الإِسْلامِيَّةِ", "Влияние исламской культуры", "The influence of Islamic culture"), ("مَفْهومُ الأَمْنِ", "Что такое безопасность", "What security means"), ("الحِمايَةُ مِنَ التَّلَوُّثِ", "Защита от загрязнения", "Protection from pollution"), ("أَنْواعُ الطّاقَةِ", "Виды энергии", "Kinds of energy")],
}

# Book 1 part A: printed page 1 = PDF page 23; units start at these printed pages.
B1A_OFFSET = 22
B1A_STARTS = [1, 27, 55, 81, 109, 135, 163, 189]
# Book 1 part B: printed page 239 = PDF page 23 (self-tests sit between some units).
B1B_OFFSET = -216
B1B_STARTS = [239, 265, 294, 319, 347, 373, 401, 427]
B1_LESSONS = [  # (kind, ru, en, first page, last page) relative to the unit's first printed page
    ("dialogue", "Диалог 1", "Dialogue 1", 0, 2), ("dialogue", "Диалог 2", "Dialogue 2", 3, 4),
    ("dialogue", "Диалог 3", "Dialogue 3", 5, 6), ("vocab", "Упражнения на слова", "Word practice", 7, 8),
    ("grammar", "Грамматика", "Grammar", 9, 12), ("sounds", "Звуки и аудирование", "Sounds and listening", 13, 15),
    ("speaking", "Говорение", "Speaking", 16, 18), ("reading", "Чтение", "Reading", 19, 21), ("writing", "Письмо", "Writing", 22, 25),
]
B1_LESSON_AR = ["الحِوارُ الأَوَّلُ", "الحِوارُ الثّاني", "الحِوارُ الثّالِثُ", "تَدْريباتُ المُفْرَداتِ", "التَّراكيبُ النَّحْوِيَّةُ",
                "الأَصْواتُ وَفَهْمُ المَسْموعِ", "الكَلامُ", "القِراءَةُ", "الكِتابَةُ"]

# Grammar topic of each Book 1A unit, from the unit's grammar summary table (ملخص التراكيب).
B1_GRAMMAR = {
    2: ("Грамматика: «أَيْنَ؟», «مَنْ هَذا؟», هَذا/هَذِهِ, «моя семья», глаголы он/она", "Grammar: 'where?', 'who is this?', this (m./f.), my family, he/she verbs"),
    3: ("Грамматика: «هل تسكن؟», «أريد», «كم؟», порядковые числа, «لدينا»", "Grammar: 'do you live?', 'I want', 'how many?', ordinal numbers, 'we have'"),
    4: ("Грамматика: «ماذا تَفْعَلُ؟», будущее с «سَـ», «مَتى؟», «إِلى أَيْنَ؟», который час", "Grammar: 'what do you do?', future with 'sa-', 'when?', 'where to?', telling the time"),
    5: ("Грамматика: «آكل / تأكل», отрицание «لا», «على المائدة», «بعض ... من فضلك»", "Grammar: 'I eat / you eat', negation with 'la', 'on the table', 'some ... please'"),
    6: ("Грамматика: «أنا ذاهب إلى», повелительное наклонение, «لماذا؟», «ضع ... بجانبك»", "Grammar: 'I am going to', imperative, 'why?', 'put ... next to you'"),
    7: ("Грамматика: «سأكون», прошедшее → повелительное, «في أي ...؟», «بعيد عن»", "Grammar: 'I will be', past → imperative, 'in which ...?', 'far from'"),
    8: ("Грамматика: «أَيْنَ تَعْمَلُ؟», «أَعْمَلُ طَبيبًا», «هَلْ لَكَ …؟ لي …», числа 3–10", "Grammar: 'where do you work?', 'I work as a doctor', 'do you have ...? I have ...', numbers 3-10"),
}


def units():
    out = []
    for book, titles in TITLES.items():
        for i, (ar, ru, en) in enumerate(titles, 1):
            u = {"id": f"b{book}u{i:02d}", "book": book, "n": i, "title": T(ar, ru, en),
                 "part": f"b{book}{'a' if i <= 8 else 'b'}", "lessons": []}
            if book == 1:
                s = (B1A_STARTS[i - 1] + B1A_OFFSET) if i <= 8 else (B1B_STARTS[i - 9] + B1B_OFFSET)
                u["pages"] = [s, s + 25]
                u["lessons"] = [{"n": k + 1, "kind": kind, "title": T(B1_LESSON_AR[k], ru_, en_),
                                 "pages": list(range(s + a, s + b + 1))} for k, (kind, ru_, en_, a, b) in enumerate(B1_LESSONS)]
                if i in B1_GRAMMAR:
                    u["lessons"][4]["title"] = T(B1_LESSON_AR[4], *B1_GRAMMAR[i])
            out.append(u)
    return out
