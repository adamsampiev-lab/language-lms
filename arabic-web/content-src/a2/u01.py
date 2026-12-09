from lib import *

UNIT = unit(
    ('النَّاسُ مِنْ حَوْلِي', 'People around me', 'Люди вокруг меня'),
    ('Describing people: appearance, character, feminine adjectives and broken plurals.', 'Описание людей: внешность, характер, прилагательные женского рода и «ломаные» множественные.'),
    [('I can describe a person’s appearance and character.', 'Я умею описать внешность и характер человека.'), ('I can make adjectives agree with the noun.', 'Я умею согласовывать прилагательные с существительным.'), ('I can use common broken plurals.', 'Я умею употреблять частые «ломаные» множественные.')],
)

L1 = lesson('a2', 1, 1, ('كَيْفَ يَبْدُو؟', 'What does he look like?', 'Как он выглядит?'), 45, [
    warmup(('Think of a friend. Describe their hair and height in your language.', 'Подумайте о друге. Опишите его волосы и рост.')),
    words(
        ('طَوِيلٌ', 'ṭawīlun', 'tall, long', 'высокий, длинный'), ('قَصِيرٌ', 'qaṣīrun', 'short', 'низкий, короткий'), ('شَعْرٌ', 'shaʿrun', 'hair', 'волосы'),
        ('أَسْوَدُ', 'aswadu', 'black', 'чёрный'), ('أَشْقَرُ', 'ashqaru', 'blond', 'светлый'), ('عَيْنٌ', 'ʿaynun', 'eye', 'глаз'),
        ('جَمِيلٌ', 'jamīlun', 'beautiful', 'красивый'), ('شَابٌّ', 'shābbun', 'young man', 'молодой человек'), ('كَبِيرٌ فِي السِّنِّ', 'kabīrun fī s-sinni', 'elderly', 'пожилой'),
        ('نَحِيفٌ', 'naḥīfun', 'slim', 'худой'), ('وَجْهٌ', 'wajhun', 'face', 'лицо'), ('لِحْيَةٌ', 'liḥyatun', 'beard', 'борода'),
    ),
    dialogue(
        ('Anna asks Layla about the new bookseller.', 'Анна спрашивает Лейлу о новом продавце.'),
        ('anna', 'كَيْفَ يَبْدُو الْبَائِعُ الْجَدِيدُ؟', 'kayfa yabdū l-bāʾiʿu l-jadīdu?', 'What does the new seller look like?', 'Как выглядит новый продавец?'),
        ('layla', 'هُوَ طَوِيلٌ وَنَحِيفٌ، وَشَعْرُهُ أَسْوَدُ.', 'huwa ṭawīlun wa-naḥīfun, wa-shaʿruhu aswadu.', 'He is tall and slim, and his hair is black.', 'Он высокий и худой, волосы чёрные.'),
        ('anna', 'وَهَلْ عِنْدَهُ لِحْيَةٌ؟', 'wa-hal ʿindahu liḥyatun?', 'And does he have a beard?', 'А борода у него есть?'),
        ('layla', 'نَعَمْ، لِحْيَةٌ قَصِيرَةٌ.', 'naʿam, liḥyatun qaṣīratun.', 'Yes, a short beard.', 'Да, короткая борода.'),
    ),
    grammar(
        gp(('Feminine adjectives: add ـَة', 'Женский род: добавьте ـَة'),
           ('A feminine noun needs a feminine adjective: add «-a(tun)». «walad ṭawīl» (a tall boy), «bint ṭawīla» (a tall girl). Colours change shape: «aswad» (m) → «sawdāʾ» (f), «ashqar» → «shaqrāʾ».',
            'Женское слово требует женского прилагательного: добавьте «-а(тун)». «Валад тавиль» (высокий мальчик), «бинт тавиля» (высокая девочка). Цвета меняют форму: «асвад» (м) → «саудаʾ» (ж), «ашкар» → «шакраʾ».'),
           table=[[('Masculine', 'Мужской', 'مُذَكَّر'), ('Feminine', 'Женский', 'مُؤَنَّث')],
                  ['طَوِيلٌ', 'طَوِيلَةٌ'], ['جَمِيلٌ', 'جَمِيلَةٌ'], ['أَسْوَدُ', 'سَوْدَاءُ'], ['أَشْقَرُ', 'شَقْرَاءُ']],
           ex=[('الْبِنْتُ طَوِيلَةٌ.', 'al-bintu ṭawīlatun.', 'The girl is tall.', 'Девочка высокая.'), ('شَعْرُهَا أَشْقَرُ.', 'shaʿruhā ashqaru.', 'Her hair is blond.', 'Её волосы светлые.')]),
    ),
    quiz(
        mcq(('', 'Feminine of «ṭawīlun»?', 'Женская форма от «тавилун»?'), ['طَوِيلَةٌ', 'طُولٌ'], 0),
        mcq(('الْبِنْتُ ___.', 'Choose the right adjective (beautiful).', 'Выберите (красивая).'), ['جَمِيلَةٌ', 'جَمِيلٌ'], 0),
        order(('Put in order: “He is tall and slim.”', 'Составьте: «Он высокий и худой».'), ['وَنَحِيفٌ', 'طَوِيلٌ', 'هُوَ'], 'هُوَ طَوِيلٌ وَنَحِيفٌ'),
        tf('«aswad» (black) is the masculine form.', '«aswad» is the masculine form.', '«асвад» — мужская форма.', True),
    ),
    reading(
        'أُخْتِي طَوِيلَةٌ وَجَمِيلَةٌ. شَعْرُهَا طَوِيلٌ وَأَسْوَدُ، وَعَيْنَاهَا كَبِيرَتَانِ. أَخِي قَصِيرٌ وَعِنْدَهُ لِحْيَةٌ.',
        'ukhtī ṭawīlatun wa-jamīlatun. shaʿruhā ṭawīlun wa-aswadu, wa-ʿaynāhā kabīratāni. akhī qaṣīrun wa-ʿindahu liḥyatun.',
        ('My sister is tall and beautiful. Her hair is long and black, and her eyes are big. My brother is short and has a beard.', 'Моя сестра высокая и красивая. Её волосы длинные и чёрные, глаза большие. Мой брат невысокий, у него борода.'),
        glossary=[('عَيْنَاهَا', 'ʿaynāhā', 'her (two) eyes', 'её глаза')],
        questions=[tf('أَخُوهَا طَوِيلٌ.', 'Her brother is tall.', 'Её брат высокий.', False)]),
    homework(('Describe three people you know (family, friend, teacher): four adjectives each.', 'Опишите трёх знакомых людей (семья, друг, учитель): по четыре прилагательных.')),
], grammar_focus=[('Feminine adjectives; colours', 'Женский род; цвета')])

L2 = lesson('a2', 1, 2, ('أَخْلَاقُ النَّاسِ', 'Character', 'Характер'), 45, [
    warmup(('Which three words describe your best friend’s character?', 'Какие три слова описывают характер вашего лучшего друга?')),
    words(
        ('لَطِيفٌ', 'laṭīfun', 'kind, nice', 'добрый, приятный'), ('كَرِيمٌ', 'karīmun', 'generous', 'щедрый'), ('صَبُورٌ', 'ṣabūrun', 'patient', 'терпеливый'),
        ('ذَكِيٌّ', 'dhakiyyun', 'clever', 'умный'), ('كَسْلَانُ', 'kaslānu', 'lazy', 'ленивый'), ('نَشِيطٌ', 'nashīṭun', 'active', 'активный'),
        ('خَجُولٌ', 'khajūlun', 'shy', 'застенчивый'), ('صَادِقٌ', 'ṣādiqun', 'honest', 'честный'), ('مُهَذَّبٌ', 'muhadhdhabun', 'polite', 'вежливый'),
        ('جِدًّا', 'jiddan', 'very', 'очень'), ('قَلِيلًا', 'qalīlan', 'a little', 'немного'), ('لٰكِنَّ', 'lākinna', 'but (before a noun)', 'но (перед существительным)'),
    ),
    dialogue(
        ('Daniel asks Karim about his colleagues.', 'Дэниел спрашивает Карима о коллегах.'),
        ('daniel', 'كَيْفَ زُمَلَاؤُكَ فِي الْعَمَلِ؟', 'kayfa zumalāʾuka fī l-ʿamali?', 'How are your colleagues at work?', 'Какие у тебя коллеги на работе?'),
        ('karim', 'لَيْلَى لَطِيفَةٌ وَذَكِيَّةٌ جِدًّا.', 'laylā laṭīfatun wa-dhakiyyatun jiddan.', 'Layla is kind and very clever.', 'Лейла добрая и очень умная.'),
        ('daniel', 'وَالْبَائِعُ الْجَدِيدُ؟', 'wa-l-bāʾiʿu l-jadīdu?', 'And the new seller?', 'А новый продавец?'),
        ('karim', 'هُوَ نَشِيطٌ، لٰكِنَّهُ خَجُولٌ قَلِيلًا.', 'huwa nashīṭun, lākinnahu khajūlun qalīlan.', 'He is active, but a little shy.', 'Он активный, но немного застенчивый.'),
    ),
    grammar(
        gp(('Adjectives with «jiddan» and plural of people', 'جِدًّا и множественное число для людей'),
           ('Put «jiddan» (very) after the adjective: «laṭīfun jiddan». Plural of people adjectives: add «-ūna» for men (muhadhdhabūna), «-āt» for women (muhadhdhabātun).',
            '«Джиддан» (очень) ставится после прилагательного: «латифун джиддан». Множественное для людей: «-уна» для мужчин (мухаззабуна), «-ат» для женщин (мухаззабатун).'),
           ex=[('الطُّلَّابُ مُهَذَّبُونَ.', 'aṭ-ṭullābu muhadhdhabūna.', 'The students are polite.', 'Ученики вежливы.'), ('الْمُعَلِّمَاتُ صَبُورَاتٌ.', 'al-muʿallimātu ṣabūrātun.', 'The (female) teachers are patient.', 'Учительницы терпеливы.')]),
    ),
    quiz(
        mcq(('', 'How do you say “very polite”?', 'Как сказать «очень вежливый»?'), ['مُهَذَّبٌ جِدًّا', 'جِدًّا مُهَذَّبٌ'], 0),
        mcq(('', 'Feminine of «dhakiyyun»?', 'Женская форма от «заки»?'), ['ذَكِيَّةٌ', 'ذَكِيٌّ'], 0),
        order(('Put in order: “She is kind and clever.”', 'Составьте: «Она добрая и умная».'), ['وَذَكِيَّةٌ', 'لَطِيفَةٌ', 'هِيَ'], 'هِيَ لَطِيفَةٌ وَذَكِيَّةٌ'),
        tf('«ṣādiqun» means lazy.', '«ṣādiqun» means “lazy”.', '«садикун» — «ленивый».', False),
    ),
    listening(
        'أَخِي كَرِيمٌ وَصَبُورٌ. لٰكِنَّهُ كَسْلَانُ قَلِيلًا. أُخْتِي نَشِيطَةٌ وَذَكِيَّةٌ جِدًّا.',
        ('أَخِي وَأُخْتِي', 'My brother and sister', 'Мой брат и сестра'),
        [mcq(('', 'Who is clever?', 'Кто умный?'), ['the sister', 'the brother'], 0)]),
    homework(('Write five sentences about the character of people you know. Use «jiddan» and «lākinna».', 'Напишите пять предложений о характере знакомых. Используйте «джиддан» и «лякинна».')),
], grammar_focus=[('Character; plurals of people', 'Характер; множественное число людей')])

L3 = lesson('a2', 1, 3, ('صُوَرٌ وَكُتُبٌ', 'Pictures and books', 'Картинки и книги'), 45, [
    warmup(('Count the books on your table. Do you know that Arabic often changes the whole word for “many”?', 'Посчитайте книги на столе. Знаете ли вы, что в арабском для «много» слово часто меняется целиком?')),
    words(
        ('كِتَابٌ — كُتُبٌ', 'kitābun — kutubun', 'book — books', 'книга — книги'), ('بَيْتٌ — بُيُوتٌ', 'baytun — buyūtun', 'house — houses', 'дом — дома'), ('وَلَدٌ — أَوْلَادٌ', 'waladun — awlādun', 'boy — boys', 'мальчик — мальчики'),
        ('رَجُلٌ — رِجَالٌ', 'rajulun — rijālun', 'man — men', 'мужчина — мужчины'), ('مَدِينَةٌ — مُدُنٌ', 'madīnatun — mudunun', 'city — cities', 'город — города'), ('صُورَةٌ — صُوَرٌ', 'ṣūratun — ṣuwarun', 'picture — pictures', 'картинка — картинки'),
        ('يَوْمٌ — أَيَّامٌ', 'yawmun — ayyāmun', 'day — days', 'день — дни'), ('شَارِعٌ — شَوَارِعُ', 'shāriʿun — shawāriʿu', 'street — streets', 'улица — улицы'), ('طَالِبٌ — طُلَّابٌ', 'ṭālibun — ṭullābun', 'student — students', 'студент — студенты'),
    ),
    dialogue(
        ('At the bookshop, Anna looks at pictures.', 'В книжном Анна смотрит на картинки.'),
        ('anna', 'عِنْدَكِ كُتُبٌ كَثِيرَةٌ فِي الْمَكْتَبَةِ!', 'ʿindaki kutubun kathīratun fī l-maktabati!', 'You have many books in the shop!', 'У вас в магазине много книг!'),
        ('layla', 'نَعَمْ، وَهُنَاكَ صُوَرٌ جَمِيلَةٌ لِلْمُدُنِ الْعَرَبِيَّةِ.', 'naʿam, wa-hunāka ṣuwarun jamīlatun lil-mudun al-ʿarabiyyati.', 'Yes, and there are beautiful pictures of Arab cities.', 'Да, и есть красивые картинки арабских городов.'),
        ('anna', 'أُرِيدُ كِتَابًا عَنِ الْبُيُوتِ الْقَدِيمَةِ.', 'urīdu kitāban ʿani l-buyūti l-qadīmati.', 'I want a book about old houses.', 'Я хочу книгу о старых домах.'),
    ),
    grammar(
        gp(('Broken plurals', 'Ломаные множественные'),
           ('Many Arabic nouns do not just add an ending; the whole word changes inside: «kitāb → kutub». You learn each plural with its singular. Plurals of things (not people) take a feminine singular adjective: «kutubun jamīlatun» (beautiful books).',
            'Многие арабские слова не просто получают окончание, а меняются внутри: «китаб → кутуб». Множественное запоминается вместе с единственным. Прилагательное к неодушевлённому множественному — женского рода единственного числа: «кутубун джамиля» (красивые книги).'),
           ex=[('عِنْدِي كُتُبٌ جَدِيدَةٌ.', 'ʿindī kutubun jadīdatun.', 'I have new books.', 'У меня новые книги.'), ('الشَّوَارِعُ قَدِيمَةٌ.', 'ash-shawāriʿu qadīmatun.', 'The streets are old.', 'Улицы старые.')]),
    ),
    quiz(
        mcq(('', 'Plural of «kitāb»?', 'Множественное от «китаб»?'), ['كُتُبٌ', 'كِتَابَاتٌ'], 0),
        mcq(('', 'Plural of «bayt»?', 'Множественное от «байт»?'), ['بُيُوتٌ', 'أَبْيَاتٌ'], 0),
        mcq(('الْبُيُوتُ ___.', 'Choose: “old”.', 'Выберите: «старые».'), ['قَدِيمَةٌ', 'قَدِيمُونَ'], 0),
        matching(('كِتَابٌ', 'كُتُبٌ'), ('بَيْتٌ', 'بُيُوتٌ'), ('وَلَدٌ', 'أَوْلَادٌ'), ('رَجُلٌ', 'رِجَالٌ')),
    ),
    reading(
        'فِي مَدِينَتِي بُيُوتٌ قَدِيمَةٌ وَشَوَارِعُ ضَيِّقَةٌ. فِي الْأَيَّامِ الْحَارَّةِ يَلْعَبُ الْأَوْلَادُ فِي الْحَدِيقَةِ، وَيَجْلِسُ الرِّجَالُ فِي الْمَقْهَى.',
        'fī madīnatī buyūtun qadīmatun wa-shawāriʿu ḍayyiqatun. fī l-ayyāmi l-ḥārrati yalʿabu l-awlādu fī l-ḥadīqati, wa-yajlisu r-rijālu fī l-maqhā.',
        ('In my city there are old houses and narrow streets. On hot days the boys play in the park and the men sit in the café.', 'В моём городе старые дома и узкие улицы. В жаркие дни мальчики играют в парке, а мужчины сидят в кафе.'),
        glossary=[('ضَيِّقٌ', 'ḍayyiqun', 'narrow', 'узкий'), ('يَجْلِسُ', 'yajlisu', 'he sits', 'он сидит')],
        questions=[tf('الْبُيُوتُ جَدِيدَةٌ.', 'The houses are new.', 'Дома новые.', False)]),
    homework(('Learn these plurals and write five sentences about your city using them.', 'Выучите эти множественные и напишите пять предложений о вашем городе.')),
], grammar_focus=[('Broken plurals', 'Ломаные множественные')])

LESSONS = [L1, L2, L3]
