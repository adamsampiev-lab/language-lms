from lib import *

UNIT = unit(
    ('فِي الْمَطْعَمِ', 'At the restaurant', 'В ресторане'),
    ('Ordering a meal, tastes and preferences, the verb “to be” in the past and describing a dish.', 'Заказ блюд, вкусы и предпочтения, глагол «быть» в прошедшем и описание блюда.'),
    [('I can order a full meal and pay.', 'Я умею заказать полный обед и расплатиться.'), ('I can say what I like and what tastes good.', 'Я умею сказать, что мне нравится и что вкусно.'), ('I can say how something was.', 'Я умею сказать, каким что-то было.')],
)

L1 = lesson('a2', 4, 1, ('قَائِمَةُ الطَّعَامِ', 'The menu', 'Меню'), 45, [
    warmup(('What is your favourite dish? Describe it in your language.', 'Какое ваше любимое блюдо? Опишите его.')),
    words(
        ('قَائِمَةُ الطَّعَامِ', 'qāʾimatu ṭ-ṭaʿāmi', 'menu', 'меню'), ('طَبَقٌ', 'ṭabaqun', 'dish, plate', 'блюдо, тарелка'), ('شُورْبَةٌ', 'shūrbatun', 'soup', 'суп'),
        ('سَلَطَةٌ', 'salaṭatun', 'salad', 'салат'), ('أَرُزٌّ', 'aruzzun', 'rice', 'рис'), ('لَحْمٌ', 'laḥmun', 'meat', 'мясо'),
        ('دَجَاجٌ', 'dajājun', 'chicken', 'курица'), ('سَمَكٌ', 'samakun', 'fish', 'рыба'), ('خُضَارٌ', 'khuḍārun', 'vegetables', 'овощи'),
        ('حَلَوِيَّاتٌ', 'ḥalawiyyātun', 'sweets, desserts', 'сладости'), ('مَاءٌ', 'māʾun', 'water', 'вода'), ('اَلْحِسَابُ', 'al-ḥisābu', 'the bill', 'счёт'),
    ),
    dialogue(
        ('Anna and Daniel order lunch.', 'Анна и Дэниел заказывают обед.'),
        ('karim', 'تَفَضَّلُوا. هٰذِهِ قَائِمَةُ الطَّعَامِ.', 'tafaḍḍalū. hādhihi qāʾimatu ṭ-ṭaʿāmi.', 'Please. This is the menu.', 'Прошу вас. Вот меню.'),
        ('anna', 'أُرِيدُ شُورْبَةً وَسَلَطَةً. وَمَاذَا عِنْدَكُمْ مِنَ الدَّجَاجِ؟', 'urīdu shūrbatan wa-salaṭatan. wa-mādhā ʿindakum mina d-dajāji?', 'I want soup and salad. And what do you have with chicken?', 'Я хочу суп и салат. А что у вас есть из курицы?'),
        ('daniel', 'أَنَا آكُلُ أَرُزًّا وَسَمَكًا.', 'anā ākulu aruzzan wa-samakan.', 'I will eat rice and fish.', 'Я буду есть рис и рыбу.'),
        ('karim', 'وَمَاذَا تَشْرَبَانِ؟', 'wa-mādhā tashrabāni?', 'And what will you (two) drink?', 'А что вы (двое) будете пить?'),
        ('anna', 'مَاءً مِنْ فَضْلِكَ. وَبَعْدَ ذٰلِكَ الْحِسَابَ.', 'māʾan min faḍlika. wa-baʿda dhālika l-ḥisāba.', 'Water please. And afterwards the bill.', 'Воду, пожалуйста. А потом счёт.'),
    ),
    grammar(
        gp(('مِنْ = from, of, some of', 'مِنْ = из, от, часть'),
           ('«Min» introduces the group you choose from: «ʿindanā min al-ḥalawiyyāti …» (we have, from the sweets …). It takes «-i» after it. Also it is used to say where you are from: «anā min rūsiyā».',
            '«Мин» вводит группу, из которой выбирают: «индана мин аль-халавийяти …» (у нас из сладостей …). После него — «-и». Также «я из …»: «ана мин русия».'),
           ex=[('خُذْ مِنَ الْأَرُزِّ.', 'khudh mina l-aruzzi.', 'Take some rice.', 'Возьми немного риса.'), ('هُوَ مِنَ الْأُرْدُنِّ.', 'huwa mina l-urdunni.', 'He is from Jordan.', 'Он из Иордании.')]),
    ),
    quiz(
        mcq(('', 'What is «dajājun»?', 'Что такое «даджаджун»?'), ['chicken', 'fish', 'rice'], 0),
        mcq(('', 'How do you ask for the bill?', 'Как попросить счёт?'), ['اَلْحِسَابَ مِنْ فَضْلِكَ', 'قَائِمَةَ الْحِسَابِ'], 0),
        order(('Put in order: “I want soup and salad.”', 'Составьте: «Хочу суп и салат».'), ['وَسَلَطَةً', 'شُورْبَةً', 'أُرِيدُ'], 'أُرِيدُ شُورْبَةً وَسَلَطَةً'),
        matching(('soup', 'شُورْبَةٌ'), ('rice', 'أَرُزٌّ'), ('meat', 'لَحْمٌ'), ('fish', 'سَمَكٌ')),
    ),
    listening(
        'أُرِيدُ دَجَاجًا وَأَرُزًّا وَسَلَطَةً. وَمَاءً بَارِدًا مِنْ فَضْلِكَ.',
        ('الطَّلَبُ', 'The order', 'Заказ'),
        [mcq(('', 'What does he drink?', 'Что он пьёт?'), ['cold water', 'tea', 'juice'], 0)]),
    homework(('Write your restaurant order and what you pay: starter, main course, drink, dessert.', 'Напишите свой заказ в ресторане: закуска, горячее, напиток, десерт.')),
], grammar_focus=[('مِنْ', 'مِنْ')])

L2 = lesson('a2', 4, 2, ('طَعْمٌ لَذِيذٌ', 'A delicious taste', 'Вкусный вкус'), 45, [
    warmup(('Do you prefer sweet or salty food? Why?', 'Что вы предпочитаете, сладкое или солёное? Почему?')),
    words(
        ('لَذِيذٌ', 'ladhīdhun', 'delicious', 'вкусный'), ('حُلْوٌ', 'ḥulwun', 'sweet', 'сладкий'), ('مَالِحٌ', 'māliḥun', 'salty', 'солёный'),
        ('حَارٌّ', 'ḥārrun', 'spicy, hot', 'острый, горячий'), ('حَامِضٌ', 'ḥāmiḍun', 'sour', 'кислый'), ('طَازَجٌ', 'ṭāzajun', 'fresh', 'свежий'),
        ('ثَقِيلٌ', 'thaqīlun', 'heavy', 'тяжёлый'), ('خَفِيفٌ', 'khafīfun', 'light', 'лёгкий'), ('أَفْضَلُ', 'afḍalu', 'best, preferable', 'лучший'),
        ('أُفَضِّلُ', 'ufaḍḍilu', 'I prefer', 'я предпочитаю'), ('لَا يُعْجِبُنِي', 'lā yuʿjibunī', 'I do not like it', 'мне не нравится'), ('يُعْجِبُنِي', 'yuʿjibunī', 'I like it', 'мне нравится'),
    ),
    dialogue(
        ('Layla and Karim at the café.', 'Лейла и Карим в кафе.'),
        ('layla', 'كَيْفَ الطَّعَامُ يَا كَرِيم؟', 'kayfa ṭ-ṭaʿāmu yā karīm?', 'How is the food, Karim?', 'Как еда, Карим?'),
        ('karim', 'لَذِيذٌ جِدًّا، لٰكِنَّهُ حَارٌّ قَلِيلًا.', 'ladhīdhun jiddan, lākinnahu ḥārrun qalīlan.', 'Very tasty, but a little spicy.', 'Очень вкусно, но немного остро.'),
        ('layla', 'يُعْجِبُنِي الْأَرُزُّ هُنَا. هُوَ طَازَجٌ وَخَفِيفٌ.', 'yuʿjibunī l-aruzzu hunā. huwa ṭāzajun wa-khafīfun.', 'I like the rice here. It is fresh and light.', 'Мне нравится рис здесь. Он свежий и лёгкий.'),
        ('karim', 'أَنَا أُفَضِّلُ الْحَلَوِيَّاتِ.', 'anā ufaḍḍilu l-ḥalawiyyāti.', 'I prefer the sweets.', 'Я предпочитаю сладкое.'),
    ),
    grammar(
        gp(('يُعْجِبُنِي — “it pleases me”', 'يُعْجِبُنِي — «мне нравится»'),
           ('Arabic often says “the thing pleases me”: «yuʿjibunī l-kitābu» (I like the book). The thing is the subject; «-nī» means “me”. Use «-ka» (you, m), «-ki» (you, f), «-hu» (him), «-hā» (her).',
            'По-арабски часто говорят «вещь нравится мне»: «юъджибуни ль-китабу» («мне нравится книга»). Вещь — подлежащее, «-ни» — «мне». «-ка» (тебе, м), «-ки» (тебе, ж), «-ху» (ему), «-ха» (ей).'),
           ex=[('يُعْجِبُنِي هٰذَا الطَّبَقُ.', 'yuʿjibunī hādhā ṭ-ṭabaqu.', 'I like this dish.', 'Мне нравится это блюдо.'), ('لَا يُعْجِبُهَا الطَّعَامُ الْحَارُّ.', 'lā yuʿjibuhā ṭ-ṭaʿāmu l-ḥārru.', 'She does not like spicy food.', 'Ей не нравится острая еда.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I like this dish”?', 'Как сказать «мне нравится это блюдо»?'), ['يُعْجِبُنِي هٰذَا الطَّبَقُ', 'أُعْجِبُ هٰذَا الطَّبَقَ'], 0),
        mcq(('', 'What is «māliḥun»?', 'Что такое «малихун»?'), ['salty', 'sweet', 'sour'], 0),
        order(('Put in order: “The food is delicious.”', 'Составьте: «Еда вкусная».'), ['لَذِيذٌ', 'الطَّعَامُ'], 'الطَّعَامُ لَذِيذٌ'),
        tf('حُلْوٌ يَعْنِي: sweet.', '«ḥulwun» means sweet.', '«хульвун» — «сладкий».', True),
    ),
    reading(
        'ذَهَبْتُ إِلَى مَطْعَمٍ صَغِيرٍ. الْخُضَارُ كَانَ طَازَجًا وَالسَّمَكُ لَذِيذًا. لَكِنَّ الْحَلَوِيَّاتِ كَانَتْ حُلْوَةً جِدًّا.',
        'dhahabtu ilā maṭʿamin ṣaghīrin. al-khuḍāru kāna ṭāzajan wa-s-samaku ladhīdhan. lākinna l-ḥalawiyyāti kānat ḥulwatan jiddan.',
        ('I went to a small restaurant. The vegetables were fresh and the fish delicious. But the sweets were very sweet.', 'Я пошёл в маленький ресторан. Овощи были свежими, а рыба вкусной. Но сладости были очень сладкими.'),
        questions=[tf('الْخُضَارُ كَانَ طَازَجًا.', 'The vegetables were fresh.', 'Овощи были свежими.', True)]),
    homework(('Write about a meal you had last week: where, what, how it tasted (six sentences).', 'Напишите об обеде на прошлой неделе: где, что, какой вкус (шесть предложений).')),
], grammar_focus=[('يُعْجِبُنِي', 'يُعْجِبُنِي')])

L3 = lesson('a2', 4, 3, ('كَانَ وَكَانَتْ', 'It was…', 'Это было…'), 45, [
    warmup(('Tell about the last time you ate out. How was it?', 'Расскажите, когда вы последний раз ели вне дома. Как это было?')),
    words(
        ('كَانَ', 'kāna', 'he/it was', 'он/оно был(о)'), ('كَانَتْ', 'kānat', 'she/it was', 'она была'), ('كُنْتُ', 'kuntu', 'I was', 'я был(а)'),
        ('كُنْتَ', 'kunta', 'you were (m)', 'ты был'), ('كُنَّا', 'kunnā', 'we were', 'мы были'), ('كَانُوا', 'kānū', 'they were', 'они были'),
        ('لَيْلَةٌ', 'laylatun', 'night, evening', 'ночь, вечер'), ('مُمْتِعٌ', 'mumtiʿun', 'enjoyable', 'приятный'), ('مُزْدَحِمٌ', 'muzdaḥimun', 'crowded', 'многолюдный'),
        ('هَادِئٌ', 'hādiʾun', 'quiet', 'тихий'), ('سَيِّئٌ', 'sayyiʾun', 'bad', 'плохой'), ('مُنْذُ', 'mundhu', 'since, ago', 'с, назад'),
    ),
    dialogue(
        ('Anna tells Layla about last night.', 'Анна рассказывает Лейле о вчерашнем вечере.'),
        ('layla', 'كَيْفَ كَانَتِ اللَّيْلَةُ أَمْسِ؟', 'kayfa kānati l-laylatu amsi?', 'How was the evening yesterday?', 'Как прошёл вчерашний вечер?'),
        ('anna', 'كَانَتْ مُمْتِعَةً. كُنَّا فِي مَطْعَمٍ هَادِئٍ.', 'kānat mumtiʿatan. kunnā fī maṭʿamin hādiʾin.', 'It was enjoyable. We were in a quiet restaurant.', 'Было приятно. Мы были в тихом ресторане.'),
        ('layla', 'وَالطَّعَامُ؟', 'wa-ṭ-ṭaʿāmu?', 'And the food?', 'А еда?'),
        ('anna', 'كَانَ لَذِيذًا، لٰكِنَّ الْحِسَابَ كَانَ غَالِيًا.', 'kāna ladhīdhan, lākinna l-ḥisāba kāna ghāliyan.', 'It was delicious, but the bill was expensive.', 'Было вкусно, но счёт был дорогим.'),
    ),
    grammar(
        gp(('كَانَ: “was / were”', 'كَانَ: «был / были»'),
           ('«Kāna» is the past of “to be”. What follows ends in «-an»: «kāna ṭ-ṭaʿāmu ladhīdhan» (the food was tasty). Feminine: «kānat». Endings: «kuntu» (I was), «kunta» (you, m), «kunti» (you, f), «kunnā» (we), «kānū» (they).',
            '«Кана» — прошедшее от «быть». Следующее слово получает «-ан»: «кана т-таъаму ладизан» («еда была вкусной»). Женский род — «канат». Формы: «кунту» (я был), «кунта» (ты, м), «кунти» (ты, ж), «кунна» (мы), «кану» (они).'),
           table=[[('Who', 'Кто', 'مَنْ'), ('Was', 'Был', 'كَانَ')],
                  [('I', 'я'), 'كُنْتُ'], [('you (m)', 'ты (м)'), 'كُنْتَ'], [('he', 'он'), 'كَانَ'], [('she', 'она'), 'كَانَتْ'], [('we', 'мы'), 'كُنَّا'], [('they', 'они'), 'كَانُوا']],
           ex=[('كَانَ الْجَوُّ جَمِيلًا.', 'kāna l-jawwu jamīlan.', 'The weather was nice.', 'Погода была хорошей.'), ('كُنَّا فِي الْمَطْعَمِ.', 'kunnā fī l-maṭʿami.', 'We were in the restaurant.', 'Мы были в ресторане.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I was in the city”?', 'Как сказать «я был в городе»?'), ['كُنْتُ فِي الْمَدِينَةِ', 'كَانَ فِي الْمَدِينَةِ'], 0),
        mcq(('الطَّعَامُ كَانَ ___.', 'Choose: “delicious”.', 'Выберите: «вкусной».'), ['لَذِيذًا', 'لَذِيذٌ'], 0),
        order(('Put in order: “The evening was enjoyable.”', 'Составьте: «Вечер был приятным».'), ['مُمْتِعَةً', 'كَانَتِ', 'اللَّيْلَةُ'], 'كَانَتِ اللَّيْلَةُ مُمْتِعَةً'),
        gap(('Type: “We ___ at the restaurant” (we were).', 'Впишите: «Мы ___ в ресторане» (были).'), '', 'فِي الْمَطْعَمِ.', ['كُنَّا']),
    ),
    writing(('Write about a day last week: where you were, how it was (five sentences with «kāna / kuntu»).', 'Напишите о дне на прошлой неделе: где вы были, как было (пять предложений с «кана / кунту»).'),
            'كُنْتُ فِي الْمَدِينَةِ أَمْسِ. كَانَ الطَّقْسُ جَمِيلًا. كَانَ الْمَطْعَمُ هَادِئًا. كَانَ الطَّعَامُ لَذِيذًا.',
            [('I used كَانَ with the right ending.', 'Я использовал(а) كَانَ с правильным окончанием.')]),
    homework(('Describe the last holiday you had in six sentences using the past of «to be».', 'Опишите свой последний отпуск шестью предложениями, используя «быть» в прошедшем.')),
], grammar_focus=[('كَانَ and its forms', 'كَانَ и его формы')])

LESSONS = [L1, L2, L3]
