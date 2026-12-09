from lib import *

UNIT = unit(
    ('فِي الْبَيْتِ', 'At home', 'Дома'),
    ('Rooms and furniture, the dual, comparing things and house rules.', 'Комнаты и мебель, двойственное число, сравнение и правила дома.'),
    [('I can describe my home and its rooms.', 'Я умею описать свой дом и комнаты.'), ('I can use the dual for two things.', 'Я умею использовать двойственное число для двух предметов.'), ('I can compare two things.', 'Я умею сравнивать два предмета.')],
)

L1 = lesson('a2', 2, 1, ('بَيْتِي الْجَدِيدُ', 'My new flat', 'Моя новая квартира'), 45, [
    warmup(('How many rooms does your home have? Name them in your language.', 'Сколько комнат в вашем доме? Назовите их.')),
    words(
        ('شَقَّةٌ', 'shaqqatun', 'flat', 'квартира'), ('غُرْفَةُ النَّوْمِ', 'ghurfatu n-nawmi', 'bedroom', 'спальня'), ('غُرْفَةُ الْجُلُوسِ', 'ghurfatu l-julūsi', 'living room', 'гостиная'),
        ('مَطْبَخٌ', 'maṭbakhun', 'kitchen', 'кухня'), ('حَمَّامٌ', 'ḥammāmun', 'bathroom', 'ванная'), ('شُرْفَةٌ', 'shurfatun', 'balcony', 'балкон'),
        ('سَرِيرٌ', 'sarīrun', 'bed', 'кровать'), ('طَاوِلَةٌ', 'ṭāwilatun', 'table', 'стол'), ('كُرْسِيٌّ', 'kursiyyun', 'chair', 'стул'),
        ('نَافِذَةٌ', 'nāfidhatun', 'window', 'окно'), ('بَابٌ', 'bābun', 'door', 'дверь'), ('طَابِقٌ', 'ṭābiqun', 'floor', 'этаж'),
    ),
    dialogue(
        ('Daniel shows Layla photos of his new flat.', 'Дэниел показывает Лейле фото новой квартиры.'),
        ('layla', 'كَمْ غُرْفَةً فِي شَقَّتِكَ الْجَدِيدَةِ؟', 'kam ghurfatan fī shaqqatika l-jadīdati?', 'How many rooms are there in your new flat?', 'Сколько комнат в твоей новой квартире?'),
        ('daniel', 'فِيهَا ثَلَاثُ غُرَفٍ وَمَطْبَخٌ وَشُرْفَةٌ.', 'fīhā thalāthu ghurafin wa-maṭbakhun wa-shurfatun.', 'It has three rooms, a kitchen and a balcony.', 'В ней три комнаты, кухня и балкон.'),
        ('layla', 'فِي أَيِّ طَابِقٍ هِيَ؟', 'fī ayyi ṭābiqin hiya?', 'On which floor is it?', 'На каком она этаже?'),
        ('daniel', 'فِي الطَّابِقِ الثَّالِثِ، وَالنَّوَافِذُ كَبِيرَةٌ.', 'fī ṭ-ṭābiqi th-thālithi, wa-n-nawāfidhu kabīratun.', 'On the third floor, and the windows are big.', 'На третьем этаже, окна большие.'),
    ),
    grammar(
        gp(('فِيهَا / فِيهِ = “in it”', 'فِيهَا / فِيهِ = «в нём/ней»'),
           ('«Fī» takes the same endings as «ʿinda»: «fīhi» (in it, m), «fīhā» (in it, f). So: «fī shaqqatī ghurfatun» → «fīhā ghurfatun».',
            '«Фи» принимает те же окончания, что и «инда»: «фихи» (в нём, м), «фиха» (в ней, ж).'),
           ex=[('فِي الْبَيْتِ حَدِيقَةٌ. فِيهِ حَدِيقَةٌ.', 'fī l-bayti ḥadīqatun. fīhi ḥadīqatun.', 'The house has a garden. It has a garden.', 'В доме есть сад. В нём есть сад.'), ('فِي غُرْفَتِي سَرِيرٌ.', 'fī ghurfatī sarīrun.', 'In my room there is a bed.', 'В моей комнате есть кровать.')]),
    ),
    quiz(
        mcq(('', 'How do you say “in it (the flat)”?', 'Как сказать «в ней (квартире)»?'), ['فِيهَا', 'فِيهِ'], 0),
        mcq(('', 'What is «ṭābiqun»?', 'Что такое «табикун»?'), ['floor', 'window', 'door'], 0),
        order(('Put in order: “The windows are big.”', 'Составьте: «Окна большие».'), ['كَبِيرَةٌ', 'النَّوَافِذُ'], 'النَّوَافِذُ كَبِيرَةٌ'),
        gap(('Type: “___ ghurfatun” (in it, f).', 'Впишите: «___ гурфатун» (в ней).'), '', 'غُرْفَةٌ.', ['فِيهَا']),
    ),
    reading(
        'شَقَّتِي فِي الطَّابِقِ الثَّانِي. فِيهَا غُرْفَتَانِ وَمَطْبَخٌ صَغِيرٌ وَشُرْفَةٌ جَمِيلَةٌ. أُحِبُّ الْجُلُوسَ فِي الشُّرْفَةِ مَسَاءً.',
        'shaqqatī fī ṭ-ṭābiqi th-thānī. fīhā ghurfatāni wa-maṭbakhun ṣaghīrun wa-shurfatun jamīlatun. uḥibbu l-julūsa fī sh-shurfati masāʾan.',
        ('My flat is on the second floor. It has two rooms, a small kitchen and a beautiful balcony. I like sitting on the balcony in the evening.', 'Моя квартира на втором этаже. В ней две комнаты, маленькая кухня и красивый балкон. Я люблю сидеть на балконе вечером.'),
        questions=[tf('الشَّقَّةُ فِي الطَّابِقِ الثَّالِثِ.', 'The flat is on the third floor.', 'Квартира на третьем этаже.', False)]),
    homework(('Describe your home in six sentences. Name each room and one thing in it.', 'Опишите свой дом шестью предложениями: назовите каждую комнату и одну вещь в ней.')),
], grammar_focus=[('فِي + pronoun endings', 'فِي + местоименные окончания')])

L2 = lesson('a2', 2, 2, ('اِثْنَانِ', 'Two of everything', 'Всего по два'), 45, [
    warmup(('In your language, how do you say “two”? In Arabic there is a special form for exactly two.', 'В арабском есть особая форма для ровно двух предметов.')),
    words(
        ('كِتَابَانِ', 'kitābāni', 'two books', 'две книги'), ('بَيْتَانِ', 'baytāni', 'two houses', 'два дома'), ('غُرْفَتَانِ', 'ghurfatāni', 'two rooms', 'две комнаты'),
        ('يَدَانِ', 'yadāni', 'two hands', 'две руки'), ('عَيْنَانِ', 'ʿaynāni', 'two eyes', 'два глаза'), ('أَخَوَانِ', 'akhawāni', 'two brothers', 'два брата'),
        ('وَلَدَانِ', 'waladāni', 'two boys', 'два мальчика'), ('بِنْتَانِ', 'bintāni', 'two girls', 'две девочки'), ('هٰذَانِ', 'hādhāni', 'these two (m)', 'эти двое (м)'),
        ('هَاتَانِ', 'hātāni', 'these two (f)', 'эти две (ж)'), ('كِلَاهُمَا', 'kilāhumā', 'both of them', 'оба'), ('تَوْأَمَانِ', 'tawʾamāni', 'twins', 'близнецы'),
    ),
    dialogue(
        ('Anna talks about her neighbours.', 'Анна рассказывает о соседях.'),
        ('anna', 'عِنْدِي جَارَانِ لَطِيفَانِ.', 'ʿindī jārāni laṭīfāni.', 'I have two nice neighbours.', 'У меня два приятных соседа.'),
        ('layla', 'مَنْ هُمَا؟', 'man humā?', 'Who are they?', 'Кто они?'),
        ('anna', 'هُمَا أَخَوَانِ. كِلَاهُمَا طَبِيبَانِ.', 'humā akhawāni. kilāhumā ṭabībāni.', 'They are two brothers. Both are doctors.', 'Это два брата. Оба врачи.'),
        ('layla', 'وَعِنْدَهُمَا بِنْتَانِ جَمِيلَتَانِ؟', 'wa-ʿindahumā bintāni jamīlatāni?', 'And do they have two beautiful daughters?', 'А у них две красивые дочки?'),
    ),
    grammar(
        gp(('The dual: add ـَانِ', 'Двойственное число: ـَانِ'),
           ('For exactly two, add «-āni» to the noun: «kitāb → kitābāni», «bint → bintāni» (feminine «-atun» becomes «-atāni»). The adjective also takes the dual: «kitābāni jadīdāni». After a preposition, «-āni» becomes «-ayni»: «bi-kitābayni».',
            'Для ровно двух добавьте «-ани»: «китаб → китабани», «бинт → бинтани» («-атун» превращается в «-атани»). Прилагательное тоже в двойственном: «китабани джадидани». После предлога «-ани» становится «-айни»: «би-китабайни».'),
           ex=[('عِنْدِي قَلَمَانِ جَدِيدَانِ.', 'ʿindī qalamāni jadīdāni.', 'I have two new pens.', 'У меня две новые ручки.'), ('أُرِيدُ بِنْتَيْنِ لَا بِنْتًا.', 'urīdu bintayni lā bintan.', 'I want two girls, not one.', 'Я хочу двух девочек, а не одну.')]),
    ),
    quiz(
        mcq(('', 'Dual of «kitāb»?', 'Двойственное от «китаб»?'), ['كِتَابَانِ', 'كُتُبٌ'], 0),
        mcq(('', 'Dual of «ghurfatun»?', 'Двойственное от «гурфатун»?'), ['غُرْفَتَانِ', 'غُرْفَانِ'], 0),
        order(('Put in order: “I have two pens.”', 'Составьте: «У меня две ручки».'), ['قَلَمَانِ', 'عِنْدِي'], 'عِنْدِي قَلَمَانِ'),
        tf('«yadāni» means two hands.', '«yadāni» means “two hands”.', '«ядани» — «две руки».', True),
    ),
    homework(('Write six sentences about things you have two of (hands, eyes, books ...).', 'Напишите шесть предложений о вещах, которых у вас две (руки, глаза, книги ...).')),
], grammar_focus=[('The dual', 'Двойственное число')])

L3 = lesson('a2', 2, 3, ('أَكْبَرُ وَأَصْغَرُ', 'Bigger and smaller', 'Больше и меньше'), 45, [
    warmup(('Compare two houses in your town: which is bigger, older, cheaper?', 'Сравните два дома в вашем городе: какой больше, старше, дешевле?')),
    words(
        ('أَكْبَرُ', 'akbaru', 'bigger', 'больше'), ('أَصْغَرُ', 'aṣgharu', 'smaller', 'меньше'), ('أَجْمَلُ', 'ajmalu', 'more beautiful', 'красивее'),
        ('أَرْخَصُ', 'arkhaṣu', 'cheaper', 'дешевле'), ('أَغْلَى', 'aghlā', 'more expensive', 'дороже'), ('أَقْرَبُ', 'aqrabu', 'nearer', 'ближе'),
        ('أَبْعَدُ', 'abʿadu', 'farther', 'дальше'), ('أَحْسَنُ', 'aḥsanu', 'better', 'лучше'), ('أَسْوَأُ', 'aswaʾu', 'worse', 'хуже'),
        ('مِنْ', 'min', 'than; from', 'чем; из'), ('الْأَكْبَرُ', 'al-akbaru', 'the biggest', 'самый большой'), ('أَحْلَى', 'aḥlā', 'sweeter, nicer', 'слаще, приятнее'),
    ),
    dialogue(
        ('Layla and Karim compare two flats.', 'Лейла и Карим сравнивают две квартиры.'),
        ('layla', 'هٰذِهِ الشَّقَّةُ أَكْبَرُ مِنْ تِلْكَ.', 'hādhihi sh-shaqqatu akbaru min tilka.', 'This flat is bigger than that one.', 'Эта квартира больше той.'),
        ('karim', 'لٰكِنَّهَا أَغْلَى وَأَبْعَدُ مِنَ السُّوقِ.', 'lākinnahā aghlā wa-abʿadu mina s-sūqi.', 'But it is more expensive and farther from the market.', 'Но она дороже и дальше от рынка.'),
        ('layla', 'تِلْكَ أَرْخَصُ وَأَقْرَبُ، لٰكِنَّ غُرَفَهَا أَصْغَرُ.', 'tilka arkhaṣu wa-aqrabu, lākinna ghurafahā aṣgharu.', 'That one is cheaper and nearer, but its rooms are smaller.', 'Та дешевле и ближе, но её комнаты меньше.'),
        ('karim', 'أَنَا أُفَضِّلُ الْأَرْخَصَ.', 'anā ufaḍḍilu l-arkhaṣa.', 'I prefer the cheaper one.', 'Я предпочитаю ту, что дешевле.'),
    ),
    grammar(
        gp(('Comparative: أَفْعَلُ + مِنْ', 'Сравнительная степень: أَفْعَلُ + مِنْ'),
           ('The comparative uses the pattern «af-ʿal»: «kabīr → akbar», «ṣaghīr → aṣghar», «jamīl → ajmal». The word «than» is «min»: «akbaru min …». The comparative does not change for gender or number.',
            'Сравнительная степень строится по образцу «аф-аль»: «кабир → акбар», «сагир → асгар», «джамиль → аджмаль». «Чем» — «мин»: «акбару мин …». Форма не меняется по роду и числу.'),
           table=[[('Basic', 'Обычная', 'الْأَصْل'), ('Comparative', 'Сравнительная', 'أَفْعَل')],
                  ['كَبِيرٌ', 'أَكْبَرُ'], ['صَغِيرٌ', 'أَصْغَرُ'], ['جَمِيلٌ', 'أَجْمَلُ'], ['قَرِيبٌ', 'أَقْرَبُ']],
           ex=[('الْبَيْتُ أَكْبَرُ مِنَ الشَّقَّةِ.', 'al-baytu akbaru mina sh-shaqqati.', 'The house is bigger than the flat.', 'Дом больше квартиры.'), ('هِيَ أَذْكَى مِنِّي.', 'hiya adhkā minnī.', 'She is cleverer than me.', 'Она умнее меня.')]),
    ),
    quiz(
        mcq(('', 'Comparative of «qarīb» (near)?', 'Сравнительная от «кариб» (близко)?'), ['أَقْرَبُ', 'قَرِيبٌ'], 0),
        mcq(('', 'How do you say “bigger than the house”?', 'Как сказать «больше, чем дом»?'), ['أَكْبَرُ مِنَ الْبَيْتِ', 'أَكْبَرُ الْبَيْتِ'], 0),
        order(('Put in order: “This flat is cheaper.”', 'Составьте: «Эта квартира дешевле».'), ['أَرْخَصُ', 'الشَّقَّةُ', 'هٰذِهِ'], 'هٰذِهِ الشَّقَّةُ أَرْخَصُ'),
        gap(('Type the word for “than”: the flat is smaller ___ the house.', 'Впишите слово «чем»: квартира меньше ___ дома.'), 'الشَّقَّةُ أَصْغَرُ', 'الْبَيْتِ.', ['مِنَ']),
    ),
    reading(
        'بَيْتُ جَدِّي أَكْبَرُ مِنْ شَقَّتِنَا، لٰكِنَّ شَقَّتَنَا أَقْرَبُ إِلَى الْمَدْرَسَةِ. حَدِيقَةُ الْبَيْتِ أَجْمَلُ مِنَ الشَّارِعِ.',
        'baytu jaddī akbaru min shaqqatinā, lākinna shaqqatanā aqrabu ilā l-madrasati. ḥadīqatu l-bayti ajmalu mina sh-shāriʿi.',
        ('My grandfather’s house is bigger than our flat, but our flat is nearer the school. The garden of the house is more beautiful than the street.', 'Дом моего дедушки больше нашей квартиры, но наша квартира ближе к школе. Сад дома красивее улицы.'),
        glossary=[('جَدٌّ', 'jaddun', 'grandfather', 'дедушка')],
        questions=[tf('الشَّقَّةُ أَقْرَبُ إِلَى الْمَدْرَسَةِ.', 'The flat is nearer the school.', 'Квартира ближе к школе.', True)]),
    homework(('Compare two homes or two cities you know: write six sentences with comparatives.', 'Сравните два дома или два города, которые вы знаете: шесть предложений со сравнительной степенью.')),
], grammar_focus=[('Comparative أَفْعَلُ', 'Сравнительная أَفْعَلُ')])

LESSONS = [L1, L2, L3]
