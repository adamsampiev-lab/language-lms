from lib import *

UNIT = unit(
    ('الْعَمَلُ وَالْمِهَنُ', 'Work and jobs', 'Работа и профессии'),
    ('Jobs, workplaces, the masculine sound plural, asking about work and writing a short CV.', 'Профессии, места работы, мужской правильный множественный, вопросы о работе и короткое резюме.'),
    [('I can say what I and others do for a living.', 'Я умею сказать, кем я и другие работаем.'), ('I can use the sound plural for people.', 'Я умею употреблять правильное множественное число для людей.'), ('I can write a short CV.', 'Я умею написать короткое резюме.')],
)

L1 = lesson('a2', 6, 1, ('مَاذَا تَعْمَلُ؟', 'What do you do?', 'Кем вы работаете?'), 45, [
    warmup(('What is your job (or your dream job)? Say it in your language.', 'Кем вы работаете (или хотели бы)?')),
    words(
        ('مُعَلِّمٌ', 'muʿallimun', 'teacher (m)', 'учитель'), ('مُهَنْدِسٌ', 'muhandisun', 'engineer', 'инженер'), ('طَبِيبٌ', 'ṭabībun', 'doctor', 'врач'),
        ('مُمَرِّضٌ', 'mumarriḍun', 'nurse (m)', 'медбрат'), ('مُحَاسِبٌ', 'muḥāsibun', 'accountant', 'бухгалтер'), ('سَائِقٌ', 'sāʾiqun', 'driver', 'водитель'),
        ('بَائِعٌ', 'bāʾiʿun', 'seller', 'продавец'), ('طَبَّاخٌ', 'ṭabbākhun', 'cook', 'повар'), ('مُبَرْمِجٌ', 'mubarmijun', 'programmer', 'программист'),
        ('شَرِكَةٌ', 'sharikatun', 'company', 'компания'), ('مَكْتَبٌ', 'maktabun', 'office', 'офис'), ('رَاتِبٌ', 'rātibun', 'salary', 'зарплата'),
    ),
    dialogue(
        ('Daniel meets a new colleague.', 'Дэниел знакомится с новым коллегой.'),
        ('daniel', 'مَاذَا تَعْمَلُ يَا كَرِيم؟', 'mādhā taʿmalu yā karīm?', 'What do you do, Karim?', 'Кем ты работаешь, Карим?'),
        ('karim', 'أَنَا مُهَنْدِسٌ فِي شَرِكَةٍ كَبِيرَةٍ.', 'anā muhandisun fī sharikatin kabīratin.', 'I am an engineer in a big company.', 'Я инженер в большой компании.'),
        ('daniel', 'وَأُخْتُكَ؟ هَلْ هِيَ مُعَلِّمَةٌ؟', 'wa-ukhtuka? hal hiya muʿallimatun?', 'And your sister? Is she a teacher?', 'А твоя сестра? Она учитель?'),
        ('karim', 'لَا، هِيَ طَبِيبَةٌ فِي مُسْتَشْفًى قَرِيبٍ.', 'lā, hiya ṭabībatun fī mustashfan qarībin.', 'No, she is a doctor in a nearby hospital.', 'Нет, она врач в ближайшей больнице.'),
    ),
    grammar(
        gp(('Jobs: masculine and feminine', 'Профессии: мужской и женский род'),
           ('Most jobs add «-a(tun)» for a woman: «muʿallim → muʿallima», «mumarriḍ → mumarriḍa». No verb «to be» is needed: «anā muhandisun» (I am an engineer).',
            'Большинство профессий добавляют «-а(тун)» для женщины: «муаллим → муаллима». Глагол «быть» не нужен: «ана мухандисун» («я инженер»).'),
           table=[[('Masculine', 'Мужской', 'مُذَكَّر'), ('Feminine', 'Женский', 'مُؤَنَّث')],
                  ['مُعَلِّمٌ', 'مُعَلِّمَةٌ'], ['مُمَرِّضٌ', 'مُمَرِّضَةٌ'], ['طَبِيبٌ', 'طَبِيبَةٌ'], ['مُهَنْدِسٌ', 'مُهَنْدِسَةٌ']],
           ex=[('هِيَ مُهَنْدِسَةٌ.', 'hiya muhandisatun.', 'She is an engineer.', 'Она инженер.'), ('أَنَا مُحَاسِبٌ.', 'anā muḥāsibun.', 'I am an accountant.', 'Я бухгалтер.')]),
    ),
    quiz(
        mcq(('', 'Feminine of «muʿallim»?', 'Женская форма от «муаллим»?'), ['مُعَلِّمَةٌ', 'مُعَلِّمَاتٌ'], 0),
        mcq(('', 'What is «sāʾiqun»?', 'Что такое «сайикун»?'), ['driver', 'cook', 'seller'], 0),
        order(('Put in order: “She is a doctor.”', 'Составьте: «Она врач».'), ['طَبِيبَةٌ', 'هِيَ'], 'هِيَ طَبِيبَةٌ'),
        matching(('teacher', 'مُعَلِّمٌ'), ('nurse', 'مُمَرِّضٌ'), ('engineer', 'مُهَنْدِسٌ'), ('cook', 'طَبَّاخٌ')),
    ),
    homework(('Write what five people you know do for a living.', 'Напишите, кем работают пять ваших знакомых.')),
], grammar_focus=[('Jobs: m / f', 'Профессии: м / ж')])

L2 = lesson('a2', 6, 2, ('زُمَلَاءُ الْعَمَلِ', 'Colleagues', 'Коллеги'), 45, [
    warmup(('Who do you work or study with? Describe them in your language.', 'С кем вы работаете или учитесь? Опишите.')),
    words(
        ('مُعَلِّمُونَ', 'muʿallimūna', 'teachers (m pl)', 'учителя'), ('مُهَنْدِسُونَ', 'muhandisūna', 'engineers', 'инженеры'), ('مُوَظَّفُونَ', 'muwaẓẓafūna', 'employees', 'сотрудники'),
        ('مُدِيرٌ', 'mudīrun', 'manager', 'директор'), ('زَمِيلٌ', 'zamīlun', 'colleague', 'коллега'), ('اِجْتِمَاعٌ', 'ijtimāʿun', 'meeting', 'встреча'),
        ('يَعْمَلُونَ', 'yaʿmalūna', 'they work', 'они работают'), ('يَتَكَلَّمُونَ', 'yatakallamūna', 'they speak', 'они говорят'), ('يَسْكُنُونَ', 'yaskunūna', 'they live', 'они живут'),
        ('جَمِيعًا', 'jamīʿan', 'all together', 'все вместе'), ('بَعْضُهُمْ', 'baʿḍuhum', 'some of them', 'некоторые из них'), ('كُلُّهُمْ', 'kulluhum', 'all of them', 'все они'),
    ),
    dialogue(
        ('Karim tells Anna about the team.', 'Карим рассказывает Анне о команде.'),
        ('anna', 'كَمْ مُوَظَّفًا فِي شَرِكَتِكُمْ؟', 'kam muwaẓẓafan fī sharikatikum?', 'How many employees are there in your company?', 'Сколько сотрудников в вашей компании?'),
        ('karim', 'عِشْرُونَ مُوَظَّفًا. بَعْضُهُمْ مُهَنْدِسُونَ وَبَعْضُهُمْ مُحَاسِبُونَ.', 'ʿishrūna muwaẓẓafan. baʿḍuhum muhandisūna wa-baʿḍuhum muḥāsibūna.', 'Twenty employees. Some are engineers and some are accountants.', 'Двадцать сотрудников. Некоторые — инженеры, некоторые — бухгалтеры.'),
        ('anna', 'هَلْ يَتَكَلَّمُونَ الْإِنْجِلِيزِيَّةَ؟', 'hal yatakallamūna l-injilīziyyata?', 'Do they speak English?', 'Они говорят по-английски?'),
        ('karim', 'نَعَمْ، كُلُّهُمْ يَتَكَلَّمُونَهَا جَيِّدًا.', 'naʿam, kulluhum yatakallamūnahā jayyidan.', 'Yes, all of them speak it well.', 'Да, все они говорят на нём хорошо.'),
    ),
    grammar(
        gp(('Sound plural for men: ـُونَ / ـِينَ', 'Правильное множественное (м): ـُونَ / ـِينَ'),
           ('Add «-ūna» to jobs for groups of men: «muhandis → muhandisūna». After a preposition or a verb’s object it becomes «-īna»: «fī sharikati l-muhandisīna». The verb for “they” is «ya-…-ūna»: «yaʿmalūna».',
            'К профессиям добавьте «-уна» для групп мужчин: «мухандис → мухандисуна». После предлога или как дополнение — «-ина»: «фи шаркати ль-мухандисина». Глагол для «они»: «я-…-уна»: «яʿмалуна».'),
           ex=[('الْمُعَلِّمُونَ يَعْمَلُونَ فِي الْمَدْرَسَةِ.', 'al-muʿallimūna yaʿmalūna fī l-madrasati.', 'The teachers work at school.', 'Учителя работают в школе.'), ('أَعْرِفُ الْمُهَنْدِسِينَ.', 'aʿrifu l-muhandisīna.', 'I know the engineers.', 'Я знаю инженеров.')]),
    ),
    quiz(
        mcq(('', 'Plural of «muhandis» (nominative)?', 'Множественное от «мухандис» (именительный)?'), ['مُهَنْدِسُونَ', 'مُهَنْدِسِينَ'], 0),
        mcq(('', 'How do you say “they work”?', 'Как сказать «они работают»?'), ['يَعْمَلُونَ', 'يَعْمَلُ'], 0),
        order(('Put in order: “Some of them are engineers.”', 'Составьте: «Некоторые из них — инженеры».'), ['مُهَنْدِسُونَ', 'بَعْضُهُمْ'], 'بَعْضُهُمْ مُهَنْدِسُونَ'),
        tf('«muwaẓẓafūna» means “employees”.', '«muwaẓẓafūna» means “employees”.', '«муаззафуна» — «сотрудники».', True),
    ),
    reading(
        'فِي شَرِكَتِنَا مُوَظَّفُونَ كَثِيرُونَ. الْمُهَنْدِسُونَ يَعْمَلُونَ فِي الْمَكْتَبِ، وَالسَّائِقُونَ يَعْمَلُونَ فِي الشَّارِعِ. كُلُّهُمْ يَعْمَلُونَ بِجِدٍّ.',
        'fī sharikatinā muwaẓẓafūna kathīrūna. al-muhandisūna yaʿmalūna fī l-maktabi, wa-s-sāʾiqūna yaʿmalūna fī sh-shāriʿi. kulluhum yaʿmalūna bi-jiddin.',
        ('In our company there are many employees. The engineers work in the office and the drivers work on the road. All of them work hard.', 'В нашей компании много сотрудников. Инженеры работают в офисе, а водители — на дороге. Все они работают усердно.'),
        questions=[tf('السَّائِقُونَ يَعْمَلُونَ فِي الْمَكْتَبِ.', 'The drivers work in the office.', 'Водители работают в офисе.', False)]),
    homework(('Describe a team of five people: their jobs and where they work.', 'Опишите команду из пяти человек: профессии и где они работают.')),
], grammar_focus=[('Sound masculine plural', 'Правильное мужское множественное')])

L3 = lesson('a2', 6, 3, ('سِيرَتِي الذَّاتِيَّةُ', 'My CV', 'Моё резюме'), 50, [
    warmup(('What are three things you would put on a CV?', 'Что вы напишете в резюме? Назовите три пункта.')),
    words(
        ('سِيرَةٌ ذَاتِيَّةٌ', 'sīratun dhātiyyatun', 'CV', 'резюме'), ('خِبْرَةٌ', 'khibratun', 'experience', 'опыт'), ('شَهَادَةٌ', 'shahādatun', 'certificate, degree', 'диплом'),
        ('جَامِعَةٌ', 'jāmiʿatun', 'university', 'университет'), ('لُغَةٌ', 'lughatun', 'language', 'язык'), ('مَهَارَةٌ', 'mahāratun', 'skill', 'навык'),
        ('دَرَسْتُ', 'darastu', 'I studied', 'я учился'), ('عَمِلْتُ', 'ʿamiltu', 'I worked', 'я работал'), ('سَنَةٌ — سَنَوَاتٌ', 'sanatun — sanawātun', 'year — years', 'год — годы'),
        ('أَتَكَلَّمُ', 'atakallamu', 'I speak', 'я говорю'), ('أُجِيدُ', 'ujīdu', 'I am good at', 'я хорошо владею'), ('وَظِيفَةٌ', 'waẓīfatun', 'job', 'должность'),
    ),
    dialogue(
        ('Anna applies for a job at the bookshop.', 'Анна подаёт заявку на работу в книжный.'),
        ('layla', 'أَخْبِرِينِي عَنْ نَفْسِكِ يَا أَنَّا.', 'akhbirīnī ʿan nafsiki yā annā.', 'Tell me about yourself, Anna.', 'Расскажи о себе, Анна.'),
        ('anna', 'دَرَسْتُ اللُّغَاتِ فِي الْجَامِعَةِ. وَعَمِلْتُ سَنَتَيْنِ فِي مَكْتَبَةٍ.', 'darastu l-lughāti fī l-jāmiʿati. wa-ʿamiltu sanatayni fī maktabatin.', 'I studied languages at university. And I worked two years in a bookshop.', 'Я изучала языки в университете. И два года работала в книжном.'),
        ('layla', 'أَيَّ لُغَاتٍ تَتَكَلَّمِينَ؟', 'ayya lughātin tatakallamīna?', 'Which languages do you speak?', 'На каких языках ты говоришь?'),
        ('anna', 'أَتَكَلَّمُ الرُّوسِيَّةَ وَالْإِنْجِلِيزِيَّةَ، وَأَتَعَلَّمُ الْعَرَبِيَّةَ.', 'atakallamu r-rūsiyyata wa-l-injilīziyyata, wa-ataʿallamu l-ʿarabiyyata.', 'I speak Russian and English, and I am learning Arabic.', 'Я говорю по-русски и по-английски, и учу арабский.'),
    ),
    grammar(
        gp(('Talking about yourself: past and present', 'Рассказ о себе: прошедшее и настоящее'),
           ('Use the past for education and experience («darastu», «ʿamiltu») and the present for skills («atakallamu», «ujīdu»). Years: «sanatun» (1), «sanatāni» (2), «thalāthu sanawātin» (3 years).',
            'Прошедшее — для образования и опыта («дарасту», «амильту»), настоящее — для навыков («атакалламу», «уджиду»). Годы: «санатун» (1), «санатани» (2), «саласу санаватин» (3 года).'),
           ex=[('دَرَسْتُ الْهَنْدَسَةَ.', 'darastu l-handasata.', 'I studied engineering.', 'Я изучал инженерное дело.'), ('أُجِيدُ الْحَاسُوبَ.', 'ujīdu l-ḥāsūba.', 'I am good with computers.', 'Я хорошо владею компьютером.')]),
    ),
    quiz(
        mcq(('', 'How do you say “I studied at university”?', 'Как сказать «я учился в университете»?'), ['دَرَسْتُ فِي الْجَامِعَةِ', 'أَدْرُسُ الْجَامِعَةَ'], 0),
        mcq(('', 'What is «khibratun»?', 'Что такое «хибратун»?'), ['experience', 'skill', 'degree'], 0),
        order(('Put in order: “I worked two years.”', 'Составьте: «Я работал два года».'), ['سَنَتَيْنِ', 'عَمِلْتُ'], 'عَمِلْتُ سَنَتَيْنِ'),
        tf('«atakallamu» is a present verb.', '«atakallamu» is a present verb.', '«атакалламу» — глагол настоящего времени.', True),
    ),
    writing(('Write a short CV (6 sentences): studies, work, languages, skills.', 'Напишите краткое резюме (6 предложений): учёба, работа, языки, навыки.'),
            'دَرَسْتُ فِي الْجَامِعَةِ. عَمِلْتُ سَنَتَيْنِ فِي شَرِكَةٍ. أَتَكَلَّمُ ثَلَاثَ لُغَاتٍ. أُجِيدُ الْحَاسُوبَ.',
            [('I used the past for study and work.', 'Я использовал(а) прошедшее для учёбы и работы.'), ('I used the present for skills.', 'Я использовал(а) настоящее для навыков.')]),
    homework(('Record a one-minute self-introduction for a job interview and send it to the tutor.', 'Запишите минутный рассказ о себе для собеседования и отправьте репетитору.')),
], grammar_focus=[('Talking about experience', 'Рассказ об опыте')])

LESSONS = [L1, L2, L3]
