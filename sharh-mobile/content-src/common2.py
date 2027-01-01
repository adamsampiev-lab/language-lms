"""Shared helpers for Level 2 unit files (13 lessons: dialogue, sounds, grammar, listening + speaking, reading,
grammar, dialogue, grammar, listening + speaking, reading, grammar, guided writing, handwriting + spelling)."""
from common import *  # noqa: F401,F403
from common import T, tr, step

LISTEN_NOTE = tr("Текст можно открыть кнопкой, если аудио ещё нет.", "Open the text if the audio isn't ready yet.")
SEC = {
    "c": ("الاِسْتيعابُ", "Понимание", "Comprehension"), "v": ("المُفْرَداتُ", "Слова", "Vocabulary"),
    "g": ("تَدْريباتُ القَواعِدِ", "Грамматика", "Grammar"), "s": ("الأَصْواتُ", "Звуки", "Sounds"),
    "l": ("فَهْمُ المَسْموعِ", "Аудирование", "Listening"), "k": ("الكَلامُ", "Говорение", "Speaking"),
    "w": ("التَّعْبيرُ", "Письмо", "Writing"),
}
AD = "٠١٢٣٤٥٦٧٨٩"


def x(sec, n, ar, ru, en):
    """Title of an exercise with its section: «Понимание, упражнение 1: …»."""
    a, r, e = SEC[sec]
    return T(f"{a}. التَّدْريبُ ({AD[n]}): {ar}", f"{r}, упражнение {n}: {ru}", f"{e}, exercise {n}: {en}")


def qa(q, a):
    return {"q": q, "a": a}


def q3(q, opts, a=0, img=None):
    """Options turned round by a steady amount, so that the right one is not always first."""
    k = sum(map(ord, q + opts[0])) % len(opts)
    order = opts[k:] + opts[:k]
    return {**({"img": img} if img else {}), "q": q, "opts": [{"ar": o} for o in order], "a": order.index(opts[a])}


def tf(q, yes):
    return {"q": q, "opts": [{"ar": "صَحيحٌ"}, {"ar": "خَطَأٌ"}], "a": 0 if yes else 1}


def one_of(q, opts, right):
    """Options in a fixed order (past / present / future, noun / verb / particle)."""
    return {"q": q, "opts": [{"ar": o} for o in opts], "a": opts.index(right)}


def pairs(*ps):
    return [{"ar": a, "b": b} for a, b in ps]


def text(title, page, img, ar, ru, en):
    """A reading text with its translation; paragraphs are separated by a line break."""
    return step("text", title, page, img=img, ar=ar, tr=tr(ru, en))


def cues(*ps):
    """Drill lines: what is given and the model answer."""
    return [{"cue": a, "model": b if isinstance(b, list) else [b]} for a, b in ps]


def ex(*ts):
    """Example sentences to read and repeat: (Arabic, Russian, English)."""
    return [{"ar": a, "tr": tr(r, e)} for a, r, e in ts]


def group(q, right, wrong):
    """Pick the two words that belong to the group."""
    opts = [wrong[0], right[0], wrong[1], right[1], wrong[2]]
    return {"q": q, "opts": opts, "a": [1, 3]}


TF = ("اُكْتُبْ (صَحيحٌ) أَوْ (خَطَأٌ).", "верно или неверно?", "true or false?")
FIX = ("صَحِّحِ الجُمَلَ الخاطِئَةَ.", "исправьте неверные предложения.", "correct the false sentences.")
SHORT = ("أَجِبْ بِاخْتِصارٍ.", "ответьте кратко.", "give short answers.")
WARM = T("قَبْلَ القِراءَةِ: فَكِّرْ، ثُمَّ أَجِبْ.", "Перед чтением: подумайте и ответьте.", "Before you read: think and answer.")
READ = T("اِقْرَأِ النَّصَّ، ثُمَّ أَجِبْ عَنِ الأَسْئِلَةِ.", "Прочитайте текст, затем ответьте на вопросы.", "Read the text, then answer the questions.")
SUMMARY = T("مُلَخَّصُ القاعِدَةِ", "Сводка грамматики", "Grammar summary")
