"""Shared helpers for Book 1 unit files (u02 onward)."""
from lib import T, tr, step, dialogue, vocab, lesson, unit  # noqa: F401

SELF = tr("Без партнёра: скажите реплику вслух, потом откройте ответ.", "Alone: say it aloud, then reveal the answer.")
VOC = T("المُفْرَداتُ: اُنْظُرْ وَاسْتَمِعْ وَأَعِدْ.", "Слова: смотрите, слушайте и повторяйте.", "Vocabulary: look, listen and repeat.")
EX_MATCH = T("تَدْريب: صِلْ بَيْنَ الكَلِمَةِ وَالصّورَةِ المُناسِبَةِ.", "Упражнение: соедините слово с подходящей картинкой.", "Exercise: match the word with the right picture.")
EXTRA = T("مُفْرَداتٌ إِضافِيَّةٌ: اُنْظُرْ وَاسْتَمِعْ وَأَعِدْ.", "Дополнительные слова: смотрите, слушайте и повторяйте.", "Extra words: look, listen and repeat.")

def D(n, sub=""):
    names = {1: ("الأَوَّلُ", "1"), 2: ("الثّاني", "2"), 3: ("الثّالِثُ", "3")}[n]
    s_ar = f" ({sub})" if sub else ""
    s_ru = {"أ": " (а)", "ب": " (б)"}.get(sub, "")
    s_en = {"أ": " (a)", "ب": " (b)"}.get(sub, "")
    return T(f"الحِوارُ {names[0]}{s_ar}: اُنْظُرْ وَاسْتَمِعْ وَأَعِدْ.", f"Диалог {names[1]}{s_ru}: смотрите, слушайте и повторяйте.", f"Dialogue {names[1]}{s_en}: look, listen and repeat.")

def two(say, a, b, right=0):
    # right = index (0/1) of the correct picture among a, b as given
    return {"say": say, "opts": [{"img": a}, {"img": b}], "a": right}

def pick4(say, imgs, a):
    return {"say": say, "opts": [{"img": i} for i in imgs], "a": a}

def miss(word, gap, letter, opts):
    return {"q": gap, "opts": [{"ar": x} for x in opts], "a": opts.index(letter), "say": word}

def ex(n_ar, n, ar, ru, en):
    """Exercise title: التَّدْريبُ (n): ..."""
    return T(f"التَّدْريبُ ({n_ar}): {ar}", f"Упражнение {n}: {ru}", f"Exercise {n}: {en}")

TICK_AR, TICK_RU, TICK_EN = "اِسْتَمِعْ، ثُمَّ ضَعْ عَلامَةَ (✓) في المُرَبَّعِ المُناسِبِ.", "слушайте и выберите нужную картинку.", "listen and choose the right picture."
POINT_AR, POINT_RU, POINT_EN = "أَشِرْ إِلى الصّورَةِ الَّتي تَسْمَعُ اسْمَها.", "покажите картинку, название которой слышите.", "point to the picture you hear."
SAY_AR, SAY_RU, SAY_EN = "قُلِ اسْمَ الصّورَةِ الَّتي يُشيرُ إِلَيْها المُدَرِّسُ.", "назовите картинку.", "say the name of the picture."
EXCH_AR, EXCH_RU, EXCH_EN = "تَبادَلِ السُّؤالَ وَالجَوابَ مَعَ زَميلِكَ، كَما في المِثالِ.", "вопрос и ответ с партнёром, как в примере.", "ask and answer with a partner, as in the example."
MAKE_AR, MAKE_RU, MAKE_EN = "هاتِ جُمَلًا كَما في المِثالِ.", "составьте предложения по образцу.", "make sentences as in the example."
DIAL_AR, DIAL_RU, DIAL_EN = "تَبادَلِ الحِوارَ مَعَ زَميلِكَ، كَما في المِثالِ.", "разыграйте диалог с партнёром.", "act out the dialogue with a partner."
