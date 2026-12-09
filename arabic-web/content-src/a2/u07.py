from lib import *

UNIT = unit(
    ('قِصَصٌ وَذِكْرَيَاتٌ', 'Stories and memories', 'Истории и воспоминания'),
    ('Telling a story in the past with he / she / they, “when”, “because” and memories.', 'Рассказ в прошедшем времени (он / она / они), «когда», «потому что» и воспоминания.'),
    [('I can tell a short story in the past.', 'Я умею рассказать короткую историю в прошедшем.'), ('I can use “when”, “because” and “then”.', 'Я умею использовать «когда», «потому что» и «потом».'), ('I can talk about my childhood.', 'Я умею рассказывать о детстве.')],
)

L1 = lesson('a2', 7, 1, ('قِصَّةُ الْأَمْسِ', 'A story from yesterday', 'История вчерашнего дня'), 45, [
    warmup(('Tell in your language what happened yesterday evening.', 'Расскажите по-русски, что произошло вчера вечером.')),
    words(
        ('ثُمَّ', 'thumma', 'then', 'потом'), ('بَعْدَ ذٰلِكَ', 'baʿda dhālika', 'after that', 'после этого'), ('فِي الْبِدَايَةِ', 'fī l-bidāyati', 'at first', 'сначала'),
        ('أَخِيرًا', 'akhīran', 'finally', 'наконец'), ('خَرَجَ', 'kharaja', 'he went out', 'он вышел'), ('رَجَعَ', 'rajaʿa', 'he returned', 'он вернулся'),
        ('وَصَلَ', 'waṣala', 'he arrived', 'он прибыл'), ('رَأَى', 'raʾā', 'he saw', 'он увидел'), ('سَمِعَ', 'samiʿa', 'he heard', 'он услышал'),
        ('قَالَ', 'qāla', 'he said', 'он сказал'), ('جَلَسَ', 'jalasa', 'he sat', 'он сел'), ('فَجْأَةً', 'fajʾatan', 'suddenly', 'вдруг'),
    ),
    dialogue(
        ('Anna tells Layla what happened on the way to work.', 'Анна рассказывает Лейле, что случилось по дороге на работу.'),
        ('anna', 'خَرَجْتُ مِنَ الْبَيْتِ مُبَكِّرًا، ثُمَّ وَصَلْتُ إِلَى الْمَحَطَّةِ.', 'kharajtu mina l-bayti mubakkiran, thumma waṣaltu ilā l-maḥaṭṭati.', 'I left the house early, then I arrived at the stop.', 'Я вышла из дома рано, потом дошла до остановки.'),
        ('layla', 'وَمَاذَا حَدَثَ؟', 'wa-mādhā ḥadatha?', 'And what happened?', 'И что случилось?'),
        ('anna', 'فَجْأَةً سَمِعْتُ صَوْتًا. كَانَ الْقِطُّ يَجْلِسُ عَلَى الْحَقِيبَةِ!', 'fajʾatan samiʿtu ṣawtan. kāna l-qiṭṭu yajlisu ʿalā l-ḥaqībati!', 'Suddenly I heard a sound. The cat was sitting on my bag!', 'Вдруг я услышала звук. Кот сидел на моей сумке!'),
        ('layla', 'ذٰلِكَ زَيْتُون! كَانَ يَتْبَعُكِ!', 'dhālika zaytūn! kāna yatbaʿuki!', 'That is Zaytun! He was following you!', 'Это Зайтун! Он шёл за тобой!'),
    ),
    grammar(
        gp(('Past tense: he / she / they', 'Прошедшее: он / она / они'),
           ('He: «kataba», she: «katabat», they (m): «katabū», they (f): «katabna», we: «katabnā». The verb comes first and does not change for the number of the noun that follows: «kharaja r-rijālu» (the men went out).',
            'Он: «катаба», она: «катабат», они (м): «катабу», они (ж): «катабна», мы: «катабна». Глагол стоит первым и не меняется по числу следующего существительного: «хараджа р-риджалю» («мужчины вышли»).'),
           table=[[('Who', 'Кто', 'مَنْ'), ('Verb', 'Глагол', 'فِعْل')],
                  [('he', 'он'), 'خَرَجَ'], [('she', 'она'), 'خَرَجَتْ'], [('they (m)', 'они (м)'), 'خَرَجُوا'], [('we', 'мы'), 'خَرَجْنَا']],
           ex=[('وَصَلَ كَرِيم أَمْسِ.', 'waṣala karīm amsi.', 'Karim arrived yesterday.', 'Карим приехал вчера.'), ('خَرَجُوا مِنَ الْمَطْعَمِ.', 'kharajū mina l-maṭʿami.', 'They left the restaurant.', 'Они вышли из ресторана.')]),
    ),
    quiz(
        mcq(('', 'Past of “they (m) went out”?', 'Прошедшее «они (м) вышли»?'), ['خَرَجُوا', 'خَرَجَ'], 0),
        mcq(('', 'What is «fajʾatan»?', 'Что такое «фаджатан»?'), ['suddenly', 'finally', 'then'], 0),
        order(('Put in order: “She arrived at the stop.”', 'Составьте: «Она пришла на остановку».'), ['إِلَى الْمَحَطَّةِ', 'وَصَلَتْ'], 'وَصَلَتْ إِلَى الْمَحَطَّةِ'),
        tf('«thumma» means “then”.', '«thumma» means “then”.', '«сумма» — «потом».', True),
    ),
    reading(
        'فِي الْبِدَايَةِ خَرَجَ الْوَلَدُ مِنَ الْبَيْتِ. ثُمَّ رَأَى قِطًّا صَغِيرًا. جَلَسَ مَعَهُ فِي الْحَدِيقَةِ. أَخِيرًا رَجَعَ إِلَى الْبَيْتِ.',
        'fī l-bidāyati kharaja l-waladu mina l-bayti. thumma raʾā qiṭṭan ṣaghīran. jalasa maʿahu fī l-ḥadīqati. akhīran rajaʿa ilā l-bayti.',
        ('At first the boy left the house. Then he saw a little cat. He sat with it in the park. Finally he returned home.', 'Сначала мальчик вышел из дома. Потом увидел маленького кота. Сел с ним в парке. В конце вернулся домой.'),
        questions=[tf('الْوَلَدُ رَأَى كَلْبًا.', 'The boy saw a dog.', 'Мальчик увидел собаку.', False)]),
    homework(('Write a six-sentence story about yesterday with «fī l-bidāya, thumma, akhīran».', 'Напишите историю из шести предложений о вчерашнем дне с «фи ль-бидая, сумма, ахиран».')),
], grammar_focus=[('Past: he, she, they, we', 'Прошедшее: он, она, они, мы')])

L2 = lesson('a2', 7, 2, ('لِأَنَّ وَعِنْدَمَا', 'Because and when', 'Потому что и когда'), 45, [
    warmup(('Finish in your language: “I stayed at home because …”.', 'Закончите: «Я остался дома, потому что …».')),
    words(
        ('لِأَنَّ', 'li-anna', 'because', 'потому что'), ('عِنْدَمَا', 'ʿindamā', 'when', 'когда'), ('لِذٰلِكَ', 'li-dhālika', 'therefore', 'поэтому'),
        ('حَزِينٌ', 'ḥazīnun', 'sad', 'грустный'), ('سَعِيدٌ', 'saʿīdun', 'happy', 'счастливый'), ('غَاضِبٌ', 'ghāḍibun', 'angry', 'сердитый'),
        ('خَائِفٌ', 'khāʾifun', 'afraid', 'испуганный'), ('مُتْعَبٌ', 'mutʿabun', 'tired', 'уставший'), ('نَسِيتُ', 'nasītu', 'I forgot', 'я забыл'),
        ('وَجَدْتُ', 'wajadtu', 'I found', 'я нашёл'), ('ضَاعَ', 'ḍāʿa', 'it got lost', 'пропало'), ('حَقِيبَتِي', 'ḥaqībatī', 'my bag', 'моя сумка'),
    ),
    dialogue(
        ('Daniel explains why he was late.', 'Дэниел объясняет, почему опоздал.'),
        ('layla', 'لِمَاذَا تَأَخَّرْتَ يَا دَانِيَال؟', 'li-mādhā taʾakhkharta yā dāniyāl?', 'Why were you late, Daniel?', 'Почему ты опоздал, Дэниел?'),
        ('daniel', 'تَأَخَّرْتُ لِأَنَّ حَقِيبَتِي ضَاعَتْ.', 'taʾakhkhartu li-anna ḥaqībatī ḍāʿat.', 'I was late because my bag got lost.', 'Я опоздал, потому что пропала моя сумка.'),
        ('layla', 'وَهَلْ وَجَدْتَهَا؟', 'wa-hal wajadtahā?', 'And did you find it?', 'И ты нашёл её?'),
        ('daniel', 'نَعَمْ، عِنْدَمَا رَجَعْتُ إِلَى الْمَقْهَى وَجَدْتُهَا. كُنْتُ سَعِيدًا جِدًّا!', 'naʿam, ʿindamā rajaʿtu ilā l-maqhā wajadtuhā. kuntu saʿīdan jiddan!', 'Yes, when I went back to the café I found it. I was very happy!', 'Да, когда я вернулся в кафе, я нашёл её. Я был очень счастлив!'),
    ),
    grammar(
        gp(('لِأَنَّ and عِنْدَمَا', 'لِأَنَّ и عِنْدَمَا'),
           ('«Li-anna» (because) is followed by a noun with «-a» or a pronoun ending: «li-annahu mutʿabun» (because he is tired). «ʿIndamā» (when) is followed by a past verb: «ʿindamā wajadtuhā» (when I found it).',
            '«Ли-анна» («потому что») + слово с «-а» или местоименное окончание: «ли-аннаху мутъабун» («потому что он устал»). «Индама» («когда») + глагол в прошедшем: «индама ваджадтуха» («когда я нашёл её»).'),
           ex=[('بَقِيتُ فِي الْبَيْتِ لِأَنَّ الْجَوَّ بَارِدٌ.', 'baqītu fī l-bayti li-anna l-jawwa bāridun.', 'I stayed home because the weather is cold.', 'Я остался дома, потому что холодно.'), ('عِنْدَمَا وَصَلْتُ، كَانَ الْجَمِيعُ هُنَاكَ.', 'ʿindamā waṣaltu, kāna l-jamīʿu hunāka.', 'When I arrived, everyone was there.', 'Когда я пришёл, все были там.')]),
    ),
    quiz(
        mcq(('', 'Which means “because”?', 'Что значит «потому что»?'), ['لِأَنَّ', 'عِنْدَمَا'], 0),
        mcq(('', 'Which means “when” (+ past)?', 'Что значит «когда» (+ прошедшее)?'), ['عِنْدَمَا', 'لِذٰلِكَ'], 0),
        order(('Put in order: “I was late because I was tired.”', 'Составьте: «Я опоздал, потому что устал».'), ['مُتْعَبًا', 'لِأَنِّي', 'كُنْتُ', 'تَأَخَّرْتُ'], 'تَأَخَّرْتُ لِأَنِّي كُنْتُ مُتْعَبًا'),
        tf('«saʿīdun» means sad.', '«saʿīdun» means “sad”.', '«саидун» — «грустный».', False),
    ),
    speaking(('Explain why you were late. Answer aloud.', 'Объясните, почему вы опоздали. Ответьте вслух.'),
             ('layla', 'لِمَاذَا تَأَخَّرْتَ؟', 'li-mādhā taʾakhkharta?', 'Why were you late?', 'Почему ты опоздал?', 'تَأَخَّرْتُ لِأَنَّ الْحَافِلَةَ تَأَخَّرَتْ.'),
             ('layla', 'كَيْفَ كُنْتَ؟', 'kayfa kunta?', 'How were you?', 'Как ты себя чувствовал?', 'كُنْتُ مُتْعَبًا جِدًّا.')),
    homework(('Write six sentences with «li-anna» and «ʿindamā» about a day when something went wrong.', 'Напишите шесть предложений с «ли-анна» и «индама» о дне, когда что-то пошло не так.')),
], grammar_focus=[('لِأَنَّ؛ عِنْدَمَا', 'لِأَنَّ؛ عِنْدَمَا')])

L3 = lesson('a2', 7, 3, ('أَيَّامُ الطُّفُولَةِ', 'Childhood', 'Детство'), 45, [
    warmup(('What do you remember about your childhood home? Say it in your language.', 'Что вы помните о доме вашего детства?')),
    words(
        ('طُفُولَةٌ', 'ṭufūlatun', 'childhood', 'детство'), ('كُنْتُ أَلْعَبُ', 'kuntu alʿabu', 'I used to play', 'я обычно играл'), ('كَانَ يَذْهَبُ', 'kāna yadhhabu', 'he used to go', 'он обычно ходил'),
        ('جَدَّةٌ', 'jaddatun', 'grandmother', 'бабушка'), ('جَدٌّ', 'jaddun', 'grandfather', 'дедушка'), ('قَرْيَةٌ', 'qaryatun', 'village', 'деревня'),
        ('لُعْبَةٌ', 'luʿbatun', 'toy, game', 'игрушка, игра'), ('صَغِيرًا', 'ṣaghīran', 'as a child (small)', 'маленьким'), ('كُلَّ صَيْفٍ', 'kulla ṣayfin', 'every summer', 'каждое лето'),
        ('أَتَذَكَّرُ', 'atadhakkaru', 'I remember', 'я помню'), ('اِشْتَقْتُ', 'ishtaqtu', 'I missed', 'я скучал'), ('زَمَنٌ', 'zamanun', 'time, era', 'время, эпоха'),
    ),
    dialogue(
        ('Karim recalls his grandparents’ village.', 'Карим вспоминает деревню бабушки и дедушки.'),
        ('anna', 'أَيْنَ كُنْتَ تَعِيشُ وَأَنْتَ صَغِيرٌ؟', 'ayna kunta taʿīshu wa-anta ṣaghīrun?', 'Where did you live when you were small?', 'Где ты жил, когда был маленьким?'),
        ('karim', 'كُنْتُ أَعِيشُ فِي قَرْيَةٍ صَغِيرَةٍ مَعَ جَدِّي وَجَدَّتِي.', 'kuntu aʿīshu fī qaryatin ṣaghīratin maʿa jaddī wa-jaddatī.', 'I used to live in a small village with my grandparents.', 'Я жил в маленькой деревне с дедушкой и бабушкой.'),
        ('anna', 'مَاذَا كُنْتَ تَفْعَلُ هُنَاكَ؟', 'mādhā kunta tafʿalu hunāka?', 'What did you used to do there?', 'Что ты там делал?'),
        ('karim', 'كُنْتُ أَلْعَبُ فِي الْحَقْلِ، وَكَانَتْ جَدَّتِي تَطْبُخُ لَنَا كُلَّ يَوْمٍ.', 'kuntu alʿabu fī l-ḥaqli, wa-kānat jaddatī taṭbukhu lanā kulla yawmin.', 'I used to play in the field, and my grandmother used to cook for us every day.', 'Я играл в поле, а бабушка готовила нам каждый день.'),
    ),
    grammar(
        gp(('Habit in the past: كَانَ + present verb', 'Привычка в прошлом: كَانَ + настоящее'),
           ('To say “used to”, put «kāna» in the right person form before a present verb: «kuntu alʿabu» (I used to play), «kāna yadhhabu» (he used to go), «kānat taṭbukhu» (she used to cook).',
            'Чтобы сказать «раньше делал», поставьте «кана» в нужной форме перед глаголом настоящего времени: «кунту альабу» («я обычно играл»), «кана ядхабу» («он ходил»), «канат татбуху» («она готовила»).'),
           ex=[('كُنَّا نَسْبَحُ كُلَّ صَيْفٍ.', 'kunnā nasbaḥu kulla ṣayfin.', 'We used to swim every summer.', 'Мы плавали каждое лето.'), ('كَانَ جَدِّي يَقْرَأُ كَثِيرًا.', 'kāna jaddī yaqraʾu kathīran.', 'My grandfather used to read a lot.', 'Мой дедушка много читал.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I used to play”?', 'Как сказать «я раньше играл»?'), ['كُنْتُ أَلْعَبُ', 'أَلْعَبُ كُنْتُ'], 0),
        mcq(('', 'How do you say “she used to cook”?', 'Как сказать «она раньше готовила»?'), ['كَانَتْ تَطْبُخُ', 'كَانَ تَطْبُخُ'], 0),
        order(('Put in order: “We used to swim every summer.”', 'Составьте: «Мы плавали каждое лето».'), ['كُلَّ صَيْفٍ', 'نَسْبَحُ', 'كُنَّا'], 'كُنَّا نَسْبَحُ كُلَّ صَيْفٍ'),
        tf('«ṭufūlatun» means childhood.', '«ṭufūlatun» means “childhood”.', '«туфулатун» — «детство».', True),
    ),
    writing(('Write six sentences about your childhood with «kuntu …» and «kāna …».', 'Напишите шесть предложений о своём детстве с «кунту …» и «кана …».'),
            'كُنْتُ أَعِيشُ فِي قَرْيَةٍ. كُنْتُ أَلْعَبُ فِي الْحَدِيقَةِ. كَانَتْ جَدَّتِي تَطْبُخُ لَنَا. كُنَّا نَسْبَحُ كُلَّ صَيْفٍ.',
            [('I used كَانَ + present for habits.', 'Я использовал(а) كَانَ + настоящее для привычек.')]),
    homework(('Interview an older relative about their childhood and write four sentences.', 'Расспросите старшего родственника о его детстве и напишите четыре предложения.')),
], grammar_focus=[('كَانَ + present', 'كَانَ + настоящее')])

LESSONS = [L1, L2, L3]
