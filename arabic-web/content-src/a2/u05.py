from lib import *

UNIT = unit(
    ('الصِّحَّةُ', 'Health', 'Здоровье'),
    ('The body, feeling ill, at the doctor’s and giving advice with commands.', 'Тело, недомогание, у врача и советы с повелительным наклонением.'),
    [('I can name parts of the body.', 'Я умею назвать части тела.'), ('I can explain a problem to a doctor.', 'Я умею объяснить проблему врачу.'), ('I can give simple advice.', 'Я умею дать простой совет.')],
)

L1 = lesson('a2', 5, 1, ('جِسْمُ الْإِنْسَانِ', 'The body', 'Тело человека'), 45, [
    warmup(('Touch your head, hand, foot: do you know the words in Arabic?', 'Коснитесь головы, руки, ноги: знаете ли вы эти слова по-арабски?')),
    words(
        ('رَأْسٌ', 'raʾsun', 'head', 'голова'), ('وَجْهٌ', 'wajhun', 'face', 'лицо'), ('عَيْنٌ', 'ʿaynun', 'eye', 'глаз'),
        ('أُذُنٌ', 'udhunun', 'ear', 'ухо'), ('أَنْفٌ', 'anfun', 'nose', 'нос'), ('فَمٌ', 'famun', 'mouth', 'рот'),
        ('يَدٌ', 'yadun', 'hand', 'рука'), ('رِجْلٌ', 'rijlun', 'leg, foot', 'нога'), ('ظَهْرٌ', 'ẓahrun', 'back', 'спина'),
        ('بَطْنٌ', 'baṭnun', 'stomach', 'живот'), ('قَلْبٌ', 'qalbun', 'heart', 'сердце'), ('سِنٌّ', 'sinnun', 'tooth', 'зуб'),
    ),
    dialogue(
        ('Karim is not feeling well.', 'Кариму нехорошо.'),
        ('layla', 'مَا بِكَ يَا كَرِيم؟', 'mā bika yā karīm?', 'What is wrong with you, Karim?', 'Что с тобой, Карим?'),
        ('karim', 'عِنْدِي أَلَمٌ فِي رَأْسِي وَفِي ظَهْرِي.', 'ʿindī alamun fī raʾsī wa-fī ẓahrī.', 'I have a pain in my head and in my back.', 'У меня болит голова и спина.'),
        ('layla', 'هَلْ عِنْدَكَ حُمَّى؟', 'hal ʿindaka ḥummā?', 'Do you have a fever?', 'У тебя температура?'),
        ('karim', 'لَا، لَيْسَ عِنْدِي حُمَّى. أَنَا مُتْعَبٌ فَقَطْ.', 'lā, laysa ʿindī ḥummā. anā mutʿabun faqaṭ.', 'No, I do not have a fever. I am just tired.', 'Нет, температуры нет. Я просто устал.'),
    ),
    grammar(
        gp(('«ʿindī alamun fī …» — “I have pain in …”', '«инди аламун фи …» — «у меня болит …»'),
           ('To say something hurts: «ʿindī alamun fī raʾsī» (I have pain in my head). Or «raʾsī yuʾlimunī» (my head hurts me). Body parts with «my»: «raʾsī, yadī, ẓahrī, baṭnī».',
            'Чтобы сказать «болит»: «инди аламун фи расы» («у меня боль в голове»). Или «раʾси юʾлимуни» («голова болит»). Части тела с «мой»: «раʾси, яди, захри, батни».'),
           ex=[('عِنْدِي أَلَمٌ فِي بَطْنِي.', 'ʿindī alamun fī baṭnī.', 'I have a stomach ache.', 'У меня болит живот.'), ('يَدِي تُؤْلِمُنِي.', 'yadī tuʾlimunī.', 'My hand hurts.', 'Рука болит.')]),
    ),
    quiz(
        mcq(('', 'What is «ẓahrun»?', 'Что такое «захрун»?'), ['back', 'stomach', 'ear'], 0),
        mcq(('', 'How do you say “I have a headache”?', 'Как сказать «у меня болит голова»?'), ['عِنْدِي أَلَمٌ فِي رَأْسِي', 'عِنْدِي رَأْسٌ أَلَمٌ'], 0),
        matching(('head', 'رَأْسٌ'), ('hand', 'يَدٌ'), ('heart', 'قَلْبٌ'), ('tooth', 'سِنٌّ')),
        tf('أَنْفٌ يَعْنِي: ear.', '«anfun» means ear.', '«анфун» — «ухо».', False),
    ),
    homework(('Draw a body and label ten parts in Arabic.', 'Нарисуйте тело и подпишите десять частей по-арабски.')),
], grammar_focus=[('Pain: عِنْدِي أَلَمٌ فِي', 'Боль: عِنْدِي أَلَمٌ فِي')])

L2 = lesson('a2', 5, 2, ('عِنْدَ الطَّبِيبِ', 'At the doctor’s', 'У врача'), 45, [
    warmup(('When did you last visit a doctor? What was the reason?', 'Когда вы в последний раз были у врача? По какой причине?')),
    words(
        ('طَبِيبٌ', 'ṭabībun', 'karim', 'врач'), ('مَرِيضٌ', 'marīḍun', 'ill', 'больной'), ('زُكَامٌ', 'zukāmun', 'cold', 'простуда'),
        ('سُعَالٌ', 'suʿālun', 'cough', 'кашель'), ('حُمَّى', 'ḥummā', 'fever', 'температура'), ('دَوَاءٌ', 'dawāʾun', 'medicine', 'лекарство'),
        ('وَصْفَةٌ', 'waṣfatun', 'prescription', 'рецепт'), ('مَوْعِدٌ', 'mawʿidun', 'appointment', 'приём, встреча'), ('مُنْذُ', 'mundhu', 'for, since', 'уже, с'),
        ('يَوْمَيْنِ', 'yawmayni', 'two days', 'два дня'), ('أَشْعُرُ بِ', 'ashʿuru bi', 'I feel', 'я чувствую'), ('تَعْبَانُ', 'taʿbānu', 'tired, unwell', 'уставший'),
    ),
    dialogue(
        ('Daniel visits a doctor.', 'Дэниел у врача.'),
        ('layla', 'مَا الْمُشْكِلَةُ؟', 'mā l-mushkilatu?', 'What is the problem?', 'В чём проблема?'),
        ('daniel', 'عِنْدِي سُعَالٌ وَحُمَّى مُنْذُ يَوْمَيْنِ.', 'ʿindī suʿālun wa-ḥummā mundhu yawmayni.', 'I have had a cough and fever for two days.', 'У меня кашель и температура уже два дня.'),
        ('layla', 'سَأَكْتُبُ لَكَ وَصْفَةً. اِشْرَبْ مَاءً كَثِيرًا.', 'sa-aktubu laka waṣfatan. ishrab māʾan kathīran.', 'I will write you a prescription. Drink a lot of water.', 'Я выпишу вам рецепт. Пейте много воды.'),
        ('daniel', 'شُكْرًا يَا دُكْتُور. مَتَى أَعُودُ؟', 'shukran yā duktūr. matā aʿūdu?', 'Thank you, doctor. When shall I come back?', 'Спасибо, доктор. Когда прийти снова?'),
    ),
    grammar(
        gp(('Commands: advice to a man and to a woman', 'Повелительное наклонение: совет мужчине и женщине'),
           ('The command comes from the present «tashrabu» (you drink): drop «ta-» → «ishrab» (drink!). Feminine adds «-ī»: «ishrabī». Negative: «lā tashrab» (do not drink). Example: «ishrab māʾan» (drink water), «lā taʾkul kathīran» (do not eat a lot).',
            'Команда образуется от «ташрабу» («ты пьёшь»): без «та-» получаем «ишраб» («пей!»). Женский род — «ишраби». Запрет: «ля ташраб». Пример: «ишраб маʾан» («пей воду»), «ля таʾкуль касиран» («не ешь много»).'),
           ex=[('اِشْرَبْ مَاءً.', 'ishrab māʾan.', 'Drink water. (to a man)', 'Пей воду. (мужчине)'), ('لَا تَأْكُلِي كَثِيرًا.', 'lā taʾkulī kathīran.', 'Do not eat a lot. (to a woman)', 'Не ешь много. (женщине)')]),
    ),
    quiz(
        mcq(('', 'How do you say “Drink water!” to a woman?', 'Как сказать «Пей воду!» женщине?'), ['اِشْرَبِي مَاءً', 'اِشْرَبْ مَاءً'], 0),
        mcq(('', 'What is «dawāʾun»?', 'Что такое «даваʾун»?'), ['medicine', 'karim', 'fever'], 0),
        order(('Put in order: “I have a cough and a fever.”', 'Составьте: «У меня кашель и температура».'), ['وَحُمَّى', 'سُعَالٌ', 'عِنْدِي'], 'عِنْدِي سُعَالٌ وَحُمَّى'),
        tf('«lā tashrab» means “do not drink”.', '«lā tashrab» means “do not drink”.', '«ля ташраб» — «не пей».', True),
    ),
    speaking(('Play the patient. Describe your problem aloud.', 'Сыграйте пациента. Опишите проблему вслух.'),
             ('layla', 'مَا الْمُشْكِلَةُ؟', 'mā l-mushkilatu?', 'What is the problem?', 'В чём проблема?', 'عِنْدِي سُعَالٌ مُنْذُ يَوْمَيْنِ.'),
             ('layla', 'هَلْ عِنْدَكَ حُمَّى؟', 'hal ʿindaka ḥummā?', 'Do you have a fever?', 'У вас температура?', 'نَعَمْ، عِنْدِي حُمَّى.')),
    homework(('Write a short dialogue with a doctor (six lines).', 'Напишите короткий диалог с врачом (шесть реплик).')),
], grammar_focus=[('Commands', 'Повелительное наклонение')])

L3 = lesson('a2', 5, 3, ('نَصَائِحُ لِلصِّحَّةِ', 'Health advice', 'Советы для здоровья'), 45, [
    warmup(('Give two pieces of advice for a healthy life in your language.', 'Дайте два совета для здорового образа жизни.')),
    words(
        ('يَجِبُ أَنْ', 'yajibu an', 'one must', 'нужно'), ('يَنْبَغِي أَنْ', 'yanbaghī an', 'one should', 'следует'), ('نَامَ', 'nāma', 'he slept', 'он спал'),
        ('رِيَاضَةٌ', 'riyāḍatun', 'sport, exercise', 'спорт'), ('نَوْمٌ', 'nawmun', 'sleep', 'сон'), ('فَاكِهَةٌ', 'fākihatun', 'fruit', 'фрукты'),
        ('مَاءٌ كَثِيرٌ', 'māʾun kathīrun', 'a lot of water', 'много воды'), ('تَمْشِي', 'tamshī', 'you walk', 'ты ходишь'), ('تَنَامُ', 'tanāmu', 'you sleep', 'ты спишь'),
        ('سِيجَارَةٌ', 'sījāratun', 'cigarette', 'сигарета'), ('صِحِّيٌّ', 'ṣiḥḥiyyun', 'healthy', 'здоровый'), ('مُفِيدٌ', 'mufīdun', 'useful', 'полезный'),
    ),
    dialogue(
        ('The doctor advises Karim.', 'Врач даёт советы Кариму.'),
        ('layla', 'يَجِبُ أَنْ تَنَامَ ثَمَانِيَ سَاعَاتٍ.', 'yajibu an tanāma thamāniya sāʿātin.', 'You must sleep eight hours.', 'Нужно спать восемь часов.'),
        ('karim', 'وَمَاذَا آكُلُ؟', 'wa-mādhā ākulu?', 'And what should I eat?', 'А что мне есть?'),
        ('layla', 'يَنْبَغِي أَنْ تَأْكُلَ فَاكِهَةً وَخُضَارًا.', 'yanbaghī an taʾkula fākihatan wa-khuḍāran.', 'You should eat fruit and vegetables.', 'Следует есть фрукты и овощи.'),
        ('karim', 'وَالرِّيَاضَةُ؟', 'wa-r-riyāḍatu?', 'And sport?', 'А спорт?'),
        ('layla', 'اِمْشِ نِصْفَ سَاعَةٍ كُلَّ يَوْمٍ.', 'imshi niṣfa sāʿatin kulla yawmin.', 'Walk half an hour every day.', 'Ходите полчаса каждый день.'),
    ),
    grammar(
        gp(('يَجِبُ أَنْ / يَنْبَغِي أَنْ', 'يَجِبُ أَنْ / يَنْبَغِي أَنْ'),
           ('«Yajibu an» (must) and «yanbaghī an» (should) are followed by a present verb ending in «-a»: «yajibu an tanāma» (you must sleep). They do not change for person: only the verb after them changes.',
            '«Яджибу ан» («нужно») и «янбаги ан» («следует») + глагол в настоящем на «-а»: «яджибу ан танама» («нужно спать»). Они не меняются по лицам, меняется только глагол.'),
           ex=[('يَجِبُ أَنْ أَشْرَبَ مَاءً.', 'yajibu an ashraba māʾan.', 'I must drink water.', 'Мне нужно пить воду.'), ('يَنْبَغِي أَنْ نَمْشِيَ كُلَّ يَوْمٍ.', 'yanbaghī an namshiya kulla yawmin.', 'We should walk every day.', 'Нам следует ходить каждый день.')]),
    ),
    quiz(
        mcq(('', 'Which means “you should eat fruit”?', 'Что значит «следует есть фрукты»?'), ['يَنْبَغِي أَنْ تَأْكُلَ فَاكِهَةً', 'يَنْبَغِي تَأْكُلُ فَاكِهَةً'], 0),
        mcq(('', 'What is «riyāḍatun»?', 'Что такое «рияда»?'), ['sport', 'sleep', 'water'], 0),
        order(('Put in order: “I must sleep.”', 'Составьте: «Мне нужно спать».'), ['أَنَامَ', 'أَنْ', 'يَجِبُ'], 'يَجِبُ أَنْ أَنَامَ'),
        tf('الرِّيَاضَةُ مُفِيدَةٌ.', 'Sport is useful.', 'Спорт полезен.', True),
    ),
    writing(('Write five pieces of advice for a healthy life with «yajibu an» and «yanbaghī an».', 'Напишите пять советов для здорового образа жизни с «яджибу ан» и «янбаги ан».'),
            'يَجِبُ أَنْ تَنَامَ مُبَكِّرًا. يَنْبَغِي أَنْ تَشْرَبَ مَاءً كَثِيرًا. يَجِبُ أَنْ تَمْشِيَ كُلَّ يَوْمٍ.',
            [('I used a verb ending in -a after أَنْ.', 'Я использовал(а) глагол на -а после أَنْ.')]),
    homework(('Make a health poster in Arabic with seven pieces of advice.', 'Сделайте плакат о здоровье по-арабски с семью советами.')),
], grammar_focus=[('يَجِبُ أَنْ + verb', 'يَجِبُ أَنْ + глагол')])

LESSONS = [L1, L2, L3]
