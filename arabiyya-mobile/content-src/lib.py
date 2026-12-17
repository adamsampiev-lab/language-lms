"""Tiny helpers to write lessons as Python data -> JSON (public/content/<book>/<unit>.json).

Each step: t (type), title {ar, ru, en}, page (PDF page in the scanned part), plus type fields.
Arabic is typed fully vowelled, as in the book."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def T(ar, ru, en):
    return {"ar": ar, "ru": ru, "en": en}

# Instructions that repeat across the book
LOOK = T("اُنْظُرْ وَاسْتَمِعْ وَأَعِدْ.", "Смотрите, слушайте и повторяйте.", "Look, listen and repeat.")

def tr(ru, en):
    return {"ru": ru, "en": en}

def step(t, title, page=None, **kw):
    d = {"t": t, "title": title}
    if page: d["page"] = page
    d.update(kw)
    return d

def dialogue(title, page, img, lines):
    """lines: (speaker, arabic, ru, en)"""
    return step("dialogue", title, page, img=img,
                lines=[{"s": s, "ar": ar, "tr": tr(ru, en)} for s, ar, ru, en in lines])

def vocab(title, page, items):
    """items: (arabic, ru, en, img or None)"""
    return step("vocab", title, page, items=[
        {k: v for k, v in {"ar": ar, "tr": tr(ru, en), "img": img}.items() if v} for ar, ru, en, img in items])

def lesson(n, kind, title, pages, steps):
    return {"n": n, "kind": kind, "title": title, "pages": list(pages), "steps": steps}

# ---------------------------------------------------------------- post-processing for every unit
LETTER_NAMES = {  # letter: (Latin, Russian)
    "ا": ("alif", "алиф"), "أ": ("alif (hamza)", "алиф с хамзой"), "ء": ("hamza", "хамза"), "ب": ("bā'", "ба"), "ت": ("tā'", "та"),
    "ث": ("thā'", "са (θ)"), "ج": ("jīm", "джим"), "ح": ("ḥā'", "ха (ḥ)"), "خ": ("khā'", "хо (kh)"), "د": ("dāl", "даль"),
    "ذ": ("dhāl", "заль (ð)"), "ر": ("rā'", "ра"), "ز": ("zāy", "зай"), "س": ("sīn", "син"), "ش": ("shīn", "шин"),
    "ص": ("ṣād", "сод (ṣ)"), "ض": ("ḍād", "дод (ḍ)"), "ط": ("ṭā'", "то (ṭ)"), "ظ": ("ẓā'", "зо (ẓ)"), "ع": ("ʿayn", "айн (ʿ)"),
    "غ": ("ghayn", "гайн (gh)"), "ف": ("fā'", "фа"), "ق": ("qāf", "коф (q)"), "ك": ("kāf", "каф"), "ل": ("lām", "лям"),
    "م": ("mīm", "мим"), "ن": ("nūn", "нун"), "ه": ("hā'", "һа (h)"), "ة": ("tā' marbūṭa", "та марбута"), "و": ("wāw", "вав"),
    "ي": ("yā'", "йа"), "ى": ("alif maqṣūra", "алиф максура"),
}


def letter_tr(form):
    """'ـفـ' -> {'en': "fā' · medial", 'ru': 'фа · в середине'}"""
    f = form.strip()
    base = f.replace("ـ", "")
    if base not in LETTER_NAMES:
        return None
    en, ru = LETTER_NAMES[base]
    pos = None
    if f.startswith("ـ") and f.endswith("ـ"): pos = ("medial", "в середине")
    elif f.endswith("ـ"): pos = ("initial", "в начале")
    elif f.startswith("ـ"): pos = ("final", "в конце")
    return {"en": f"{en} · {pos[0]}" if pos else en, "ru": f"{ru} · {pos[1]}" if pos else ru}


def _letters_to_names(s):
    """Matching a letter with the same letter teaches nothing: match it with its name instead."""
    pairs = s.get("pairs", [])
    if not pairs or any(p.get("img") or p.get("b") != p["ar"] for p in pairs):
        return
    names = [letter_tr(p["ar"]) for p in pairs]
    if not all(names):
        return
    for p, n in zip(pairs, names):
        p["bt"] = n
        p.pop("b", None)
    t = s["title"]
    t["ru"] = t["ru"].split(":")[0] + ": соедините букву с её названием (транскрипцией)."
    t["en"] = t["en"].split(":")[0] + ": match each letter with its name (transcription)."


HW = {
    "dialogue": [("Прослушайте диалог 3 раза и прочитайте его вслух по ролям.", "Listen to the dialogue 3 times and read it aloud, taking both parts."),
                 ("Выучите новые слова урока: {words}.", "Learn the new words: {words}."),
                 ("Напишите в тетради 3 своих предложения с новыми словами.", "Write 3 sentences of your own with the new words."),
                 ("Запишите голосовое сообщение: прочитайте диалог и отправьте репетитору.", "Record a voice message reading the dialogue and send it to your tutor.")],
    "vocab": [("Повторите слова юнита в разделе «Слова»: карточки и игра на скорость.", "Revise the unit's words in Words: flip cards and the speed game."),
              ("Напишите по памяти 10 слов юнита с переводом.", "Write 10 words from this unit from memory, with their meaning."),
              ("Повторите упражнения урока ещё раз без ошибок.", "Do the lesson's exercises again until you make no mistakes.")],
    "grammar": [("Перепишите таблицу «Сводка грамматики» в тетрадь.", "Copy the grammar summary table into your notebook."),
                ("Составьте по 2 предложения на каждую строку таблицы.", "Make 2 sentences for each row of the table."),
                ("Проговорите вслух все тренировки урока, не подглядывая в ответ.", "Say every drill of the lesson aloud without looking at the answer.")],
    "sounds": [("Прослушайте и повторите пары слов 3 раза, следите за разницей звуков.", "Listen to and repeat the word pairs 3 times, minding the difference between the sounds."),
               ("Выучите наизусть один аят из урока и запишите его чтение голосом.", "Learn one verse from the lesson by heart and record yourself reciting it."),
               ("Повторите задания на аудирование без подсказок текста.", "Redo the listening tasks without showing the text.")],
    "speaking": [("Письменно ответьте на вопросы урока о себе.", "Write your own answers to the lesson's questions."),
                 ("Запишите рассказ о себе на 1 минуту по теме урока и отправьте репетитору.", "Record a 1-minute talk about yourself on the lesson's topic and send it to your tutor."),
                 ("Разыграйте диалоги урока с другом или членом семьи.", "Act out the lesson's dialogues with a friend or family member.")],
    "reading": [("Прочитайте тексты урока вслух 2 раза.", "Read the lesson's texts aloud twice."),
                ("Письменно ответьте на вопросы к текстам полными предложениями.", "Answer the questions about the texts in full sentences, in writing."),
                ("Перескажите один текст своими словами (3–4 предложения).", "Retell one text in your own words (3–4 sentences).")],
    "writing": [("Напишите в тетради каждую букву урока: по 2 строки всех форм.", "Write each letter of the lesson in your notebook: 2 lines of every form."),
                ("Перепишите слова урока по 3 раза.", "Copy the lesson's words 3 times each."),
                ("Сфотографируйте страницу и отправьте репетитору на проверку.", "Take a photo of the page and send it to your tutor for checking.")],
}


def _homework(lesson):
    words = []
    for s in lesson["steps"]:
        if s["t"] == "vocab":
            words += [w["ar"] for w in s["items"]][:8]
    items = []
    for ru, en in HW.get(lesson["kind"], HW["vocab"]):
        if "{words}" in ru:
            if not words:
                continue
            ru, en = ru.format(words="، ".join(words)), en.format(words="، ".join(words))
        items.append(tr(ru, en))
    return step("homework", T("الواجِبُ المَنْزِلِيُّ", "Домашнее задание", "Homework"), items=items)


def _minutes(lesson):
    n = len(lesson["steps"])
    return 60 if lesson["kind"] in ("grammar", "sounds", "speaking", "writing") or n >= 8 else 45


def unit(uid, part, lessons):
    for l in lessons:
        for s in l["steps"]:
            if s["t"] == "match":
                _letters_to_names(s)
        l["steps"] = [s for s in l["steps"] if s["t"] != "homework"] + [_homework(l)]
        l["mins"] = _minutes(l)
    book = uid[: uid.index("u")]
    out = os.path.join(ROOT, "public", "content", book)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, uid + ".json"), "w", encoding="utf-8") as f:
        json.dump({"id": uid, "part": part, "lessons": lessons}, f, ensure_ascii=False, indent=1)
    print("wrote", uid, sum(len(l["steps"]) for l in lessons), "steps")
