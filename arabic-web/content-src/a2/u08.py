from lib import *

UNIT = unit(
    ('خُطَطٌ وَأَحْلَامٌ', 'Plans and dreams', 'Планы и мечты'),
    ('Making plans and invitations, “if”, hopes and a review of A2.', 'Планы и приглашения, «если», надежды и повторение A2.'),
    [('I can invite someone and accept or refuse.', 'Я умею пригласить и принять приглашение или отказаться.'), ('I can use “if” for real situations.', 'Я умею использовать «если» для реальных ситуаций.'), ('I can talk about my dreams and goals.', 'Я умею говорить о мечтах и целях.')],
)

L1 = lesson('a2', 8, 1, ('دَعْوَةٌ', 'An invitation', 'Приглашение'), 45, [
    warmup(('How do you invite a friend to dinner in your language? And how do you refuse politely?', 'Как вы приглашаете друга на ужин? И как вежливо отказываетесь?')),
    words(
        ('دَعْوَةٌ', 'daʿwatun', 'invitation', 'приглашение'), ('أَدْعُوكَ', 'adʿūka', 'I invite you (m)', 'я приглашаю тебя'), ('حَفْلَةٌ', 'ḥaflatun', 'party', 'вечеринка'),
        ('عَشَاءٌ', 'ʿashāʾun', 'dinner', 'ужин'), ('تَعَالَ', 'taʿāla', 'come! (to a man)', 'приходи!'), ('بِكُلِّ سُرُورٍ', 'bi-kulli surūrin', 'with pleasure', 'с удовольствием'),
        ('لِلْأَسَفِ', 'lil-asafi', 'unfortunately', 'к сожалению'), ('مَشْغُولٌ', 'mashghūlun', 'busy', 'занят'), ('مَعْذِرَةً', 'maʿdhiratan', 'sorry, excuse me', 'извините'),
        ('يَوْمُ مِيلَادٍ', 'yawmu mīlādin', 'birthday', 'день рождения'), ('مُنَاسَبَةٌ', 'munāsabatun', 'occasion', 'случай, повод'), ('أَرَاكَ', 'arāka', 'I will see you', 'увижу тебя'),
    ),
    dialogue(
        ('Layla invites Anna to dinner.', 'Лейла приглашает Анну на ужин.'),
        ('layla', 'أَدْعُوكِ إِلَى عَشَاءٍ يَوْمَ الْجُمُعَةِ.', 'adʿūki ilā ʿashāʾin yawma l-jumuʿati.', 'I invite you to dinner on Friday.', 'Приглашаю тебя на ужин в пятницу.'),
        ('anna', 'بِكُلِّ سُرُورٍ! فِي أَيِّ سَاعَةٍ؟', 'bi-kulli surūrin! fī ayyi sāʿatin?', 'With pleasure! At what time?', 'С удовольствием! В котором часу?'),
        ('layla', 'فِي السَّاعَةِ السَّابِعَةِ مَسَاءً.', 'fī s-sāʿati s-sābiʿati masāʾan.', 'At seven in the evening.', 'В семь вечера.'),
        ('anna', 'رَائِعٌ. هَلْ آخُذُ شَيْئًا مَعِي؟', 'rāʾiʿun. hal ākhudhu shayʾan maʿī?', 'Great. Shall I bring something?', 'Здорово. Мне что-нибудь принести?'),
        ('layla', 'لَا، فَقَطْ تَعَالَيْ!', 'lā, faqaṭ taʿālay!', 'No, just come!', 'Нет, просто приходи!'),
    ),
    grammar(
        gp(('Accepting and refusing politely', 'Принять и отказаться вежливо'),
           ('Accept: «bi-kulli surūrin», «shukran, sa-aḥḍuru» (I will come). Refuse politely: «lil-asafi, anā mashghūlun» (unfortunately I am busy), «maʿdhiratan, lā astaṭīʿu» (sorry, I cannot).',
            'Принять: «би-кулли сурурин», «шукран, са-ахдуру» («я приду»). Вежливо отказать: «лиль-асафи, ана машгулун» («к сожалению, я занят»), «маʿзиратан, ля астатиʿу» («извините, не могу»).'),
           ex=[('شُكْرًا، سَأَحْضُرُ.', 'shukran, sa-aḥḍuru.', 'Thank you, I will come.', 'Спасибо, я приду.'), ('لِلْأَسَفِ، لَا أَسْتَطِيعُ.', 'lil-asafi, lā astaṭīʿu.', 'Unfortunately I cannot.', 'К сожалению, не могу.')]),
    ),
    quiz(
        mcq(('', 'Which is polite refusal?', 'Что — вежливый отказ?'), ['لِلْأَسَفِ، لَا أَسْتَطِيعُ', 'بِكُلِّ سُرُورٍ'], 0),
        mcq(('', 'What is «daʿwatun»?', 'Что такое «даʿватун»?'), ['invitation', 'party', 'dinner'], 0),
        order(('Put in order: “I invite you to dinner.”', 'Составьте: «Приглашаю тебя на ужин».'), ['إِلَى عَشَاءٍ', 'أَدْعُوكَ'], 'أَدْعُوكَ إِلَى عَشَاءٍ'),
        tf('«bi-kulli surūrin» means “with pleasure”.', '«bi-kulli surūrin» means “with pleasure”.', '«би-кулли сурурин» — «с удовольствием».', True),
    ),
    speaking(('Accept an invitation, then refuse another one. Answer aloud.', 'Примите приглашение, затем откажитесь от другого. Ответьте вслух.'),
             ('layla', 'أَدْعُوكَ إِلَى الْعَشَاءِ.', 'adʿūka ilā l-ʿashāʾi.', 'I invite you to dinner.', 'Приглашаю тебя на ужин.', 'بِكُلِّ سُرُورٍ، شُكْرًا.'),
             ('layla', 'هَلْ تَأْتِي غَدًا؟', 'hal taʾtī ghadan?', 'Will you come tomorrow?', 'Придёшь завтра?', 'لِلْأَسَفِ، أَنَا مَشْغُولٌ غَدًا.')),
    homework(('Write an invitation to a birthday party and two answers (accept / refuse).', 'Напишите приглашение на день рождения и два ответа (принять / отказать).')),
], grammar_focus=[('Invitations', 'Приглашения')])

L2 = lesson('a2', 8, 2, ('إِذَا…', 'If…', 'Если…'), 45, [
    warmup(('Finish in your language: “If it rains tomorrow, I will …”.', 'Закончите: «Если завтра будет дождь, я …».')),
    words(
        ('إِذَا', 'idhā', 'if (real)', 'если (реальное)'), ('لَوْ', 'law', 'if (unreal)', 'если бы'), ('إِنْ شَاءَ اللّٰهُ', 'in shāʾa llāhu', 'God willing', 'если пожелает Аллах'),
        ('مَطَرٌ', 'maṭarun', 'rain', 'дождь'), ('فَـ', 'fa-', 'then (in the answer)', 'то, тогда'), ('أَبْقَى', 'abqā', 'I stay', 'я останусь'),
        ('أَنْجَحُ', 'anjaḥu', 'I succeed', 'я справлюсь, добьюсь'), ('أَنْجَحْ', 'anjaḥ', 'I succeed (jussive)', 'я справлюсь (усечённое)'), ('أُسَافِرُ', 'usāfiru', 'I travel', 'я путешествую'),
        ('مُذَاكَرَةٌ', 'mudhākaratun', 'revision', 'повторение, подготовка'), ('اِمْتِحَانٌ', 'imtiḥānun', 'exam', 'экзамен'), ('وَقْتٌ فَارِغٌ', 'waqtun fārighun', 'free time', 'свободное время'),
    ),
    dialogue(
        ('Karim and Daniel make plans for the weekend.', 'Карим и Дэниел строят планы на выходные.'),
        ('karim', 'مَاذَا سَتَفْعَلُ غَدًا؟', 'mādhā sa-tafʿalu ghadan?', 'What will you do tomorrow?', 'Что ты будешь делать завтра?'),
        ('daniel', 'إِذَا كَانَ الطَّقْسُ جَمِيلًا، سَأَذْهَبُ إِلَى الْحَدِيقَةِ.', 'idhā kāna ṭ-ṭaqsu jamīlan, sa-adhhabu ilā l-ḥadīqati.', 'If the weather is nice, I will go to the park.', 'Если погода будет хорошей, я пойду в парк.'),
        ('karim', 'وَإِذَا كَانَ مُمْطِرًا؟', 'wa-idhā kāna mumṭiran?', 'And if it is rainy?', 'А если будет дождь?'),
        ('daniel', 'سَأَبْقَى فِي الْبَيْتِ وَأَقْرَأُ، إِنْ شَاءَ اللّٰهُ.', 'sa-abqā fī l-bayti wa-aqraʾu, in shāʾa llāhu.', 'I will stay at home and read, God willing.', 'Я останусь дома и буду читать, если будет на то воля Аллаха.'),
    ),
    grammar(
        gp(('«idhā» + past verb, answer with future', '«идза» + прошедшее, ответ — будущее'),
           ('For real situations use «idhā» + a past verb (even though it talks about the future): «idhā darastu, sa-anjaḥu» (if I study, I will succeed). The answer can begin with «fa-» when it is long.',
            'Для реальных ситуаций: «идза» + глагол в прошедшем (хотя речь о будущем): «идза дарасту, са-анджаху» («если я позанимаюсь, у меня получится»). Длинный ответ можно начать с «фа-».'),
           ex=[('إِذَا دَرَسْتُ، سَأَنْجَحُ.', 'idhā darastu, sa-anjaḥu.', 'If I study, I will succeed.', 'Если буду заниматься, справлюсь.'), ('إِذَا جَاءَ كَرِيم، سَنَذْهَبُ مَعًا.', 'idhā jāʾa karīm, sa-nadhhabu maʿan.', 'If Karim comes, we will go together.', 'Если придёт Карим, мы пойдём вместе.')]),
    ),
    quiz(
        mcq(('', 'Which means “If it rains, I will stay home”?', 'Что значит «Если пойдёт дождь, я останусь дома»?'), ['إِذَا أَمْطَرَتْ، سَأَبْقَى فِي الْبَيْتِ', 'إِذَا سَأَبْقَى، أَمْطَرَتْ'], 0),
        mcq(('', 'What is «in shāʾa llāhu»?', 'Что такое «ин ша Аллах»?'), ['God willing', 'thank you', 'sorry'], 0),
        order(('Put in order: “If I study, I will succeed.”', 'Составьте: «Если я позанимаюсь, у меня получится».'), ['سَأَنْجَحُ', 'دَرَسْتُ', 'إِذَا'], 'إِذَا دَرَسْتُ سَأَنْجَحُ'),
        tf('«law» is used for real situations.', '«law» is used for real situations.', '«лау» используется для реальных ситуаций.', False),
    ),
    listening(
        'إِذَا كَانَ الطَّقْسُ جَمِيلًا غَدًا، سَنَذْهَبُ إِلَى الْبَحْرِ. وَإِذَا كَانَ بَارِدًا، سَنَبْقَى فِي الْمَقْهَى.',
        ('خُطَّةُ الْغَدِ', 'Tomorrow’s plan', 'План на завтра'),
        [mcq(('', 'Where do they go if the weather is nice?', 'Куда они пойдут, если погода хорошая?'), ['to the sea', 'to the café', 'home'], 0)]),
    homework(('Write six “if” sentences about your plans (weather, money, time).', 'Напишите шесть предложений с «если» о ваших планах (погода, деньги, время).')),
], grammar_focus=[('إِذَا + past', 'إِذَا + прошедшее')])

L3 = lesson('a2', 8, 3, ('أَحْلَامِي', 'My dreams', 'Мои мечты'), 50, [
    warmup(('What is one goal you have for next year? Say it in your language.', 'Какая у вас цель на следующий год?')),
    words(
        ('حُلْمٌ', 'ḥulmun', 'dream', 'мечта, сон'), ('هَدَفٌ', 'hadafun', 'goal', 'цель'), ('أَتَمَنَّى', 'atamannā', 'I hope, I wish', 'я желаю, надеюсь'),
        ('أَرْجُو', 'arjū', 'I hope', 'я надеюсь'), ('أَنْ أَصِيرَ', 'an aṣīra', 'to become', 'стать'), ('أَتَعَلَّمُ', 'ataʿallamu', 'I learn', 'я учу'),
        ('أَفْتَحُ', 'aftaḥu', 'I open', 'я открою'), ('مَشْرُوعٌ', 'mashrūʿun', 'project, business', 'проект, дело'), ('الْمُسْتَقْبَلُ', 'al-mustaqbalu', 'the future', 'будущее'),
        ('نَجَاحٌ', 'najāḥun', 'success', 'успех'), ('صَبْرٌ', 'ṣabrun', 'patience', 'терпение'), ('بِإِذْنِ اللّٰهِ', 'bi-idhni llāhi', 'by God’s permission', 'с позволения Аллаха'),
    ),
    dialogue(
        ('Anna and Layla talk about the future.', 'Анна и Лейла говорят о будущем.'),
        ('layla', 'مَا هُوَ حُلْمُكِ يَا أَنَّا؟', 'mā huwa ḥulmuki yā annā?', 'What is your dream, Anna?', 'О чём ты мечтаешь, Анна?'),
        ('anna', 'أَتَمَنَّى أَنْ أَتَكَلَّمَ الْعَرَبِيَّةَ جَيِّدًا، وَأَنْ أَفْتَحَ مَكْتَبَةً صَغِيرَةً.', 'atamannā an atakallama l-ʿarabiyyata jayyidan, wa-an aftaḥa maktabatan ṣaghīratan.', 'I hope to speak Arabic well, and to open a small bookshop.', 'Я надеюсь хорошо говорить по-арабски и открыть маленький книжный.'),
        ('layla', 'بِإِذْنِ اللّٰهِ سَتَنْجَحِينَ. الصَّبْرُ مِفْتَاحُ النَّجَاحِ.', 'bi-idhni llāhi sa-tanjaḥīna. aṣ-ṣabru miftāḥu n-najāḥi.', 'God willing you will succeed. Patience is the key to success.', 'С Божьей помощью у тебя получится. Терпение — ключ к успеху.'),
    ),
    grammar(
        gp(('أَتَمَنَّى أَنْ + verb', 'أَتَمَنَّى أَنْ + глагол'),
           ('To express hopes use «atamannā an» + a present verb ending in «-a»: «atamannā an asāfira» (I hope to travel). It works with «urīdu an» (I want to) and «arjū an» (I hope that).',
            'Для надежд используйте «атаманна ан» + глагол в настоящем на «-а»: «атаманна ан усафира» («надеюсь поехать»). То же с «уриду ан» и «арджу ан».'),
           ex=[('أَتَمَنَّى أَنْ أُسَافِرَ إِلَى مَكَّةَ.', 'atamannā an usāfira ilā makkata.', 'I hope to travel to Mecca.', 'Надеюсь поехать в Мекку.'), ('أَرْجُو أَنْ تَنْجَحَ.', 'arjū an tanjaḥa.', 'I hope you succeed.', 'Надеюсь, у вас получится.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I hope to travel”?', 'Как сказать «надеюсь поехать»?'), ['أَتَمَنَّى أَنْ أُسَافِرَ', 'أَتَمَنَّى سَأُسَافِرُ'], 0),
        mcq(('', 'What is «hadafun»?', 'Что такое «хадафун»?'), ['goal', 'dream', 'project'], 0),
        order(('Put in order: “I want to learn Arabic.”', 'Составьте: «Я хочу выучить арабский».'), ['الْعَرَبِيَّةَ', 'أَتَعَلَّمَ', 'أَنْ', 'أُرِيدُ'], 'أُرِيدُ أَنْ أَتَعَلَّمَ الْعَرَبِيَّةَ'),
        tf('«aṣ-ṣabru» means “patience”.', '«aṣ-ṣabru» means “patience”.', '«ас-сабру» — «терпение».', True),
    ),
    reading(
        'حُلْمِي أَنْ أَفْتَحَ مَطْعَمًا صَغِيرًا. سَأَدْرُسُ الطَّبْخَ وَأَعْمَلُ بِجِدٍّ. إِذَا نَجَحْتُ، سَأُسَافِرُ إِلَى الْعَالَمِ الْعَرَبِيِّ وَأَتَعَلَّمُ وَصَفَاتٍ جَدِيدَةً.',
        'ḥulmī an aftaḥa maṭʿaman ṣaghīran. sa-adrusu ṭ-ṭabkha wa-aʿmalu bi-jiddin. idhā najaḥtu, sa-usāfiru ilā l-ʿālami l-ʿarabiyyi wa-ataʿallamu waṣafātin jadīdatan.',
        ('My dream is to open a small restaurant. I will study cooking and work hard. If I succeed, I will travel to the Arab world and learn new recipes.', 'Моя мечта — открыть маленький ресторан. Я буду учиться готовить и усердно работать. Если у меня получится, я поеду в арабский мир и выучу новые рецепты.'),
        glossary=[('وَصْفَةٌ — وَصَفَاتٌ', 'waṣfatun — waṣafātun', 'recipe — recipes', 'рецепт — рецепты')],
        questions=[tf('يُرِيدُ أَنْ يَفْتَحَ مَكْتَبَةً.', 'He wants to open a bookshop.', 'Он хочет открыть книжный.', False)]),
    writing(('Write about your dreams for the next five years (8 sentences). Use all A2 tools: past, future, «idhā», «atamannā an».', 'Напишите о мечтах на ближайшие пять лет (8 предложений). Используйте всё из A2: прошедшее, будущее, «идза», «атаманна ан».'),
            'أَتَمَنَّى أَنْ أَتَكَلَّمَ الْعَرَبِيَّةَ جَيِّدًا. دَرَسْتُ سَنَتَيْنِ. إِذَا دَرَسْتُ كَثِيرًا، سَأَنْجَحُ. سَأُسَافِرُ إِلَى الْأُرْدُنِّ.',
            [('I used أَتَمَنَّى أَنْ.', 'Я использовал(а) أَتَمَنَّى أَنْ.'), ('I used إِذَا and سَـ.', 'Я использовал(а) إِذَا и سَـ.')]),
    homework(('Final A2 task: record a 2-minute talk “Me, my life, my dreams” and send it to the tutor.', 'Итоговое задание A2: запишите двухминутный рассказ «Я, моя жизнь, мои мечты» и отправьте репетитору.')),
], grammar_focus=[('Hopes: أَتَمَنَّى أَنْ', 'Надежды: أَتَمَنَّى أَنْ')])

LESSONS = [L1, L2, L3]
