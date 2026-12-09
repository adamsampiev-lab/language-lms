from lib import *

UNIT = unit(
    ('يَوْمِي', 'My day', 'Мой день'),
    ('Daily routine, telling the time, days of the week and the present tense of regular verbs.', 'Распорядок дня, время, дни недели и настоящее время правильных глаголов.'),
    [('I can describe my daily routine.', 'Я умею описать свой распорядок дня.'), ('I can tell the time and name the days.', 'Я умею назвать время и дни недели.'), ('I can use present-tense verbs for I, you, he and she.', 'Я умею употреблять глаголы настоящего времени для я, ты, он, она.')],
)

L1 = lesson('a1', 6, 1, ('أَسْتَيْقِظُ مُبَكِّرًا', 'I wake up early', 'Я встаю рано'), 45, [
    warmup(('What is the first thing you do after you wake up? Say it in your language.', 'Что вы делаете первым делом после пробуждения?')),
    words(
        ('أَسْتَيْقِظُ', 'astayqiẓu', 'I wake up', 'я просыпаюсь'), ('أَشْرَبُ', 'ashrabu', 'I drink', 'я пью'), ('آكُلُ', 'ākulu', 'I eat', 'я ем'),
        ('أَذْهَبُ', 'adhhabu', 'I go', 'я иду'), ('أَعْمَلُ', 'aʿmalu', 'I work', 'я работаю'), ('أَدْرُسُ', 'adrusu', 'I study', 'я учусь'),
        ('أَقْرَأُ', 'aqraʾu', 'I read', 'я читаю'), ('أَكْتُبُ', 'aktubu', 'I write', 'я пишу'), ('أَنَامُ', 'anāmu', 'I sleep', 'я сплю'),
        ('كُلَّ يَوْمٍ', 'kulla yawmin', 'every day', 'каждый день'), ('مُبَكِّرًا', 'mubakkiran', 'early', 'рано'), ('مُتَأَخِّرًا', 'mutaʾakhkhiran', 'late', 'поздно'),
    ),
    dialogue(
        ('Layla and Anna talk about their mornings.', 'Лейла и Анна говорят о своём утре.'),
        ('layla', 'مَتَى تَسْتَيْقِظِينَ يَا أَنَّا؟', 'matā tastayqiẓīna yā annā?', 'When do you wake up, Anna?', 'Когда ты просыпаешься, Анна?'),
        ('anna', 'أَسْتَيْقِظُ مُبَكِّرًا، ثُمَّ أَشْرَبُ الْقَهْوَةَ.', 'astayqiẓu mubakkiran, thumma ashrabu l-qahwata.', 'I wake up early, then I drink coffee.', 'Я просыпаюсь рано, потом пью кофе.'),
        ('layla', 'وَمَاذَا تَفْعَلِينَ بَعْدَ ذٰلِكَ؟', 'wa-mādhā tafʿalīna baʿda dhālika?', 'And what do you do after that?', 'А что ты делаешь потом?'),
        ('anna', 'أَذْهَبُ إِلَى الْجَامِعَةِ وَأَدْرُسُ الْعَرَبِيَّةَ.', 'adhhabu ilā l-jāmiʿati wa-adrusu l-ʿarabiyyata.', 'I go to the university and study Arabic.', 'Я иду в университет и изучаю арабский.'),
    ),
    grammar(
        gp(('Present tense: «a-» for “I”', 'Настоящее время: «а-» для «я»'),
           ('A present verb starts with a prefix that shows who does it: «a-» = I, «ta-» = you, «ya-» = he, «ta-» = she. Example from «kataba» (write): «aktubu» (I write), «taktubu» (you write / she writes), «yaktubu» (he writes).',
            'Глагол в настоящем времени начинается с приставки: «а-» — я, «та-» — ты, «я-» — он, «та-» — она. Например, от «катаба» (писать): «актубу» (я пишу), «тактубу» (ты пишешь / она пишет), «яктубу» (он пишет).'),
           table=[[('Who', 'Кто', 'مَنْ'), ('Verb', 'Глагол', 'فِعْل')],
                  [('I', 'я'), 'أَكْتُبُ'], [('you (m)', 'ты (м)'), 'تَكْتُبُ'], [('you (f)', 'ты (ж)'), 'تَكْتُبِينَ'], [('he', 'он'), 'يَكْتُبُ'], [('she', 'она'), 'تَكْتُبُ']],
           ex=[('أَقْرَأُ كُلَّ يَوْمٍ.', 'aqraʾu kulla yawmin.', 'I read every day.', 'Я читаю каждый день.'), ('هُوَ يَعْمَلُ فِي الْمَكْتَبَةِ.', 'huwa yaʿmalu fī l-maktabati.', 'He works in the bookshop.', 'Он работает в книжном.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I drink tea”?', 'Как сказать «я пью чай»?'), ['أَشْرَبُ الشَّايَ', 'يَشْرَبُ الشَّايَ'], 0),
        mcq(('هُوَ ___ الْعَرَبِيَّةَ.', 'Choose: “he studies”.', 'Выберите: «он изучает».'), ['يَدْرُسُ', 'أَدْرُسُ', 'تَدْرُسِينَ'], 0),
        order(('Put in order: “I wake up early.”', 'Составьте: «Я просыпаюсь рано».'), ['مُبَكِّرًا', 'أَسْتَيْقِظُ'], 'أَسْتَيْقِظُ مُبَكِّرًا'),
        gap(('Type the verb: “I ___ a book” (I read).', 'Впишите глагол: «Я ___ книгу» (читаю).'), '', 'كِتَابًا.', ['أَقْرَأُ']),
    ),
    reading(
        'أَسْتَيْقِظُ كُلَّ يَوْمٍ مُبَكِّرًا. أَشْرَبُ الشَّايَ وَآكُلُ خُبْزًا. ثُمَّ أَذْهَبُ إِلَى الْعَمَلِ. أَعْمَلُ فِي الْمَكْتَبَةِ. أَنَامُ مُتَأَخِّرًا.',
        'astayqiẓu kulla yawmin mubakkiran. ashrabu sh-shāya wa-ākulu khubzan. thumma adhhabu ilā l-ʿamali. aʿmalu fī l-maktabati. anāmu mutaʾakhkhiran.',
        ('I wake up early every day. I drink tea and eat bread. Then I go to work. I work in the bookshop. I sleep late.', 'Я просыпаюсь рано каждый день. Пью чай и ем хлеб. Потом иду на работу. Я работаю в книжном. Я сплю поздно.'),
        glossary=[('عَمَلٌ', 'ʿamalun', 'work', 'работа')],
        questions=[tf('هُوَ يَنَامُ مُبَكِّرًا.', 'He sleeps early.', 'Он спит рано.', False)]),
    speaking(('Describe your morning aloud.', 'Расскажите вслух о своём утре.'),
             ('layla', 'مَتَى تَسْتَيْقِظُ؟', 'matā tastayqiẓu?', 'When do you wake up?', 'Когда ты просыпаешься?', 'أَسْتَيْقِظُ مُبَكِّرًا.'),
             ('layla', 'مَاذَا تَشْرَبُ؟', 'mādhā tashrabu?', 'What do you drink?', 'Что ты пьёшь?', 'أَشْرَبُ الْقَهْوَةَ.')),
    homework(('Write six sentences about your morning with «a-» verbs.', 'Напишите шесть предложений о своём утре с глаголами на «а-».')),
], grammar_focus=[('Present tense: أَ تَ يَ', 'Настоящее время: أَ تَ يَ')])

L2 = lesson('a1', 6, 2, ('مَا السَّاعَةُ؟', 'What time is it?', 'Который час?'), 45, [
    warmup(('What time do you usually have lunch? Say the hour in your language.', 'Во сколько вы обычно обедаете? Назовите час.')),
    words(
        ('السَّاعَةُ', 'as-sāʿatu', 'hour; clock', 'час; часы'), ('مَا السَّاعَةُ؟', 'mā s-sāʿatu?', 'what time is it?', 'который час?'), ('الْوَاحِدَةُ', 'al-wāḥidatu', 'one o’clock', 'час'),
        ('الثَّانِيَةُ', 'ath-thāniyatu', 'two o’clock', 'два часа'), ('الثَّالِثَةُ', 'ath-thālithatu', 'three o’clock', 'три часа'), ('الرَّابِعَةُ', 'ar-rābiʿatu', 'four o’clock', 'четыре часа'),
        ('الْخَامِسَةُ', 'al-khāmisatu', 'five o’clock', 'пять часов'), ('السَّادِسَةُ', 'as-sādisatu', 'six o’clock', 'шесть часов'), ('السَّابِعَةُ', 'as-sābiʿatu', 'seven o’clock', 'семь часов'),
        ('الثَّامِنَةُ', 'ath-thāminatu', 'eight o’clock', 'восемь часов'), ('وَالنِّصْفُ', 'wa-n-niṣfu', 'and a half', 'с половиной'), ('وَالرُّبْعُ', 'wa-r-rubʿu', 'and a quarter', 'и четверть'),
        ('صَبَاحًا', 'ṣabāḥan', 'in the morning', 'утра'), ('مَسَاءً', 'masāʾan', 'in the evening', 'вечера'),
    ),
    dialogue(
        ('Karim and Daniel arrange to meet.', 'Карим и Дэниел договариваются о встрече.'),
        ('daniel', 'مَا السَّاعَةُ الْآنَ يَا كَرِيم؟', 'mā s-sāʿatu l-āna yā karīm?', 'What time is it now, Karim?', 'Который сейчас час, Карим?'),
        ('karim', 'السَّاعَةُ الثَّامِنَةُ وَالنِّصْفُ.', 'as-sāʿatu th-thāminatu wa-n-niṣfu.', 'It is half past eight.', 'Половина девятого.'),
        ('daniel', 'مَتَى نَلْتَقِي؟', 'matā naltaqī?', 'When shall we meet?', 'Когда встретимся?'),
        ('karim', 'السَّاعَةَ الرَّابِعَةَ مَسَاءً فِي الْمَقْهَى.', 'as-sāʿata r-rābiʿata masāʾan fī l-maqhā.', 'At four in the afternoon at the café.', 'В четыре часа дня в кафе.'),
        ('daniel', 'مُمْتَاز! إِلَى اللِّقَاءِ.', 'mumtāz! ilā l-liqāʾi.', 'Excellent! See you.', 'Отлично! До встречи.'),
    ),
    grammar(
        gp(('Telling the time', 'Как назвать время'),
           ('Use «as-sāʿatu» + the ordinal as a woman’s adjective: «as-sāʿatu th-thāminatu» (eight o’clock). Add «wa-n-niṣfu» (half) or «wa-r-rubʿu» (quarter). For “at” a time, the hour takes «-an»: «as-sāʿata r-rābiʿata».',
            'Используйте «ас-саату» + порядковое число в женском роде: «ас-саату с-саминату» (восемь часов). Добавьте «ва-н-нисфу» (половина) или «ва-р-рубъу» (четверть). «В» определённое время: час получает «-а» («ас-саата р-рабиъата»).'),
           ex=[('السَّاعَةُ الْوَاحِدَةُ.', 'as-sāʿatu l-wāḥidatu.', 'It is one o’clock.', 'Час дня.'), ('السَّاعَةُ السَّادِسَةُ وَالرُّبْعُ.', 'as-sāʿatu s-sādisatu wa-r-rubʿu.', 'It is a quarter past six.', 'Четверть седьмого.')]),
    ),
    quiz(
        mcq(('', 'What is «as-sāʿatu l-khāmisatu»?', 'Что такое «ас-саату ль-хамисату»?'), ['five o’clock', 'six o’clock', 'three o’clock'], 0),
        mcq(('', 'How do you say “half past seven”?', 'Как сказать «половина восьмого»?'), ['السَّاعَةُ السَّابِعَةُ وَالنِّصْفُ', 'السَّاعَةُ الثَّامِنَةُ وَالرُّبْعُ'], 0),
        order(('Put in order: “What time is it?”', 'Составьте: «Который час?»'), ['السَّاعَةُ؟', 'مَا'], 'مَا السَّاعَةُ؟'),
        tf('السَّاعَةُ الثَّانِيَةُ يَعْنِي: two o’clock.', '«as-sāʿatu th-thāniyatu» is two o’clock.', '«ас-саату с-санийату» — два часа.', True),
    ),
    listening(
        'السَّاعَةُ الْآنَ السَّابِعَةُ وَالنِّصْفُ. أَسْتَيْقِظُ فِي السَّاعَةِ السَّادِسَةِ، وَأَذْهَبُ إِلَى الْعَمَلِ فِي السَّاعَةِ الثَّامِنَةِ.',
        ('مَا السَّاعَةُ؟', 'What time is it?', 'Который час?'),
        [mcq(('', 'When does he go to work?', 'Когда он идёт на работу?'), ['at eight', 'at seven', 'at six'], 0)]),
    homework(('Write your daily schedule with five times: «as-sāʿatu …» and an activity.', 'Напишите ваш распорядок дня с пятью временами: «ас-саату …» и дело.')),
], grammar_focus=[('Telling the time', 'Время')])

L3 = lesson('a1', 6, 3, ('أَيَّامُ الْأُسْبُوعِ', 'Days of the week', 'Дни недели'), 45, [
    warmup(('What is your favourite day of the week? Why?', 'Какой ваш любимый день недели? Почему?')),
    words(
        ('يَوْمٌ', 'yawmun', 'day', 'день'), ('أُسْبُوعٌ', 'usbūʿun', 'week', 'неделя'), ('الْأَحَدُ', 'al-aḥadu', 'Sunday', 'воскресенье'),
        ('الِاثْنَيْنِ', 'al-ithnayni', 'Monday', 'понедельник'), ('الثُّلَاثَاءُ', 'ath-thulāthāʾu', 'Tuesday', 'вторник'), ('الْأَرْبِعَاءُ', 'al-arbiʿāʾu', 'Wednesday', 'среда'),
        ('الْخَمِيسُ', 'al-khamīsu', 'Thursday', 'четверг'), ('الْجُمُعَةُ', 'al-jumuʿatu', 'Friday', 'пятница'), ('السَّبْتُ', 'as-sabtu', 'Saturday', 'суббота'),
        ('الْيَوْمَ', 'al-yawma', 'today', 'сегодня'), ('غَدًا', 'ghadan', 'tomorrow', 'завтра'), ('أَمْسِ', 'amsi', 'yesterday', 'вчера'),
    ),
    dialogue(
        ('Layla and Anna plan their week.', 'Лейла и Анна планируют неделю.'),
        ('layla', 'مَا الْيَوْمُ يَا أَنَّا؟', 'mā l-yawmu yā annā?', 'What day is it today, Anna?', 'Какой сегодня день, Анна?'),
        ('anna', 'الْيَوْمَ يَوْمُ الْأَرْبِعَاءِ.', 'al-yawma yawmu l-arbiʿāʾi.', 'Today is Wednesday.', 'Сегодня среда.'),
        ('layla', 'وَمَاذَا تَفْعَلِينَ غَدًا؟', 'wa-mādhā tafʿalīna ghadan?', 'And what are you doing tomorrow?', 'А что ты делаешь завтра?'),
        ('anna', 'غَدًا أَدْرُسُ الْعَرَبِيَّةَ. وَيَوْمَ الْجُمُعَةِ أَزُورُ صَدِيقَتِي.', 'ghadan adrusu l-ʿarabiyyata. wa-yawma l-jumuʿati azūru ṣadīqatī.', 'Tomorrow I study Arabic. On Friday I visit my friend.', 'Завтра я изучаю арабский. В пятницу навещаю подругу.'),
    ),
    grammar(
        gp(('“On” a day: يَوْمَ', '«В» день: يَوْمَ'),
           ('To say “on Friday”, use «yawma l-jumuʿati». «Kulla yawmin» = every day. The Muslim week begins on Sunday («al-aḥad» means “the first”).',
            'Чтобы сказать «в пятницу», используйте «йавма ль-джумуъати». «Кулла яумин» — каждый день. Мусульманская неделя начинается с воскресенья («аль-ахад» — «первый»).'),
           ex=[('يَوْمَ السَّبْتِ أَنَامُ كَثِيرًا.', 'yawma s-sabti anāmu kathīran.', 'On Saturday I sleep a lot.', 'В субботу я много сплю.'), ('أَدْرُسُ يَوْمَ الِاثْنَيْنِ.', 'adrusu yawma l-ithnayni.', 'I study on Monday.', 'Я учусь в понедельник.')]),
    ),
    quiz(
        mcq(('', 'What is «al-jumuʿatu»?', 'Что такое «аль-джумуъату»?'), ['Friday', 'Thursday', 'Saturday'], 0),
        mcq(('', 'What is «ghadan»?', 'Что такое «гадан»?'), ['tomorrow', 'yesterday', 'today'], 0),
        order(('Put in order: “Today is Wednesday.”', 'Составьте: «Сегодня среда».'), ['الْأَرْبِعَاءِ', 'يَوْمُ', 'الْيَوْمَ'], 'الْيَوْمَ يَوْمُ الْأَرْبِعَاءِ'),
        matching(('Monday', 'الِاثْنَيْنِ'), ('Tuesday', 'الثُّلَاثَاءُ'), ('Thursday', 'الْخَمِيسُ'), ('Friday', 'الْجُمُعَةُ')),
    ),
    reading(
        'يَوْمُ الْجُمُعَةِ يَوْمٌ خَاصٌّ. أَذْهَبُ إِلَى الْمَسْجِدِ، ثُمَّ أَزُورُ أُسْرَتِي. وَيَوْمَ السَّبْتِ أَقْرَأُ كِتَابًا فِي الْحَدِيقَةِ.',
        'yawmu l-jumuʿati yawmun khāṣṣun. adhhabu ilā l-masjidi, thumma azūru usratī. wa-yawma s-sabti aqraʾu kitāban fī l-ḥadīqati.',
        ('Friday is a special day. I go to the mosque, then I visit my family. And on Saturday I read a book in the park.', 'Пятница — особенный день. Я иду в мечеть, потом навещаю семью. А в субботу читаю книгу в парке.'),
        glossary=[('خَاصٌّ', 'khāṣṣun', 'special', 'особенный'), ('أُسْرَةٌ', 'usratun', 'family', 'семья')],
        questions=[tf('يَقْرَأُ يَوْمَ الْجُمُعَةِ.', 'He reads on Friday.', 'Он читает в пятницу.', False)]),
    writing(('Write what you do on three different days.', 'Напишите, что вы делаете в три разных дня.'),
            'يَوْمَ الِاثْنَيْنِ أَعْمَلُ. يَوْمَ الْخَمِيسِ أَدْرُسُ. يَوْمَ الْجُمُعَةِ أَزُورُ أُسْرَتِي.',
            [('I used يَوْمَ before each day.', 'Я использовал(а) يَوْمَ перед каждым днём.')]),
    homework(('Write your week plan in Arabic: seven days, one activity each.', 'Составьте план недели по-арабски: семь дней, по одному делу.')),
], grammar_focus=[('Days; يَوْمَ', 'Дни; يَوْمَ')])

LESSONS = [L1, L2, L3]
