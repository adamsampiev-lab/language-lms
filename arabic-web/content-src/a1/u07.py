from lib import *

UNIT = unit(
    ('وَقْتُ الْفَرَاغِ', 'Free time', 'Свободное время'),
    ('Hobbies, likes and dislikes, weather, negation with «lā» and frequency.', 'Увлечения, нравится и не нравится, погода, отрицание «ля» и частота.'),
    [('I can say what I like and do not like.', 'Я умею сказать, что мне нравится и не нравится.'), ('I can talk about the weather.', 'Я умею говорить о погоде.'), ('I can say how often I do things.', 'Я умею сказать, как часто я что-то делаю.')],
)

L1 = lesson('a1', 7, 1, ('أُحِبُّ الْقِرَاءَةَ', 'I like reading', 'Я люблю читать'), 45, [
    warmup(('What do you like to do in your free time? Say three things.', 'Что вы любите делать в свободное время? Назовите три вещи.')),
    words(
        ('أُحِبُّ', 'uḥibbu', 'I like, I love', 'я люблю'), ('هِوَايَةٌ', 'hiwāyatun', 'hobby', 'увлечение'), ('الْقِرَاءَةُ', 'al-qirāʾatu', 'reading', 'чтение'),
        ('السِّبَاحَةُ', 'as-sibāḥatu', 'swimming', 'плавание'), ('الطَّبْخُ', 'aṭ-ṭabkhu', 'cooking', 'готовка'), ('الرَّسْمُ', 'ar-rasmu', 'drawing', 'рисование'),
        ('الْمَشْيُ', 'al-mashyu', 'walking', 'прогулки'), ('كُرَةُ الْقَدَمِ', 'kuratu l-qadami', 'football', 'футбол'), ('الْمُوسِيقَى', 'al-mūsīqā', 'music', 'музыка'),
        ('السَّفَرُ', 'as-safaru', 'travelling', 'путешествия'), ('كَثِيرًا', 'kathīran', 'a lot', 'много'), ('لَا أُحِبُّ', 'lā uḥibbu', 'I do not like', 'я не люблю'),
    ),
    dialogue(
        ('Karim and Anna talk about hobbies.', 'Карим и Анна говорят об увлечениях.'),
        ('karim', 'مَا هِوَايَتُكِ يَا أَنَّا؟', 'mā hiwāyatuki yā annā?', 'What is your hobby, Anna?', 'Какое у тебя увлечение, Анна?'),
        ('anna', 'أُحِبُّ الْقِرَاءَةَ وَالسِّبَاحَةَ. وَأَنْتَ؟', 'uḥibbu l-qirāʾata wa-s-sibāḥata. wa-anta?', 'I like reading and swimming. And you?', 'Я люблю чтение и плавание. А ты?'),
        ('karim', 'أُحِبُّ كُرَةَ الْقَدَمِ كَثِيرًا، لٰكِنْ لَا أُحِبُّ الطَّبْخَ.', 'uḥibbu kurata l-qadami kathīran, lākin lā uḥibbu ṭ-ṭabkha.', 'I like football a lot, but I do not like cooking.', 'Я очень люблю футбол, но не люблю готовить.'),
        ('anna', 'أَنَا أَيْضًا لَا أُحِبُّ الطَّبْخَ!', 'anā ayḍan lā uḥibbu ṭ-ṭabkha!', 'I do not like cooking either!', 'Я тоже не люблю готовить!'),
    ),
    grammar(
        gp(('أُحِبُّ + noun; negation with لَا', 'أُحِبُّ + слово; отрицание с لَا'),
           ('After «uḥibbu» put the thing with «al-» and the ending «-a»: «uḥibbu l-qirāʾata». To say “not”, put «lā» before a present verb: «lā uḥibbu», «lā aktubu», «lā yaʿmalu».',
            'После «ухиббу» — слово с «аль-» и окончанием «-а»: «ухиббу ль-кираата». Чтобы сказать «не», поставьте «ля» перед глаголом: «ля ухиббу», «ля актубу», «ля яъмалу».'),
           ex=[('أُحِبُّ الْمُوسِيقَى.', 'uḥibbu l-mūsīqā.', 'I like music.', 'Я люблю музыку.'), ('لَا أُحِبُّ السَّفَرَ.', 'lā uḥibbu s-safara.', 'I do not like travelling.', 'Я не люблю путешествовать.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I do not like drawing”?', 'Как сказать «я не люблю рисовать»?'), ['لَا أُحِبُّ الرَّسْمَ', 'أُحِبُّ لَا الرَّسْمَ'], 0),
        mcq(('', 'What is «as-sibāḥatu»?', 'Что такое «ас-сибаху»?'), ['swimming', 'cooking', 'reading'], 0),
        order(('Put in order: “I like reading a lot.”', 'Составьте: «Я очень люблю чтение».'), ['كَثِيرًا', 'الْقِرَاءَةَ', 'أُحِبُّ'], 'أُحِبُّ الْقِرَاءَةَ كَثِيرًا'),
        gap(('Type the word: “___ uḥibbu” (I do not like).', 'Впишите слово: «___ ухиббу» (я не люблю).'), '', 'أُحِبُّ الطَّبْخَ.', ['لَا']),
    ),
    reading(
        'هِوَايَتِي الْقِرَاءَةُ. أَقْرَأُ كُلَّ مَسَاءٍ. أُحِبُّ الْكُتُبَ الْعَرَبِيَّةَ. لَا أُحِبُّ كُرَةَ الْقَدَمِ، لٰكِنْ أُحِبُّ الْمَشْيَ فِي الْحَدِيقَةِ.',
        'hiwāyatī l-qirāʾatu. aqraʾu kulla masāʾin. uḥibbu l-kutuba l-ʿarabiyyata. lā uḥibbu kurata l-qadami, lākin uḥibbu l-mashya fī l-ḥadīqati.',
        ('My hobby is reading. I read every evening. I like Arabic books. I do not like football, but I like walking in the park.', 'Моё увлечение — чтение. Я читаю каждый вечер. Я люблю арабские книги. Не люблю футбол, но люблю гулять в парке.'),
        questions=[tf('هُوَ يُحِبُّ كُرَةَ الْقَدَمِ.', 'He likes football.', 'Он любит футбол.', False)]),
    speaking(('Talk about your hobbies aloud.', 'Расскажите вслух о своих увлечениях.'),
             ('karim', 'مَا هِوَايَتُكَ؟', 'mā hiwāyatuka?', 'What is your hobby?', 'Какое у тебя увлечение?', 'أُحِبُّ الْقِرَاءَةَ.'),
             ('karim', 'هَلْ تُحِبُّ الطَّبْخَ؟', 'hal tuḥibbu ṭ-ṭabkha?', 'Do you like cooking?', 'Ты любишь готовить?', 'لَا، لَا أُحِبُّ الطَّبْخَ.')),
    homework(('Write about your hobbies: three things you like and two you do not like.', 'Напишите о своих увлечениях: три вещи, которые нравятся, и две, которые нет.')),
], grammar_focus=[('أُحِبُّ؛ لَا', 'أُحِبُّ؛ لَا')])

L2 = lesson('a1', 7, 2, ('كَيْفَ الطَّقْسُ؟', 'What is the weather like?', 'Какая погода?'), 45, [
    warmup(('What is the weather like today where you are?', 'Какая сегодня погода у вас?')),
    words(
        ('الطَّقْسُ', 'aṭ-ṭaqsu', 'the weather', 'погода'), ('حَارٌّ', 'ḥārrun', 'hot', 'жаркий'), ('بَارِدٌ', 'bāridun', 'cold', 'холодный'),
        ('جَمِيلٌ', 'jamīlun', 'beautiful, nice', 'красивый, приятный'), ('مُشْمِسٌ', 'mushmisun', 'sunny', 'солнечный'), ('مُمْطِرٌ', 'mumṭirun', 'rainy', 'дождливый'),
        ('الشَّمْسُ', 'ash-shamsu', 'the sun', 'солнце'), ('الْمَطَرُ', 'al-maṭaru', 'the rain', 'дождь'), ('الثَّلْجُ', 'ath-thalju', 'the snow', 'снег'),
        ('الصَّيْفُ', 'aṣ-ṣayfu', 'summer', 'лето'), ('الشِّتَاءُ', 'ash-shitāʾu', 'winter', 'зима'), ('الرَّبِيعُ', 'ar-rabīʿu', 'spring', 'весна'), ('الْخَرِيفُ', 'al-kharīfu', 'autumn', 'осень'),
    ),
    dialogue(
        ('Daniel and Layla at the café window.', 'Дэниел и Лейла у окна кафе.'),
        ('daniel', 'كَيْفَ الطَّقْسُ الْيَوْمَ؟', 'kayfa ṭ-ṭaqsu l-yawma?', 'How is the weather today?', 'Какая сегодня погода?'),
        ('layla', 'الطَّقْسُ جَمِيلٌ وَمُشْمِسٌ.', 'aṭ-ṭaqsu jamīlun wa-mushmisun.', 'The weather is nice and sunny.', 'Погода хорошая и солнечная.'),
        ('daniel', 'فِي لَنْدَن الطَّقْسُ بَارِدٌ وَمُمْطِرٌ.', 'fī landan aṭ-ṭaqsu bāridun wa-mumṭirun.', 'In London the weather is cold and rainy.', 'В Лондоне погода холодная и дождливая.'),
        ('layla', 'أُحِبُّ الصَّيْفَ، لٰكِنْ لَا أُحِبُّ الطَّقْسَ الْحَارَّ.', 'uḥibbu ṣ-ṣayfa, lākin lā uḥibbu ṭ-ṭaqsa l-ḥārra.', 'I like summer, but I do not like hot weather.', 'Я люблю лето, но не люблю жару.'),
    ),
    grammar(
        gp(('Adjectives after the noun', 'Прилагательные после существительного'),
           ('The adjective comes after the noun and copies «al-»: «aṭ-ṭaqsu l-ḥārru» (the hot weather) but «aṭ-ṭaqsu ḥārrun» (the weather is hot). With «al-» on both words it is a phrase; with «al-» only on the noun it is a sentence.',
            'Прилагательное стоит после существительного и повторяет «аль-»: «ат-таксу ль-харру» (жаркая погода), но «ат-таксу харрун» (погода жаркая). «Аль-» на обоих словах — словосочетание, только на существительном — предложение.'),
           ex=[('الصَّيْفُ حَارٌّ.', 'aṣ-ṣayfu ḥārrun.', 'Summer is hot.', 'Лето жаркое.'), ('الشِّتَاءُ الْبَارِدُ طَوِيلٌ.', 'ash-shitāʾu l-bāridu ṭawīlun.', 'The cold winter is long.', 'Холодная зима длинная.')]),
    ),
    quiz(
        mcq(('', 'Which means “The weather is cold”?', 'Какое значит «Погода холодная»?'), ['الطَّقْسُ بَارِدٌ', 'الطَّقْسُ الْبَارِدُ'], 0),
        mcq(('', 'What is «ash-shitāʾu»?', 'Что такое «аш-ситау»?'), ['winter', 'summer', 'spring'], 0),
        order(('Put in order: “Summer is hot.”', 'Составьте: «Лето жаркое».'), ['حَارٌّ', 'الصَّيْفُ'], 'الصَّيْفُ حَارٌّ'),
        tf('الشَّمْسُ فِي الشِّتَاءِ حَارَّةٌ جِدًّا.', 'The sun is very hot in winter.', 'Зимой солнце очень жаркое.', False),
    ),
    listening(
        'الْيَوْمَ الطَّقْسُ مُمْطِرٌ وَبَارِدٌ. لَا أَذْهَبُ إِلَى الْحَدِيقَةِ. أَقْرَأُ كِتَابًا فِي الْبَيْتِ.',
        ('الطَّقْسُ', 'The weather', 'Погода'),
        [mcq(('', 'What does he do today?', 'Что он делает сегодня?'), ['reads at home', 'goes to the park', 'swims'], 0)]),
    homework(('Describe the weather in the four seasons of your country (four sentences).', 'Опишите погоду в четыре сезона вашей страны (четыре предложения).')),
], grammar_focus=[('Noun + adjective', 'Существительное + прилагательное')])

L3 = lesson('a1', 7, 3, ('كَمْ مَرَّةً؟', 'How often?', 'Как часто?'), 45, [
    warmup(('How often do you read? Every day, sometimes, never?', 'Как часто вы читаете? Каждый день, иногда, никогда?')),
    words(
        ('دَائِمًا', 'dāʾiman', 'always', 'всегда'), ('غَالِبًا', 'ghāliban', 'often', 'часто'), ('أَحْيَانًا', 'aḥyānan', 'sometimes', 'иногда'),
        ('نَادِرًا', 'nādiran', 'rarely', 'редко'), ('أَبَدًا', 'abadan', 'never (with lā)', 'никогда (с «ля»)'), ('مَرَّةً', 'marratan', 'once, one time', 'раз'),
        ('كُلَّ أُسْبُوعٍ', 'kulla usbūʿin', 'every week', 'каждую неделю'), ('نَحْنُ', 'naḥnu', 'we', 'мы'), ('نَلْعَبُ', 'nalʿabu', 'we play', 'мы играем'),
        ('هُمْ', 'hum', 'they (m)', 'они'), ('يَلْعَبُونَ', 'yalʿabūna', 'they play', 'они играют'), ('نَذْهَبُ', 'nadhhabu', 'we go', 'мы идём'),
    ),
    dialogue(
        ('Karim and Daniel talk about football.', 'Карим и Дэниел говорят о футболе.'),
        ('karim', 'كَمْ مَرَّةً تَلْعَبُ كُرَةَ الْقَدَمِ؟', 'kam marratan talʿabu kurata l-qadami?', 'How often do you play football?', 'Как часто ты играешь в футбол?'),
        ('daniel', 'أَلْعَبُ مَرَّتَيْنِ كُلَّ أُسْبُوعٍ.', 'alʿabu marratayni kulla usbūʿin.', 'I play twice a week.', 'Я играю два раза в неделю.'),
        ('karim', 'نَحْنُ نَلْعَبُ غَالِبًا يَوْمَ الْجُمُعَةِ.', 'naḥnu nalʿabu ghāliban yawma l-jumuʿati.', 'We often play on Fridays.', 'Мы часто играем в пятницу.'),
        ('daniel', 'مُمْتَاز! أَنَا أَيْضًا أَذْهَبُ مَعَكُمْ.', 'mumtāz! anā ayḍan adhhabu maʿakum.', 'Great! I will also go with you.', 'Отлично! Я тоже пойду с вами.'),
    ),
    grammar(
        gp(('Plural: «we» and «they»', 'Множественное число: «мы» и «они»'),
           ('«Naḥnu» (we) uses the prefix «na-»: «naktubu». «Hum» (they, men) uses «ya-…-ūna»: «yaktubūna». Frequency words come after the verb: «aqraʾu dāʾiman». For “never”: «lā aqraʾu abadan».',
            '«Нахну» (мы) — приставка «на-»: «нактубу». «Хум» (они, мужчины) — «я-…-уна»: «яктубуна». Слова частоты стоят после глагола: «акрау даиман». «Никогда»: «ля акрау абадан».'),
           table=[[('Who', 'Кто', 'مَنْ'), ('Verb', 'Глагол', 'فِعْل')],
                  [('we', 'мы'), 'نَكْتُبُ'], [('they (m)', 'они (м)'), 'يَكْتُبُونَ']],
           ex=[('نَذْهَبُ إِلَى الْمَسْجِدِ.', 'nadhhabu ilā l-masjidi.', 'We go to the mosque.', 'Мы идём в мечеть.'), ('لَا أَشْرَبُ الْقَهْوَةَ أَبَدًا.', 'lā ashrabu l-qahwata abadan.', 'I never drink coffee.', 'Я никогда не пью кофе.')]),
    ),
    quiz(
        mcq(('', 'How do you say “we play”?', 'Как сказать «мы играем»?'), ['نَلْعَبُ', 'يَلْعَبُونَ', 'أَلْعَبُ'], 0),
        mcq(('', 'What is «dāʾiman»?', 'Что такое «даиман»?'), ['always', 'never', 'rarely'], 0),
        order(('Put in order: “I never drink coffee.”', 'Составьте: «Я никогда не пью кофе».'), ['أَبَدًا', 'الْقَهْوَةَ', 'أَشْرَبُ', 'لَا'], 'لَا أَشْرَبُ الْقَهْوَةَ أَبَدًا'),
        gap(('Type the word: “we go” = ___ ', 'Впишите слово: «мы идём» = ___'), '', 'إِلَى الْمَدْرَسَةِ.', ['نَذْهَبُ']),
    ),
    reading(
        'نَحْنُ نَلْعَبُ كُرَةَ الْقَدَمِ كُلَّ أُسْبُوعٍ. أَحْيَانًا نَذْهَبُ إِلَى الْمَطْعَمِ بَعْدَ اللُّعْبَةِ. أَصْدِقَائِي يَشْرَبُونَ الْعَصِيرَ دَائِمًا.',
        'naḥnu nalʿabu kurata l-qadami kulla usbūʿin. aḥyānan nadhhabu ilā l-maṭʿami baʿda l-luʿbati. aṣdiqāʾī yashrabūna l-ʿaṣīra dāʾiman.',
        ('We play football every week. Sometimes we go to the restaurant after the game. My friends always drink juice.', 'Мы играем в футбол каждую неделю. Иногда мы идём в ресторан после игры. Мои друзья всегда пьют сок.'),
        glossary=[('عَصِيرٌ', 'ʿaṣīrun', 'juice', 'сок'), ('لُعْبَةٌ', 'luʿbatun', 'game', 'игра')],
        questions=[tf('هُمْ يَذْهَبُونَ إِلَى الْمَطْعَمِ دَائِمًا.', 'They always go to the restaurant.', 'Они всегда ходят в ресторан.', False)]),
    writing(('Write four sentences about how often you do things (always, often, sometimes, never).', 'Напишите четыре предложения о том, как часто вы что-то делаете (всегда, часто, иногда, никогда).'),
            'أَقْرَأُ دَائِمًا. أَمْشِي غَالِبًا. أَطْبُخُ أَحْيَانًا. لَا أَسْبَحُ أَبَدًا.',
            [('I used a frequency word after each verb.', 'Я использовал(а) слово частоты после каждого глагола.')]),
    homework(('Ask three people how often they exercise. Write their answers in Arabic with «yaktubūna / yalʿabūna».', 'Спросите трёх людей, как часто они занимаются спортом. Запишите ответы по-арабски.')),
], grammar_focus=[('نَ and يَ…ونَ; frequency', 'نَ и يَ…ونَ; частота')])

LESSONS = [L1, L2, L3]
