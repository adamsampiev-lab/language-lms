from lib import *

UNIT = unit(
    ('أَمْسِ وَغَدًا', 'Yesterday and tomorrow', 'Вчера и завтра'),
    ('The past tense (I, you, he, she), the future with «sa-» and planning a trip.', 'Прошедшее время (я, ты, он, она), будущее с «са-» и планирование поездки.'),
    [('I can say what I did yesterday.', 'Я умею сказать, что делал(а) вчера.'), ('I can say what I will do tomorrow.', 'Я умею сказать, что буду делать завтра.'), ('I can plan a short trip.', 'Я умею спланировать короткую поездку.')],
)

L1 = lesson('a1', 8, 1, ('مَاذَا فَعَلْتَ أَمْسِ؟', 'What did you do yesterday?', 'Что ты делал вчера?'), 45, [
    warmup(('What did you do last weekend? Tell it in your language first.', 'Что вы делали на прошлых выходных? Сначала расскажите по-русски.')),
    words(
        ('ذَهَبْتُ', 'dhahabtu', 'I went', 'я пошёл, я поехал'), ('أَكَلْتُ', 'akaltu', 'I ate', 'я ел'), ('شَرِبْتُ', 'sharibtu', 'I drank', 'я пил'),
        ('قَرَأْتُ', 'qaraʾtu', 'I read', 'я читал'), ('كَتَبْتُ', 'katabtu', 'I wrote', 'я писал'), ('لَعِبْتُ', 'laʿibtu', 'I played', 'я играл'),
        ('زُرْتُ', 'zurtu', 'I visited', 'я навестил'), ('اِشْتَرَيْتُ', 'ishtaraytu', 'I bought', 'я купил'), ('رَأَيْتُ', 'raʾaytu', 'I saw', 'я видел'),
        ('أَمْسِ', 'amsi', 'yesterday', 'вчера'), ('الْأُسْبُوعَ الْمَاضِيَ', 'al-usbūʿa l-māḍiya', 'last week', 'на прошлой неделе'), ('مَاذَا فَعَلْتَ؟', 'mādhā faʿalta?', 'what did you do?', 'что ты сделал?'),
    ),
    dialogue(
        ('Layla asks Daniel about his weekend.', 'Лейла спрашивает Дэниела о выходных.'),
        ('layla', 'مَاذَا فَعَلْتَ أَمْسِ يَا دَانِيَال؟', 'mādhā faʿalta amsi yā dāniyāl?', 'What did you do yesterday, Daniel?', 'Что ты делал вчера, Дэниел?'),
        ('daniel', 'ذَهَبْتُ إِلَى السُّوقِ وَاشْتَرَيْتُ كِتَابًا.', 'dhahabtu ilā s-sūqi wa-shtaraytu kitāban.', 'I went to the market and bought a book.', 'Я пошёл на рынок и купил книгу.'),
        ('layla', 'هَلْ قَرَأْتَ الْكِتَابَ؟', 'hal qaraʾta l-kitāba?', 'Did you read the book?', 'Ты прочитал книгу?'),
        ('daniel', 'نَعَمْ، قَرَأْتُ صَفْحَةً وَاحِدَةً فَقَطْ!', 'naʿam, qaraʾtu ṣafḥatan wāḥidatan faqaṭ!', 'Yes, only one page!', 'Да, всего одну страницу!'),
    ),
    grammar(
        gp(('Past tense: endings for I / you / he / she', 'Прошедшее время: окончания'),
           ('The past verb takes an ending, not a prefix: «-tu» = I, «-ta» = you (m), «-ti» = you (f), nothing = he («kataba»), «-at» = she («katabat»). Example: «katabtu» (I wrote), «katabta» (you wrote), «kataba» (he wrote), «katabat» (she wrote).',
            'Глагол в прошедшем времени получает окончание: «-ту» — я, «-та» — ты (м), «-ти» — ты (ж), без окончания — он («катаба»), «-ат» — она («катабат»).'),
           table=[[('Who', 'Кто', 'مَنْ'), ('Verb', 'Глагол', 'فِعْل')],
                  [('I', 'я'), 'كَتَبْتُ'], [('you (m)', 'ты (м)'), 'كَتَبْتَ'], [('you (f)', 'ты (ж)'), 'كَتَبْتِ'], [('he', 'он'), 'كَتَبَ'], [('she', 'она'), 'كَتَبَتْ']],
           ex=[('ذَهَبَتْ لَيْلَى إِلَى الْمَكْتَبَةِ.', 'dhahabat laylā ilā l-maktabati.', 'Layla went to the library.', 'Лейла пошла в библиотеку.'), ('قَرَأْتُ الْكِتَابَ.', 'qaraʾtu l-kitāba.', 'I read the book.', 'Я прочитал книгу.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I wrote”?', 'Как сказать «я написал»?'), ['كَتَبْتُ', 'أَكْتُبُ', 'كَتَبَتْ'], 0),
        mcq(('ذَهَبَتْ ___ إِلَى السُّوقِ.', 'Who went? “she”.', 'Кто пошёл? «она».'), ['هِيَ', 'أَنَا', 'أَنْتَ'], 0),
        order(('Put in order: “I bought a book yesterday.”', 'Составьте: «Вчера я купил книгу».'), ['كِتَابًا', 'اِشْتَرَيْتُ', 'أَمْسِ'], 'أَمْسِ اِشْتَرَيْتُ كِتَابًا'),
        gap(('Type the verb: “I ___ to school” (I went).', 'Впишите глагол: «Я ___ в школу» (пошёл).'), '', 'إِلَى الْمَدْرَسَةِ.', ['ذَهَبْتُ']),
    ),
    reading(
        'أَمْسِ ذَهَبْتُ إِلَى الْمَدِينَةِ مَعَ صَدِيقِي. زُرْنَا الْمَتْحَفَ وَأَكَلْنَا فِي الْمَطْعَمِ. اِشْتَرَيْتُ هَدِيَّةً لِأُمِّي.',
        'amsi dhahabtu ilā l-madīnati maʿa ṣadīqī. zurnā l-matḥafa wa-akalnā fī l-maṭʿami. ishtaraytu hadiyyatan li-ummī.',
        ('Yesterday I went to the city with my friend. We visited the museum and ate at the restaurant. I bought a gift for my mother.', 'Вчера я ездил в город с другом. Мы посетили музей и поели в ресторане. Я купил подарок маме.'),
        glossary=[('مَتْحَفٌ', 'matḥafun', 'museum', 'музей'), ('هَدِيَّةٌ', 'hadiyyatun', 'gift', 'подарок')],
        questions=[tf('اِشْتَرَى هَدِيَّةً لِأَبِيهِ.', 'He bought a gift for his father.', 'Он купил подарок отцу.', False)]),
    speaking(('Say aloud what you did yesterday.', 'Скажите вслух, что вы делали вчера.'),
             ('layla', 'مَاذَا فَعَلْتَ أَمْسِ؟', 'mādhā faʿalta amsi?', 'What did you do yesterday?', 'Что ты делал вчера?', 'ذَهَبْتُ إِلَى الْعَمَلِ.'),
             ('layla', 'مَاذَا أَكَلْتَ؟', 'mādhā akalta?', 'What did you eat?', 'Что ты ел?', 'أَكَلْتُ خُبْزًا وَجُبْنًا.')),
    homework(('Write six sentences about yesterday with past verbs.', 'Напишите шесть предложений о вчерашнем дне с глаголами прошедшего времени.')),
], grammar_focus=[('Past tense endings', 'Окончания прошедшего времени')])

L2 = lesson('a1', 8, 2, ('سَأُسَافِرُ غَدًا', 'I will travel tomorrow', 'Завтра я поеду'), 45, [
    warmup(('Where would you like to travel next? Say it in your language.', 'Куда вы хотели бы поехать в следующий раз?')),
    words(
        ('سَـ', 'sa-', 'will (future marker)', 'будущее время'), ('سَأُسَافِرُ', 'sa-usāfiru', 'I will travel', 'я поеду'), ('سَأَذْهَبُ', 'sa-adhhabu', 'I will go', 'я пойду'),
        ('سَأَزُورُ', 'sa-azūru', 'I will visit', 'я навещу'), ('سَأَشْتَرِي', 'sa-ashtarī', 'I will buy', 'я куплю'), ('رِحْلَةٌ', 'riḥlatun', 'trip', 'поездка'),
        ('حَقِيبَةٌ', 'ḥaqībatun', 'bag, suitcase', 'сумка, чемодан'), ('فُنْدُقٌ', 'funduqun', 'hotel', 'отель'), ('جَوَازُ سَفَرٍ', 'jawāzu safarin', 'passport', 'паспорт'),
        ('الْأُسْبُوعَ الْقَادِمَ', 'al-usbūʿa l-qādima', 'next week', 'на следующей неделе'), ('بَعْدَ غَدٍ', 'baʿda ghadin', 'the day after tomorrow', 'послезавтра'), ('مَعَ', 'maʿa', 'with', 'с'),
    ),
    dialogue(
        ('Anna tells Layla about her trip.', 'Анна рассказывает Лейле о поездке.'),
        ('anna', 'سَأُسَافِرُ غَدًا إِلَى مَدِينَةِ الْعَقَبَةِ.', 'sa-usāfiru ghadan ilā madīnati l-ʿaqabati.', 'I will travel tomorrow to Aqaba.', 'Завтра я поеду в Акабу.'),
        ('layla', 'رَائِعٌ! مَعَ مَنْ سَتُسَافِرِينَ؟', 'rāʾiʿun! maʿa man satusāfirīna?', 'Great! With whom will you travel?', 'Здорово! С кем ты поедешь?'),
        ('anna', 'سَأُسَافِرُ مَعَ صَدِيقَتِي. سَنَسْبَحُ فِي الْبَحْرِ.', 'sa-usāfiru maʿa ṣadīqatī. sa-nasbaḥu fī l-baḥri.', 'I will travel with my friend. We will swim in the sea.', 'Я поеду с подругой. Мы будем плавать в море.'),
        ('layla', 'سَأَشْتَاقُ إِلَيْكِ. رِحْلَةً سَعِيدَةً!', 'sa-ashtāqu ilayki. riḥlatan saʿīdatan!', 'I will miss you. Have a happy trip!', 'Я буду скучать. Счастливого пути!'),
    ),
    grammar(
        gp(('Future = سَـ + present verb', 'Будущее = سَـ + настоящее'),
           ('Put the little word «sa-» in front of the present verb: «aktubu» → «sa-aktubu» (I will write). «sa-yaktubu» (he will write). For a farther future use «sawfa»: «sawfa aktubu».',
            'Поставьте частицу «са-» перед глаголом настоящего времени: «актубу» → «са-актубу» (я напишу). «Са-яктубу» (он напишет). Для более далёкого будущего — «савфа»: «савфа актубу».'),
           ex=[('سَأَذْهَبُ غَدًا.', 'sa-adhhabu ghadan.', 'I will go tomorrow.', 'Завтра я пойду.'), ('سَوْفَ أَزُورُ أُسْرَتِي.', 'sawfa azūru usratī.', 'I will visit my family.', 'Я навещу семью.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I will go”?', 'Как сказать «я пойду»?'), ['سَأَذْهَبُ', 'ذَهَبْتُ', 'أَذْهَبُ'], 0),
        mcq(('', 'How do you say “he will write”?', 'Как сказать «он напишет»?'), ['سَيَكْتُبُ', 'كَتَبَ'], 0),
        order(('Put in order: “I will travel tomorrow.”', 'Составьте: «Завтра я поеду».'), ['غَدًا', 'سَأُسَافِرُ'], 'سَأُسَافِرُ غَدًا'),
        tf('سَوْفَ يَعْنِي: past tense.', '«sawfa» marks the past.', '«савфа» — прошедшее время.', False),
    ),
    listening(
        'غَدًا سَأَذْهَبُ إِلَى الْمَطَارِ. سَأُسَافِرُ بِالطَّائِرَةِ إِلَى عَمَّانَ. سَأَزُورُ أُخْتِي هُنَاكَ.',
        ('الرِّحْلَةُ', 'The trip', 'Поездка'),
        [mcq(('', 'How will he travel?', 'Как он поедет?'), ['by plane', 'by bus', 'by car'], 0)]),
    homework(('Write five sentences about your plans for next week with «sa-».', 'Напишите пять предложений о ваших планах на следующую неделю с «са-».')),
], grammar_focus=[('Future with سَـ', 'Будущее с سَـ')])

L3 = lesson('a1', 8, 3, ('خُطَّةُ الرِّحْلَةِ', 'Planning a trip', 'План поездки'), 50, [
    warmup(('Plan a three-day trip. Where? With whom? What to take?', 'Спланируйте трёхдневную поездку. Куда? С кем? Что взять?')),
    words(
        ('مَاذَا سَتَأْخُذُ؟', 'mādhā sa-taʾkhudhu?', 'what will you take?', 'что ты возьмёшь?'), ('سَآخُذُ', 'sa-ākhudhu', 'I will take', 'я возьму'), ('خَرِيطَةٌ', 'kharīṭatun', 'map', 'карта'),
        ('كَامِيرَا', 'kāmīrā', 'camera', 'камера'), ('مَلَابِسُ', 'malābisu', 'clothes', 'одежда'), ('حَجْزٌ', 'ḥajzun', 'reservation', 'бронь'),
        ('غُرْفَةٌ', 'ghurfatun', 'room', 'комната'), ('لَيْلَةٌ', 'laylatun', 'night', 'ночь'), ('شَاطِئٌ', 'shāṭiʾun', 'beach', 'пляж'),
        ('أُرِيدُ أَنْ', 'urīdu an', 'I want to…', 'я хочу …'), ('أَسْتَطِيعُ', 'astaṭīʿu', 'I can', 'я могу'), ('رِحْلَةٌ مُمْتِعَةٌ', 'riḥlatun mumtiʿatun', 'an enjoyable trip', 'приятная поездка'),
    ),
    dialogue(
        ('Karim and Daniel plan a trip to Petra.', 'Карим и Дэниел планируют поездку в Петру.'),
        ('karim', 'أُرِيدُ أَنْ أَزُورَ الْبَتْرَاءَ. هَلْ تُرِيدُ أَنْ تَأْتِيَ مَعِي؟', 'urīdu an azūra l-batrāʾa. hal turīdu an taʾtiya maʿī?', 'I want to visit Petra. Do you want to come with me?', 'Я хочу посетить Петру. Хочешь поехать со мной?'),
        ('daniel', 'نَعَمْ، سَأَحْجِزُ غُرْفَةً لِلَيْلَتَيْنِ.', 'naʿam, sa-aḥjizu ghurfatan li-laylatayni.', 'Yes, I will book a room for two nights.', 'Да, я забронирую комнату на две ночи.'),
        ('karim', 'وَأَنَا سَآخُذُ الْخَرِيطَةَ وَالْكَامِيرَا.', 'wa-anā sa-ākhudhu l-kharīṭata wa-l-kāmīrā.', 'And I will take the map and the camera.', 'А я возьму карту и камеру.'),
        ('daniel', 'مُمْتَاز! سَتَكُونُ رِحْلَةً مُمْتِعَةً.', 'mumtāz! satakūnu riḥlatan mumtiʿatan.', 'Excellent! It will be an enjoyable trip.', 'Отлично! Это будет приятная поездка.'),
    ),
    grammar(
        gp(('أُرِيدُ أَنْ + present verb', 'أُرِيدُ أَنْ + настоящее'),
           ('After «urīdu an» (I want to) the next verb is in the present and ends in «-a»: «urīdu an azūra» (I want to visit). It works for «astaṭīʿu an» (I can) too.',
            'После «уриду ан» («я хочу») следующий глагол стоит в настоящем времени и заканчивается на «-а»: «уриду ан азура» («хочу посетить»). То же и с «астатиъу ан» («я могу»).'),
           ex=[('أُرِيدُ أَنْ أَتَعَلَّمَ الْعَرَبِيَّةَ.', 'urīdu an ataʿallama l-ʿarabiyyata.', 'I want to learn Arabic.', 'Я хочу выучить арабский.'), ('أَسْتَطِيعُ أَنْ أَكْتُبَ.', 'astaṭīʿu an aktuba.', 'I can write.', 'Я умею писать.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I want to visit Petra”?', 'Как сказать «я хочу посетить Петру»?'), ['أُرِيدُ أَنْ أَزُورَ الْبَتْرَاءَ', 'أَزُورُ أُرِيدُ الْبَتْرَاءَ'], 0),
        mcq(('', 'What is «ghurfatun»?', 'Что такое «гурфатун»?'), ['room', 'map', 'hotel'], 0),
        order(('Put in order: “I will take the camera.”', 'Составьте: «Я возьму камеру».'), ['الْكَامِيرَا', 'سَآخُذُ'], 'سَآخُذُ الْكَامِيرَا'),
        gap(('Type the word: “I want ___ visit” (to).', 'Впишите слово: «Я хочу ___ посетить» («чтобы»).'), '', 'أَزُورَ.', ['أَنْ']),
    ),
    reading(
        'سَأُسَافِرُ الْأُسْبُوعَ الْقَادِمَ مَعَ أُسْرَتِي إِلَى الْعَقَبَةِ. سَنَحْجِزُ غُرْفَةً فِي فُنْدُقٍ قَرِيبٍ مِنَ الشَّاطِئِ. سَنَسْبَحُ وَنَأْكُلُ السَّمَكَ.',
        'sa-usāfiru l-usbūʿa l-qādima maʿa usratī ilā l-ʿaqabati. sa-naḥjizu ghurfatan fī funduqin qarībin mina sh-shāṭiʾi. sa-nasbaḥu wa-naʾkulu s-samaka.',
        ('I will travel next week with my family to Aqaba. We will book a room in a hotel near the beach. We will swim and eat fish.', 'На следующей неделе я поеду с семьёй в Акабу. Мы забронируем комнату в отеле рядом с пляжем. Мы будем плавать и есть рыбу.'),
        glossary=[('سَمَكٌ', 'samakun', 'fish', 'рыба')],
        questions=[tf('الْفُنْدُقُ بَعِيدٌ مِنَ الشَّاطِئِ.', 'The hotel is far from the beach.', 'Отель далеко от пляжа.', False)]),
    writing(('Write a short plan for a trip (4–5 sentences): where, when, with whom, what you will do.', 'Напишите краткий план поездки (4–5 предложений): куда, когда, с кем, что будете делать.'),
            'سَأُسَافِرُ إِلَى عَمَّانَ الْأُسْبُوعَ الْقَادِمَ. سَأُسَافِرُ مَعَ صَدِيقِي. سَنَزُورُ الْمَتْحَفَ. سَنَأْكُلُ فِي مَطْعَمٍ جَمِيلٍ.',
            [('I used سَـ for future actions.', 'Я использовал(а) سَـ для будущих действий.')]),
    homework(('Prepare a 1-minute talk: “My dream trip”. Record yourself and send it to the tutor.', 'Подготовьте минутный рассказ «Поездка моей мечты». Запишите голос и отправьте репетитору.')),
], grammar_focus=[('أُرِيدُ أَنْ + verb', 'أُرِيدُ أَنْ + глагол')])

LESSONS = [L1, L2, L3]
