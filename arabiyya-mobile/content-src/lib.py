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


# homework templates: (ru, en, do) where do = what the app checks itself: "listen" (every dialogue
# of the lesson played to the end 3 times), "words" (80% in the speed game or 60% in typing),
# "write" (text written in the app's window), None = an ordinary tick. No voice recordings.
HW = {
    "dialogue": [("Прослушайте каждый диалог урока 3 раза до конца.", "Listen to each dialogue of the lesson 3 times, to the end.", "listen"),
                 ("Выучите новые слова урока: {words}.", "Learn the new words: {words}.", "words"),
                 ("Напишите в окне 3 своих предложения с новыми словами.", "Write 3 sentences of your own with the new words in the window.", "write"),
                 ("Прочитайте диалог вслух по ролям.", "Read the dialogue aloud, taking both parts.", None)],
    "vocab": [("Выучите слова урока: «Карточки», затем «На скорость» или «Написать».", "Learn the lesson's words: Cards, then Speed or Write.", "words"),
              ("Напишите в окне по памяти 10 слов юнита с переводом.", "Write 10 words from this unit from memory, with their meaning, in the window.", "write"),
              ("Повторите упражнения урока ещё раз без ошибок.", "Do the lesson's exercises again until you make no mistakes.", None)],
    "grammar": [("Перепишите в окне таблицу «Сводка грамматики».", "Copy the grammar summary table in the window.", "write"),
                ("Напишите в окне по 2 предложения на каждую строку таблицы.", "Write 2 sentences for each row of the table in the window.", "write"),
                ("Проговорите вслух все тренировки урока, не подглядывая в ответ.", "Say every drill of the lesson aloud without looking at the answer.", None)],
    "sounds": [("Прослушайте и повторите пары слов 3 раза, следите за разницей звуков.", "Listen to and repeat the word pairs 3 times, minding the difference between the sounds.", None),
               ("Выучите наизусть один аят из урока.", "Learn one verse from the lesson by heart.", None),
               ("Повторите задания на аудирование без подсказок текста.", "Redo the listening tasks without showing the text.", None)],
    "listening": [("Прослушайте текст урока 3 раза, не открывая его, и перескажите вслух.", "Listen to the lesson's text 3 times without opening it, then retell it aloud.", None),
                  ("Напишите в окне, о чём этот текст (3–4 предложения).", "Write what the text is about in the window (3–4 sentences).", "write")],
    "speaking": [("Ответьте в окне на вопросы урока о себе.", "Answer the lesson's questions about yourself in the window.", "write"),
                 ("Напишите в окне рассказ о себе по теме урока (5–6 предложений).", "Write about yourself on the lesson's topic in the window (5–6 sentences).", "write"),
                 ("Разыграйте диалоги урока с другом или членом семьи.", "Act out the lesson's dialogues with a friend or family member.", None)],
    "reading": [("Прочитайте тексты урока вслух 2 раза.", "Read the lesson's texts aloud twice.", None),
                ("Ответьте в окне на вопросы к текстам полными предложениями.", "Answer the questions about the texts in full sentences in the window.", "write"),
                ("Напишите в окне пересказ одного текста своими словами (3–4 предложения).", "Retell one text in your own words in the window (3–4 sentences).", "write")],
    "writing": [("Напишите в окне каждую букву урока во всех формах.", "Write each letter of the lesson in all its forms in the window.", "write"),
                ("Напишите в окне слова урока по 3 раза.", "Write the lesson's words 3 times each in the window.", "write")],
}


def _homework(lesson):
    words = []
    for s in lesson["steps"]:
        if s["t"] == "vocab":
            words += [w["ar"] for w in s["items"]][:8]
    items = []
    has_dlg = any(s["t"] == "dialogue" for s in lesson["steps"])
    for ru, en, do in lesson.pop("hw", None) or HW.get(lesson["kind"], HW["vocab"]):  # "hw" = the lesson's own homework
        if "{words}" in ru:
            if not words:
                continue
            ru, en = ru.format(words="، ".join(words)), en.format(words="، ".join(words))
        if do == "listen" and not has_dlg:
            continue
        item = tr(ru, en)
        if do:
            item["do"] = do
        items.append(item)
    return step("homework", T("الواجِبُ المَنْزِلِيُّ", "Домашнее задание", "Homework"), items=items)


def _minutes(lesson):
    n = len(lesson["steps"])
    return 60 if lesson["kind"] in ("grammar", "sounds", "speaking", "writing") or n >= 8 else 45


def unit(uid, part, lessons):
    for l in lessons:
        for s in l["steps"]:
            if s["t"] == "match":
                _letters_to_names(s)
        l["steps"] = [s for s in l["steps"] if s["t"] != "homework"] + ([_homework(l)] if l["n"] else [])  # lesson 0 (the alphabet) has none
        l["mins"] = _minutes(l)
    import rules
    rules.attach(uid, lessons)
    book = uid[: uid.index("u")]
    out = os.path.join(ROOT, "public", "content", book)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, uid + ".json"), "w", encoding="utf-8") as f:
        # the page numbers of the source stay here: the app never shows them
        bare = [{**{k: v for k, v in l.items() if k != "pages"}, "steps": [{k: v for k, v in s.items() if k != "page"} for s in l["steps"]]} for l in lessons]
        json.dump({"id": uid, "lessons": bare}, f, ensure_ascii=False, separators=(",", ":"))
    print("wrote", uid, sum(len(l["steps"]) for l in lessons), "steps")
