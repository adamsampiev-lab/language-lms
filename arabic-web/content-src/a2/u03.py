from lib import *

UNIT = unit(
    ('التَّسَوُّقُ وَالْمَلَابِسُ', 'Shopping and clothes', 'Покупки и одежда'),
    ('Clothes, colours, sizes, bargaining and “this / that”.', 'Одежда, цвета, размеры, торг и «этот / тот».'),
    [('I can buy clothes and ask for a size.', 'Я умею купить одежду и попросить размер.'), ('I can name colours and make them agree.', 'Я умею называть цвета и согласовывать их.'), ('I can bargain politely.', 'Я умею вежливо торговаться.')],
)

L1 = lesson('a2', 3, 1, ('فِي مَحَلِّ الْمَلَابِسِ', 'In the clothes shop', 'В магазине одежды'), 45, [
    warmup(('What clothes are you wearing now? Name three items.', 'Какую одежду вы сейчас носите? Назовите три вещи.')),
    words(
        ('قَمِيصٌ', 'qamīṣun', 'shirt', 'рубашка'), ('بَنْطَلُونٌ', 'banṭalūnun', 'trousers', 'брюки'), ('فُسْتَانٌ', 'fustānun', 'dress', 'платье'),
        ('جَاكِيتٌ', 'jākītun', 'jacket', 'куртка'), ('حِذَاءٌ', 'ḥidhāʾun', 'shoe', 'обувь'), ('قُبَّعَةٌ', 'qubbaʿatun', 'hat', 'шапка, шляпа'),
        ('مَقَاسٌ', 'maqāsun', 'size', 'размер'), ('يُنَاسِبُنِي', 'yunāsibunī', 'it suits me / fits me', 'мне подходит'), ('جَرِّبْ', 'jarrib', 'try! (to a man)', 'примерь!'),
        ('أَحْمَرُ', 'aḥmaru', 'red', 'красный'), ('أَزْرَقُ', 'azraqu', 'blue', 'синий'), ('أَخْضَرُ', 'akhḍaru', 'green', 'зелёный'),
    ),
    dialogue(
        ('Anna buys a dress.', 'Анна покупает платье.'),
        ('anna', 'أُرِيدُ فُسْتَانًا أَزْرَقَ، مِنْ فَضْلِكَ.', 'urīdu fustānan azraqa, min faḍlika.', 'I want a blue dress, please.', 'Я хочу синее платье, пожалуйста.'),
        ('karim', 'أَيُّ مَقَاسٍ تُرِيدِينَ؟', 'ayyu maqāsin turīdīna?', 'Which size do you want?', 'Какой размер вам нужен?'),
        ('anna', 'الْمَقَاسُ الْمُتَوَسِّطُ.', 'al-maqāsu l-mutawassiṭu.', 'Medium.', 'Средний.'),
        ('karim', 'تَفَضَّلِي. جَرِّبِي هٰذَا الْفُسْتَانَ.', 'tafaḍḍalī. jarribī hādhā l-fustāna.', 'Here you are. Try this dress.', 'Пожалуйста. Примерьте это платье.'),
        ('anna', 'يُنَاسِبُنِي كَثِيرًا. بِكَمْ هُوَ؟', 'yunāsibunī kathīran. bikam huwa?', 'It suits me a lot. How much is it?', 'Мне очень идёт. Сколько стоит?'),
    ),
    grammar(
        gp(('Colours after the noun', 'Цвета после существительного'),
           ('The colour comes after the noun and agrees with it. «Fustān azraq» (a blue dress). The masculine colour has the pattern «af-ʿal», the feminine «faʿlāʾ»: «azraq → zarqāʾ», «aḥmar → ḥamrāʾ», «akhḍar → khaḍrāʾ».',
            'Цвет стоит после существительного и согласуется с ним. «Фустан азрак» (синее платье). Мужской род — «аф-аль», женский — «фала»: «азрак → зарка», «ахмар → хамра», «ахдар → хадра».'),
           table=[[('Masculine', 'Мужской', 'مُذَكَّر'), ('Feminine', 'Женский', 'مُؤَنَّث')],
                  ['أَحْمَرُ', 'حَمْرَاءُ'], ['أَزْرَقُ', 'زَرْقَاءُ'], ['أَخْضَرُ', 'خَضْرَاءُ'], ['أَبْيَضُ', 'بَيْضَاءُ']],
           ex=[('قَمِيصٌ أَبْيَضُ', 'qamīṣun abyaḍu', 'a white shirt', 'белая рубашка'), ('قُبَّعَةٌ حَمْرَاءُ', 'qubbaʿatun ḥamrāʾu', 'a red hat', 'красная шапка')]),
    ),
    quiz(
        mcq(('', 'Feminine of «azraq»?', 'Женская форма от «азрак»?'), ['زَرْقَاءُ', 'أَزْرَقَةٌ'], 0),
        mcq(('', 'How do you say “a red hat”?', 'Как сказать «красная шапка»?'), ['قُبَّعَةٌ حَمْرَاءُ', 'قُبَّعَةٌ أَحْمَرُ'], 0),
        order(('Put in order: “I want a white shirt.”', 'Составьте: «Хочу белую рубашку».'), ['أَبْيَضَ', 'قَمِيصًا', 'أُرِيدُ'], 'أُرِيدُ قَمِيصًا أَبْيَضَ'),
        matching(('red', 'أَحْمَرُ'), ('blue', 'أَزْرَقُ'), ('green', 'أَخْضَرُ'), ('white', 'أَبْيَضُ')),
    ),
    homework(('Describe your wardrobe: write six items with their colours.', 'Опишите свой гардероб: напишите шесть вещей с их цветами.')),
], grammar_focus=[('Colours: masculine and feminine', 'Цвета: мужской и женский род')])

L2 = lesson('a2', 3, 2, ('هَلْ يُمْكِنُ؟', 'Is it possible?', 'Можно ли?'), 45, [
    warmup(('How do you ask politely for something in a shop in your language?', 'Как вы вежливо просите что-то в магазине?')),
    words(
        ('هَلْ يُمْكِنُ؟', 'hal yumkinu?', 'is it possible?', 'можно ли?'), ('أَسْتَطِيعُ', 'astaṭīʿu', 'I can', 'я могу'), ('أُرِيدُ أَنْ أَرَى', 'urīdu an arā', 'I want to see', 'я хочу посмотреть'),
        ('أَكْبَرُ مِنْ ذٰلِكَ', 'akbaru min dhālika', 'bigger than that', 'больше этого'), ('تَخْفِيضٌ', 'takhfīḍun', 'discount', 'скидка'), ('آخِرُ سِعْرٍ', 'ākhiru siʿrin', 'final price', 'последняя цена'),
        ('مَقْبُولٌ', 'maqbūlun', 'acceptable', 'приемлемо'), ('غَالٍ جِدًّا', 'ghālin jiddan', 'very expensive', 'очень дорого'), ('مُمْتَازٌ', 'mumtāzun', 'excellent', 'отлично'),
        ('أُفَكِّرُ', 'ufakkiru', 'I will think', 'я подумаю'), ('أَدْفَعُ', 'adfaʿu', 'I pay', 'я плачу'), ('نَقْدًا', 'naqdan', 'in cash', 'наличными'),
    ),
    dialogue(
        ('Daniel bargains at the market.', 'Дэниел торгуется на рынке.'),
        ('daniel', 'هَلْ يُمْكِنُ أَنْ أَرَى هٰذَا الْجَاكِيتَ؟', 'hal yumkinu an arā hādhā l-jākīta?', 'Can I see this jacket?', 'Можно посмотреть эту куртку?'),
        ('karim', 'تَفَضَّلْ. سِعْرُهُ خَمْسُونَ دِينَارًا.', 'tafaḍḍal. siʿruhu khamsūna dīnāran.', 'Here you are. Its price is fifty dinars.', 'Пожалуйста. Цена — пятьдесят динаров.'),
        ('daniel', 'هٰذَا غَالٍ جِدًّا. هَلْ فِيهِ تَخْفِيضٌ؟', 'hādhā ghālin jiddan. hal fīhi takhfīḍun?', 'That is very expensive. Is there a discount?', 'Это очень дорого. Есть скидка?'),
        ('karim', 'آخِرُ سِعْرٍ أَرْبَعُونَ دِينَارًا.', 'ākhiru siʿrin arbaʿūna dīnāran.', 'Final price: forty dinars.', 'Последняя цена — сорок динаров.'),
        ('daniel', 'مَقْبُولٌ. سَأَدْفَعُ نَقْدًا.', 'maqbūlun. sa-adfaʿu naqdan.', 'Acceptable. I will pay in cash.', 'Приемлемо. Заплачу наличными.'),
    ),
    grammar(
        gp(('Polite requests with هَلْ يُمْكِنُ أَنْ', 'Вежливые просьбы: هَلْ يُمْكِنُ أَنْ'),
           ('«hal yumkinu an …» (is it possible to …) is followed by a present verb ending in «-a»: «hal yumkinu an arā» (can I see). Another polite way: «hal tastaṭīʿu an …?» (can you …?).',
            '«Халь юмкину ан …» («можно ли …») + глагол в настоящем времени на «-а»: «халь юмкину ан ара» («можно ли посмотреть»). Ещё: «халь тастатиъу ан …?» («вы можете …?»).'),
           ex=[('هَلْ يُمْكِنُ أَنْ أَدْفَعَ نَقْدًا؟', 'hal yumkinu an adfaʿa naqdan?', 'Can I pay in cash?', 'Можно заплатить наличными?'), ('هَلْ تَسْتَطِيعُ أَنْ تُسَاعِدَنِي؟', 'hal tastaṭīʿu an tusāʿidanī?', 'Can you help me?', 'Вы можете мне помочь?')]),
    ),
    quiz(
        mcq(('', 'How do you ask “Can I see this jacket?”', 'Как спросить «Можно посмотреть эту куртку?»'), ['هَلْ يُمْكِنُ أَنْ أَرَى هٰذَا الْجَاكِيتَ؟', 'هَلْ أَرَى يُمْكِنُ؟'], 0),
        mcq(('', 'What is «takhfīḍun»?', 'Что такое «тахфидун»?'), ['discount', 'size', 'colour'], 0),
        order(('Put in order: “I will pay in cash.”', 'Составьте: «Заплачу наличными».'), ['نَقْدًا', 'سَأَدْفَعُ'], 'سَأَدْفَعُ نَقْدًا'),
        tf('آخِرُ سِعْرٍ يَعْنِي: final price.', '«ākhiru siʿrin» means “final price”.', '«ахиру сирин» — «последняя цена».', True),
    ),
    speaking(('Bargain aloud for a jacket.', 'Поторгуйтесь вслух за куртку.'),
             ('karim', 'سِعْرُهُ خَمْسُونَ دِينَارًا.', 'siʿruhu khamsūna dīnāran.', 'Its price is fifty dinars.', 'Цена — пятьдесят динаров.', 'هٰذَا غَالٍ جِدًّا. هَلْ فِيهِ تَخْفِيضٌ؟'),
             ('karim', 'آخِرُ سِعْرٍ أَرْبَعُونَ دِينَارًا.', 'ākhiru siʿrin arbaʿūna dīnāran.', 'Final price: forty dinars.', 'Последняя цена — сорок динаров.', 'مَقْبُولٌ. شُكْرًا.')),
    homework(('Write a short market dialogue (six lines) in which you bargain.', 'Напишите короткий диалог на рынке (шесть реплик), где вы торгуетесь.')),
], grammar_focus=[('هَلْ يُمْكِنُ أَنْ + verb', 'هَلْ يُمْكِنُ أَنْ + глагол')])

L3 = lesson('a2', 3, 3, ('هٰذَا أَمْ ذٰلِكَ؟', 'This one or that one?', 'Этот или тот?'), 45, [
    warmup(('Point at two objects near you: “this” and “that”. How do you say them in your language?', 'Покажите на два предмета рядом: «этот» и «тот».')),
    words(
        ('هٰذَا', 'hādhā', 'this (m)', 'этот (м)'), ('هٰذِهِ', 'hādhihi', 'this (f)', 'эта (ж)'), ('ذٰلِكَ', 'dhālika', 'that (m)', 'тот (м)'),
        ('تِلْكَ', 'tilka', 'that (f)', 'та (ж)'), ('هٰؤُلَاءِ', 'hāʾulāʾi', 'these (people)', 'эти (люди)'), ('أُولٰئِكَ', 'ulāʾika', 'those (people)', 'те (люди)'),
        ('أَمْ', 'am', 'or (in a choice)', 'или (при выборе)'), ('أَوْ', 'aw', 'or', 'или'), ('أَيُّهُمَا؟', 'ayyuhumā?', 'which of the two?', 'который из двух?'),
        ('أُفَضِّلُ', 'ufaḍḍilu', 'I prefer', 'я предпочитаю'), ('الْأَرْخَصُ', 'al-arkhaṣu', 'the cheaper', 'более дешёвый'), ('هَدِيَّةٌ', 'hadiyyatun', 'gift', 'подарок'),
    ),
    dialogue(
        ('Karim chooses a gift with Layla.', 'Карим выбирает подарок вместе с Лейлой.'),
        ('karim', 'أَيُّهُمَا أَجْمَلُ: هٰذَا الْكِتَابُ أَمْ ذٰلِكَ؟', 'ayyuhumā ajmalu: hādhā l-kitābu am dhālika?', 'Which is nicer: this book or that one?', 'Какая красивее: эта книга или та?'),
        ('layla', 'ذٰلِكَ أَجْمَلُ، لٰكِنَّ هٰذَا أَرْخَصُ.', 'dhālika ajmalu, lākinna hādhā arkhaṣu.', 'That one is nicer, but this one is cheaper.', 'Та красивее, но эта дешевле.'),
        ('karim', 'أُفَضِّلُ الْأَجْمَلَ. هَدِيَّةٌ لِأُمِّي.', 'ufaḍḍilu l-ajmala. hadiyyatun li-ummī.', 'I prefer the nicer one. A gift for my mother.', 'Я предпочту красивую. Подарок маме.'),
        ('layla', 'اِخْتِيَارٌ مُمْتَازٌ!', 'ikhtiyārun mumtāzun!', 'Excellent choice!', 'Отличный выбор!'),
    ),
    grammar(
        gp(('This and that', 'Этот и тот'),
           ('«Hādhā» (this, m) and «hādhihi» (this, f) are for near things; «dhālika» (that, m) and «tilka» (that, f) are for far ones. Before a noun with «al-»: «hādhā l-kitābu» (this book). Without «al-» it is a sentence: «hādhā kitābun» (this is a book). Plurals: «hāʾulāʾi» (these) and «ulāʾika» (those) for people; for things use «hādhihi» and «tilka».',
            '«Хаза» (этот, м) и «хазихи» (эта, ж) — для близких предметов; «залика» (тот, м) и «тилька» (та, ж) — для далёких. Перед словом с «аль-»: «хаза ль-китабу» (эта книга). Без «аль-» — предложение: «хаза китабун» (это книга). Для людей во множественном: «хаулаи» (эти) и «уляика» (те); для вещей используют «хазихи» и «тилька».'),
           ex=[('هٰذِهِ الْمَدِينَةُ جَمِيلَةٌ.', 'hādhihi l-madīnatu jamīlatun.', 'This city is beautiful.', 'Этот город красив.'), ('هٰؤُلَاءِ الطُّلَّابُ مُهَذَّبُونَ.', 'hāʾulāʾi ṭ-ṭullābu muhadhdhabūna.', 'These students are polite.', 'Эти ученики вежливы.')]),
    ),
    quiz(
        mcq(('', 'Which means “this city” (f)?', 'Что значит «этот город» (ж)?'), ['هٰذِهِ الْمَدِينَةُ', 'هٰذَا الْمَدِينَةُ'], 0),
        mcq(('', 'Which is for “that” (f)?', 'Что для «та» (ж)?'), ['تِلْكَ', 'ذٰلِكَ'], 0),
        order(('Put in order: “I prefer this book.”', 'Составьте: «Я предпочитаю эту книгу».'), ['الْكِتَابَ', 'هٰذَا', 'أُفَضِّلُ'], 'أُفَضِّلُ هٰذَا الْكِتَابَ'),
        tf('«hādhā kitābun» means “this book” (a phrase).', '«hādhā kitābun» means “this book” (a phrase).', '«хаза китабун» — «эта книга» (словосочетание).', False),
    ),
    reading(
        'ذَهَبْتُ إِلَى السُّوقِ وَرَأَيْتُ قَمِيصَيْنِ. هٰذَا الْقَمِيصُ أَبْيَضُ وَذٰلِكَ أَزْرَقُ. أَيُّهُمَا أَرْخَصُ؟ اِشْتَرَيْتُ الْأَبْيَضَ.',
        'dhahabtu ilā s-sūqi wa-raʾaytu qamīṣayni. hādhā l-qamīṣu abyaḍu wa-dhālika azraqu. ayyuhumā arkhaṣu? ishtaraytu l-abyaḍa.',
        ('I went to the market and saw two shirts. This shirt is white and that one is blue. Which is cheaper? I bought the white one.', 'Я пошёл на рынок и увидел две рубашки. Эта рубашка белая, а та синяя. Какая дешевле? Я купил белую.'),
        questions=[tf('اِشْتَرَى الْقَمِيصَ الْأَزْرَقَ.', 'He bought the blue shirt.', 'Он купил синюю рубашку.', False)]),
    homework(('Choose between two things (two books, shirts ...) and explain your choice in six sentences.', 'Выберите между двумя вещами и объясните выбор шестью предложениями.')),
], grammar_focus=[('Demonstratives', 'Указательные местоимения')])

LESSONS = [L1, L2, L3]
