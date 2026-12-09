from lib import *

UNIT = unit(
    ('فِي الْمَدِينَةِ', 'Around the city', 'По городу'),
    ('Places, asking where something is, prepositions, directions and transport.', 'Места, вопрос «где», предлоги, направления и транспорт.'),
    [('I can name places in a city.', 'Я умею назвать места в городе.'), ('I can ask where something is and understand the answer.', 'Я умею спросить, где что находится, и понять ответ.'), ('I can ask for and follow simple directions.', 'Я умею спросить дорогу и понять простые указания.')],
)

L1 = lesson('a1', 5, 1, ('أَيْنَ الْبَنْكُ؟', 'Where is the bank?', 'Где банк?'), 45, [
    warmup(('Name three places on your street in your language. Do you know any in Arabic?', 'Назовите три места на вашей улице. Знаете ли вы их по-арабски?')),
    words(
        ('أَيْنَ؟', 'ayna?', 'where?', 'где?'), ('مَدِينَةٌ', 'madīnatun', 'city', 'город'), ('شَارِعٌ', 'shāriʿun', 'street', 'улица'),
        ('بَنْكٌ', 'bankun', 'bank', 'банк'), ('صَيْدَلِيَّةٌ', 'ṣaydaliyyatun', 'pharmacy', 'аптека'), ('مَطْعَمٌ', 'maṭʿamun', 'restaurant', 'ресторан'),
        ('مَدْرَسَةٌ', 'madrasatun', 'school', 'школа'), ('مَسْجِدٌ', 'masjidun', 'mosque', 'мечеть'), ('سُوقٌ', 'sūqun', 'market', 'рынок'),
        ('حَدِيقَةٌ', 'ḥadīqatun', 'park, garden', 'парк, сад'), ('مَكْتَبَةٌ', 'maktabatun', 'library, bookshop', 'библиотека, книжный'), ('مُسْتَشْفًى', 'mustashfan', 'hospital', 'больница'),
        ('قَرِيبٌ', 'qarībun', 'near', 'близко'), ('بَعِيدٌ', 'baʿīdun', 'far', 'далеко'),
    ),
    dialogue(
        ('Daniel is lost near the bookshop and asks a passer-by.', 'Дэниел заблудился возле книжного и спрашивает прохожего.'),
        ('daniel', 'عَفْوًا، أَيْنَ الْبَنْكُ مِنْ فَضْلِكَ؟', 'ʿafwan, ayna l-banku min faḍlika?', 'Excuse me, where is the bank, please?', 'Извините, где банк, пожалуйста?'),
        ('karim', 'الْبَنْكُ فِي شَارِعِ الْجَامِعَةِ.', 'al-banku fī shāriʿi l-jāmiʿati.', 'The bank is on University Street.', 'Банк на улице Университетской.'),
        ('daniel', 'هَلْ هُوَ قَرِيبٌ مِنْ هُنَا؟', 'hal huwa qarībun min hunā?', 'Is it near from here?', 'Это недалеко отсюда?'),
        ('karim', 'نَعَمْ، هُوَ قَرِيبٌ. وَالصَّيْدَلِيَّةُ أَيْضًا.', 'naʿam, huwa qarībun. wa-ṣ-ṣaydaliyyatu ayḍan.', 'Yes, it is near. And the pharmacy too.', 'Да, недалеко. И аптека тоже.'),
        ('daniel', 'شُكْرًا جَزِيلًا.', 'shukran jazīlan.', 'Thank you very much.', 'Большое спасибо.'),
    ),
    grammar(
        gp(('أَيْنَ + noun', 'أَيْنَ + существительное'),
           ('«Ayna» (where) is followed by the noun with «al-»: «ayna l-masjidu?» (Where is the mosque?). The answer has no verb: «al-masjidu qarībun» (the mosque is near).',
            '«Айна» (где) + слово с «аль-»: «айна ль-масджиду?» (Где мечеть?). В ответе нет глагола: «аль-масджиду карибун» (мечеть близко).'),
           ex=[('أَيْنَ الْمَطْعَمُ؟', 'ayna l-maṭʿamu?', 'Where is the restaurant?', 'Где ресторан?'), ('الْمَدْرَسَةُ بَعِيدَةٌ.', 'al-madrasatu baʿīdatun.', 'The school is far.', 'Школа далеко.')]),
        gp(('في = in, on, at', 'في = в, на'),
           ('«Fī» means “in / on / at”. The next word ends in «-i»: «fī l-madīnati» (in the city), «fī shāriʿi …» (on … street).',
            '«Фи» — «в / на». Следующее слово получает окончание «-и»: «фи ль-мадинати» (в городе).'),
           ex=[('أَنَا فِي الْمَكْتَبَةِ.', 'anā fī l-maktabati.', 'I am in the library.', 'Я в библиотеке.')]),
    ),
    quiz(
        mcq(('', 'How do you ask “Where is the market?”', 'Как спросить «Где рынок?»'), ['أَيْنَ السُّوقُ؟', 'مَنْ السُّوقُ؟'], 0),
        mcq(('الْمَسْجِدُ ___ الْمَدِينَةِ.', 'Which word fits? (in)', 'Какое слово подходит? (в)'), ['فِي', 'أَيْنَ', 'هُنَا'], 0),
        order(('Put in order: “The pharmacy is near.”', 'Составьте: «Аптека близко».'), ['قَرِيبَةٌ', 'الصَّيْدَلِيَّةُ'], 'الصَّيْدَلِيَّةُ قَرِيبَةٌ'),
        gap(('Type the question word: “___ al-bank?” (where)', 'Впишите вопросительное слово: «___ аль-банк?» (где)'), '', 'الْبَنْكُ؟', ['أَيْنَ']),
        tf('الْمُسْتَشْفَى مَطْعَمٌ.', 'The hospital is a restaurant.', 'Больница — это ресторан.', False),
    ),
    reading(
        'أَنَا فِي مَدِينَةٍ كَبِيرَةٍ. الْمَدْرَسَةُ قَرِيبَةٌ مِنْ بَيْتِي. وَالسُّوقُ بَعِيدٌ. فِي الْمَدِينَةِ حَدِيقَةٌ جَمِيلَةٌ وَمَسْجِدٌ قَدِيمٌ.',
        'anā fī madīnatin kabīratin. al-madrasatu qarībatun min baytī. wa-s-sūqu baʿīdun. fī l-madīnati ḥadīqatun jamīlatun wa-masjidun qadīmun.',
        ('I am in a big city. The school is near my house. The market is far. In the city there is a beautiful park and an old mosque.', 'Я в большом городе. Школа недалеко от моего дома. Рынок далеко. В городе есть красивый парк и старая мечеть.'),
        glossary=[('جَمِيلٌ', 'jamīlun', 'beautiful', 'красивый'), ('قَدِيمٌ', 'qadīmun', 'old (thing)', 'старый (о вещи)')],
        questions=[tf('السُّوقُ قَرِيبٌ.', 'The market is near.', 'Рынок близко.', False)]),
    speaking(('Answer aloud, using the places in your own city.', 'Отвечайте вслух, используя места вашего города.'),
             ('karim', 'أَيْنَ الْمَدْرَسَةُ؟', 'ayna l-madrasatu?', 'Where is the school?', 'Где школа?', 'الْمَدْرَسَةُ قَرِيبَةٌ.'),
             ('karim', 'هَلِ السُّوقُ بَعِيدٌ؟', 'hali s-sūqu baʿīdun?', 'Is the market far?', 'Рынок далеко?', 'نَعَمْ، هُوَ بَعِيدٌ.')),
    homework(('Write five sentences about places in your city: «fī madīnatī … ».', 'Напишите пять предложений о местах в вашем городе: «фи мадинати …».')),
], grammar_focus=[('أَيْنَ؛ في', 'أَيْنَ؛ في')])

L2 = lesson('a1', 5, 2, ('عَلَى الْيَمِينِ', 'On the right', 'Справа'), 45, [
    warmup(('Which way would you point if someone asked for the nearest shop? Say “right”, “left” or “straight” in your language.', 'Куда вы покажете, если спросят про ближайший магазин? Скажите «направо», «налево» или «прямо».')),
    words(
        ('يَمِينٌ', 'yamīnun', 'right', 'право'), ('يَسَارٌ', 'yasārun', 'left', 'лево'), ('عَلَى الْيَمِينِ', 'ʿalā l-yamīni', 'on the right', 'справа'),
        ('عَلَى الْيَسَارِ', 'ʿalā l-yasāri', 'on the left', 'слева'), ('مُبَاشَرَةً', 'mubāsharatan', 'straight on', 'прямо'), ('أَمَامَ', 'amāma', 'in front of', 'перед'),
        ('خَلْفَ', 'khalfa', 'behind', 'за, позади'), ('بِجَانِبِ', 'bijānibi', 'next to', 'рядом с'), ('بَيْنَ', 'bayna', 'between', 'между'),
        ('اِذْهَبْ', 'idhhab', 'go! (to a man)', 'иди! (мужчине)'), ('اِنْعَطِفْ', 'inʿaṭif', 'turn! (to a man)', 'поверни! (мужчине)'), ('الزَّاوِيَةُ', 'az-zāwiyatu', 'the corner', 'угол'),
    ),
    dialogue(
        ('Anna asks Layla how to get to the pharmacy.', 'Анна спрашивает Лейлу, как пройти в аптеку.'),
        ('anna', 'لَوْ سَمَحْتِ، أَيْنَ الصَّيْدَلِيَّةُ؟', 'law samaḥti, ayna ṣ-ṣaydaliyyatu?', 'Excuse me, where is the pharmacy?', 'Простите, где аптека?'),
        ('layla', 'اِذْهَبِي مُبَاشَرَةً ثُمَّ اِنْعَطِفِي عَلَى الْيَمِينِ.', 'idhhabī mubāsharatan thumma inʿaṭifī ʿalā l-yamīni.', 'Go straight, then turn right.', 'Идите прямо, потом поверните направо.'),
        ('anna', 'وَبَعْدَ ذٰلِكَ؟', 'wa-baʿda dhālika?', 'And after that?', 'А после этого?'),
        ('layla', 'الصَّيْدَلِيَّةُ بِجَانِبِ الْمَسْجِدِ، أَمَامَ الْمَدْرَسَةِ.', 'aṣ-ṣaydaliyyatu bijānibi l-masjidi, amāma l-madrasati.', 'The pharmacy is next to the mosque, in front of the school.', 'Аптека рядом с мечетью, напротив школы.'),
        ('anna', 'شُكْرًا يَا لَيْلَى!', 'shukran yā laylā!', 'Thank you, Layla!', 'Спасибо, Лейла!'),
    ),
    grammar(
        gp(('Place words + «-i» ending', 'Слова места + окончание «-и»'),
           ('Place words such as «amāma, khalfa, bijānibi, bayna» are followed by a word ending in «-i»: «amāma l-madrasati» (in front of the school).',
            'После слов места «амама, хальфа, биджаниби, байна» слово получает окончание «-и»: «амама ль-мадрасати» (перед школой).'),
           ex=[('الْبَنْكُ خَلْفَ الْمَسْجِدِ.', 'al-banku khalfa l-masjidi.', 'The bank is behind the mosque.', 'Банк за мечетью.'), ('الْمَطْعَمُ بَيْنَ الْبَنْكِ وَالسُّوقِ.', 'al-maṭʿamu bayna l-banki wa-s-sūqi.', 'The restaurant is between the bank and the market.', 'Ресторан между банком и рынком.')]),
        gp(('Telling someone to go', 'Как сказать «иди»'),
           ('The command is short: «idhhab» (to a man), «idhhabī» (to a woman). Same for «inʿaṭif / inʿaṭifī». Use «thumma» (then).',
            'Команда короткая: «изхаб» (мужчине), «изхаби» (женщине). Так же «инъатиф / инъатифи». Слово «сумма» — «потом».'),
           ex=[('اِذْهَبْ مُبَاشَرَةً.', 'idhhab mubāsharatan.', 'Go straight. (to a man)', 'Иди прямо. (мужчине)')]),
    ),
    quiz(
        mcq(('', 'What does «ʿalā l-yasāri» mean?', 'Что значит «аля ль-ясари»?'), ['on the left', 'on the right', 'straight on'], 0),
        mcq(('الْبَنْكُ ___ الْمَسْجِدِ.', 'Choose: “next to”.', 'Выберите: «рядом с».'), ['بِجَانِبِ', 'أَيْنَ', 'ثُمَّ'], 0),
        order(('Put in order: “Go straight then turn left.”', 'Составьте: «Иди прямо, потом поверни налево».'), ['عَلَى الْيَسَارِ', 'ثُمَّ اِنْعَطِفْ', 'اِذْهَبْ مُبَاشَرَةً'], 'اِذْهَبْ مُبَاشَرَةً ثُمَّ اِنْعَطِفْ عَلَى الْيَسَارِ'),
        tf('الصَّيْدَلِيَّةُ أَمَامَ الْمَدْرَسَةِ.', 'The pharmacy is in front of the school.', 'Аптека напротив школы.', True),
    ),
    listening(
        'اِذْهَبْ مُبَاشَرَةً. ثُمَّ اِنْعَطِفْ عَلَى الْيَسَارِ. الْمَكْتَبَةُ بِجَانِبِ الْبَنْكِ.',
        ('الطَّرِيقُ', 'The way', 'Дорога'),
        [mcq(('', 'Where is the library?', 'Где библиотека?'), ['next to the bank', 'behind the market', 'on the right'], 0)]),
    homework(('Describe the way from your home to the nearest shop in five Arabic sentences.', 'Опишите путь от вашего дома до ближайшего магазина пятью арабскими предложениями.')),
], grammar_focus=[('Prepositions of place', 'Предлоги места')])

L3 = lesson('a1', 5, 3, ('بِالْحَافِلَةِ', 'By bus', 'На автобусе'), 45, [
    warmup(('How do you usually get to work or school? Say it in your language.', 'Как вы обычно добираетесь до работы или учёбы?')),
    words(
        ('حَافِلَةٌ', 'ḥāfilatun', 'bus', 'автобус'), ('سَيَّارَةٌ', 'sayyāratun', 'car', 'машина'), ('قِطَارٌ', 'qiṭārun', 'train', 'поезд'),
        ('طَائِرَةٌ', 'ṭāʾiratun', 'plane', 'самолёт'), ('دَرَّاجَةٌ', 'darrājatun', 'bicycle', 'велосипед'), ('تَاكْسِي', 'tāksī', 'taxi', 'такси'),
        ('مَحَطَّةٌ', 'maḥaṭṭatun', 'station, stop', 'станция, остановка'), ('تَذْكِرَةٌ', 'tadhkiratun', 'ticket', 'билет'), ('مَطَارٌ', 'maṭārun', 'airport', 'аэропорт'),
        ('هُنَاكَ', 'hunāka', 'there', 'там'), ('هُنَا', 'hunā', 'here', 'здесь'), ('مَتَى؟', 'matā?', 'when?', 'когда?'),
    ),
    dialogue(
        ('At the bus stop, Daniel asks about the bus to the airport.', 'На остановке Дэниел спрашивает про автобус до аэропорта.'),
        ('daniel', 'هَلْ هٰذِهِ الْحَافِلَةُ إِلَى الْمَطَارِ؟', 'hal hādhihi l-ḥāfilatu ilā l-maṭāri?', 'Is this bus going to the airport?', 'Этот автобус идёт в аэропорт?'),
        ('karim', 'نَعَمْ، لٰكِنَّ الْمَحَطَّةَ هُنَاكَ.', 'naʿam, lākinna l-maḥaṭṭata hunāka.', 'Yes, but the stop is over there.', 'Да, но остановка вон там.'),
        ('daniel', 'مَتَى تَصِلُ الْحَافِلَةُ؟', 'matā taṣilu l-ḥāfilatu?', 'When does the bus arrive?', 'Когда придёт автобус?'),
        ('karim', 'بَعْدَ خَمْسِ دَقَائِقَ.', 'baʿda khamsi daqāʾiqa.', 'In five minutes.', 'Через пять минут.'),
        ('daniel', 'وَالتَّذْكِرَةُ؟', 'wa-t-tadhkiratu?', 'And the ticket?', 'А билет?'),
        ('karim', 'بِدِينَارَيْنِ.', 'bi-dīnārayni.', 'Two dinars.', 'Два динара.'),
    ),
    grammar(
        gp(('بِ = by, with, for', 'بِ = на, с, за'),
           ('«Bi-» is a one-letter word joined to the next word. «bi-l-ḥāfilati» = “by bus”, and the word takes «-i». It also gives prices: «bi-ʿishrīna dīnāran» (for 20 dinars).',
            '«Би-» — предлог из одной буквы, пишется слитно. «би-ль-хафилати» = «на автобусе», слово получает «-и». Также цена: «би-ишрина динаран» (за 20 динаров).'),
           ex=[('أَذْهَبُ بِالْقِطَارِ.', 'adhhabu bi-l-qiṭāri.', 'I go by train.', 'Я еду на поезде.'), ('هَلْ تَذْهَبُ بِالسَّيَّارَةِ؟', 'hal tadhhabu bi-s-sayyārati?', 'Do you go by car?', 'Ты едешь на машине?')]),
        gp(('هُنَا and هُنَاكَ', 'هُنَا и هُنَاكَ'),
           ('«Hunā» = here, «hunāka» = there. Use them to point out where something is.',
            '«Хуна» — здесь, «хунака» — там. Используйте их, чтобы показать, где что-то находится.'),
           ex=[('الْمَحَطَّةُ هُنَاكَ.', 'al-maḥaṭṭatu hunāka.', 'The stop is there.', 'Остановка там.')]),
    ),
    quiz(
        mcq(('', 'How do you say “by plane”?', 'Как сказать «на самолёте»?'), ['بِالطَّائِرَةِ', 'فِي الطَّائِرَةُ'], 0),
        mcq(('', 'What is «tadhkiratun»?', 'Что такое «тазкиратун»?'), ['ticket', 'station', 'taxi'], 0),
        order(('Put in order: “The bus is here.”', 'Составьте: «Автобус здесь».'), ['هُنَا', 'الْحَافِلَةُ'], 'الْحَافِلَةُ هُنَا'),
        gap(('Type the word: “___ airport” (“to the” = إِلَى).', 'Впишите: «___ аэропорт» («в» = إِلَى).'), '', 'الْمَطَارِ.', ['إِلَى']),
    ),
    reading(
        'أَذْهَبُ إِلَى الْمَدْرَسَةِ بِالْحَافِلَةِ. الْمَحَطَّةُ قَرِيبَةٌ مِنْ بَيْتِي. أَخِي يَذْهَبُ بِالدَّرَّاجَةِ، وَأَبِي يَذْهَبُ بِالسَّيَّارَةِ.',
        'adhhabu ilā l-madrasati bi-l-ḥāfilati. al-maḥaṭṭatu qarībatun min baytī. akhī yadhhabu bi-d-darrājati, wa-abī yadhhabu bi-s-sayyārati.',
        ('I go to school by bus. The stop is near my house. My brother goes by bicycle, and my father goes by car.', 'Я езжу в школу на автобусе. Остановка недалеко от моего дома. Мой брат ездит на велосипеде, а мой отец — на машине.'),
        glossary=[('أَذْهَبُ', 'adhhabu', 'I go', 'я иду, я еду'), ('يَذْهَبُ', 'yadhhabu', 'he goes', 'он идёт, он едет')],
        questions=[mcq(('', 'How does the brother go?', 'Как ездит брат?'), ['by bicycle', 'by car', 'by bus'], 0)]),
    writing(('Write three sentences: how you, a friend and a family member travel.', 'Напишите три предложения: как путешествуете вы, друг и член семьи.'),
            'أَذْهَبُ بِالْحَافِلَةِ. صَدِيقِي يَذْهَبُ بِالْقِطَارِ. أُمِّي تَذْهَبُ بِالسَّيَّارَةِ.',
            [('I used بِ with the means of transport.', 'Я использовал(а) بِ с транспортом.')]),
    homework(('Ask someone how they get to work. Write the question and answer in Arabic.', 'Спросите кого-нибудь, как он добирается до работы. Запишите вопрос и ответ по-арабски.')),
], grammar_focus=[('بِ for means; هُنَا / هُنَاكَ', 'بِ для средства; هُنَا / هُنَاكَ')])

LESSONS = [L1, L2, L3]
