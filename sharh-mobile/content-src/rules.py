"""The «Правило» step of the grammar lessons (owner 2026-12-25): an explanation before the practice.
A lesson keeps it in its own field `rule`, outside `steps`: step numbers are saved in the students'
progress, so nothing may be inserted between them.
R(exercises, heading, text, scheme, examples, mistake): texts are (ru, en, ar); exercises are the numbers
of the grammar lesson's steps this part explains (the button «Правило» in an exercise shows only those)."""

import json, os, re, sys


def L(ru, en, ar):
    return {"ar": ar, "ru": ru, "en": en}


# captions under the words of a scheme
LAB = {
    "who": L("кто", "who", "مَنْ"), "whatis": L("кем является", "what they are", "الخَبَرُ"), "ask": L("вопрос", "question", "سُؤالٌ"),
    "this": L("это", "this", "الإِشارَةُ"), "my": L("мой", "my", "لي"), "wherefrom": L("откуда", "where from", "مِنْ أَيْنَ"),
    "the": L("тот самый", "the", "التَّعْريفُ"), "thing": L("предмет", "thing", "الشَّيْءُ"), "she": L("она", "she", "هِيَ"), "he": L("он", "he", "هُوَ"),
    "name": L("имя", "name", "الاِسْمُ"), "his": L("его", "his", "لَهُ"), "verb": L("действие", "action", "الفِعْلُ"), "in": L("в", "in", "في"),
    "place": L("место", "place", "المَكانُ"), "want": L("хочу", "I want", "الطَّلَبُ"), "please": L("пожалуйста", "please", "مِنْ فَضْلِكَ"),
    "how": L("как", "how", "كَيْفَ"), "howmany": L("сколько", "how many", "العَدَدُ"), "one": L("единственное число", "singular", "مُفْرَدٌ"), "where": L("где", "where", "أَيْنَ"),
    "floor": L("этаж", "floor", "الدَّوْرُ"), "which": L("который", "which", "أَيّ"), "wehave": L("у нас есть", "we have", "لَدَيْنا"),
    "adj": L("какой", "what kind", "الصِّفَةُ"), "hour": L("час", "hour", "السّاعَةُ"), "you": L("ты", "you", "أَنْتَ"), "i": L("я", "I", "أَنا"),
    "tom": L("мужчине", "to a man", "لِلْمُذَكَّرِ"), "tof": L("женщине", "to a woman", "لِلْمُؤَنَّثِ"), "will": L("будущее", "future", "المُسْتَقْبَلُ"),
    "on": L("на", "on", "عَلى"), "what": L("что", "what", "ماذا"), "dont": L("не", "don't", "النَّهْيُ"), "some": L("немного", "some", "بَعْضٌ"),
    "to": L("куда", "to", "إِلى"), "going": L("иду", "going", "ذاهِبٌ"), "cmd": L("сделай!", "do it!", "الأَمْرُ"), "far": L("далеко", "far", "بَعيدٌ"),
    "from": L("от, из", "from", "مِنْ"), "willbe": L("буду", "I will be", "سَأَكونُ"), "ofwhat": L("чего", "of what", "المُضافُ إِلَيْهِ"),
    "did": L("сделал", "did", "الماضي"), "does": L("делает", "does", "المُضارِعُ"), "iwork": L("работаю", "I work", "العَمَلُ"),
    "num": L("число", "number", "العَدَدُ"), "many": L("множественное число", "plural", "جَمْعٌ"), "ihave": L("у меня есть", "I have", "لي"),
    "price": L("цена", "price", "السِّعْرُ"), "and": L("и", "and", "العَطْفُ"), "we": L("мы", "we", "نَحْنُ"), "when": L("когда", "when", "مَتى"),
    "it": L("его", "it", "الضَّميرُ"), "season": L("время года", "season", "الفَصْلُ"), "ago": L("назад", "ago", "قَبْلَ"),
    "withme": L("у меня с собой", "I have on me", "مَعي"), "whodid": L("кто сделал", "who did it", "الفاعِلُ"), "with": L("с кем", "with whom", "مَعَ"),
    "takes": L("длится", "takes", "المُدَّةُ"), "call": L("обращение", "calling", "النِّداءُ"), "no": L("нет", "no", "الجَوابُ"), "not": L("не", "not", "النَّفْيُ"),
    "coming": L("прибыл", "coming", "قادِمٌ"), "yesno": L("да или нет", "yes or no", "نَعَمْ أَوْ لا"), "month": L("месяц", "month", "الشَّهْرُ"),
    "two": L("два", "two", "المُثَنّى"), "after": L("после", "after", "بَعْدَ"), "feel": L("чувствую", "I feel", "الشُّعورُ"), "pain": L("сильную боль", "strong pain", "الأَلَمُ"),
    "asked": L("попросил", "asked", "الطَّلَبُ"), "fromme": L("меня", "me", "مِنّي"), "giveup": L("отказаться от", "to give up", "التَّرْكُ"),
    "for": L("чтобы", "in order to", "السَّبَبُ"), "whom": L("с кем", "whom", "مَنْ"), "by": L("на чём", "by what", "الوَسيلَةُ"),
    "prep": L("предлог", "preposition", "حَرْفُ الجَرِّ"), "gen": L("слово с ـِ", "noun with ـِ", "الاِسْمُ المَجْرورُ"), "present": L("настоящее", "present", "المُضارِعُ"),
    "noun": L("имя", "noun", "الاِسْمُ"), "particle": L("частица", "particle", "الحَرْفُ"),
    "obj": L("кого, что", "whom, what", "المَفْعولُ بِهِ"), "subj": L("о чём говорим", "what we talk about", "المُبْتَدَأُ"), "pred": L("что о нём говорим", "what we say about it", "الخَبَرُ"),
    "masc": L("мужской род", "masculine", "مُذَكَّرٌ"), "fem": L("женский род", "feminine", "مُؤَنَّثٌ"), "third": L("о ком говорят", "spoken about", "الغائِبُ"), "second": L("к кому обращаются", "spoken to", "المُخاطَبُ"), "near": L("близко", "near", "لِلْقَريبِ"), "away": L("далеко", "far", "لِلْبَعيدِ"), "ofpast": L("было", "past", "الماضي"), "offuture": L("будет", "future", "المُسْتَقْبَلُ"), "owned": L("что", "what", "المُضافُ"), "owner": L("чей, чего", "whose, of what", "المُضافُ إِلَيْهِ"), "more": L("много", "many", "الجَمْعُ"), "single": L("один", "one", "المُفْرَدُ"), "stem": L("действие", "action", "الفِعْلُ"), "ending": L("кто", "who", "الضَّميرُ"), "first": L("кто говорит", "the speaker", "المُتَكَلِّمُ"),
    "youall": L("вы", "you (all)", "أَنْتُمْ"), "travel": L("едем", "we travel", "السَّفَرُ"),
}


def R(ex, head, text, scheme, examples, warn):
    return {"x": ex, "h": L(*head), "p": L(*text), "f": [[LAB[k], w] for k, w in scheme],
            "e": [{"ar": a, "tr": {"ru": ru, "en": en}} for a, ru, en in examples], "w": L(*warn)}


def attach(uid, lessons):
    """Puts the unit's rule on its grammar lesson. Returns nothing."""
    import rules_a, rules_b, rules_2
    from lib import ROOT
    sys.path.insert(0, os.path.join(ROOT, "tools", "tts"))
    from make_list import audio_key
    clips = json.load(open(os.path.join(ROOT, "public", "audio", "manifest.json"), encoding="utf-8"))
    n = int(uid[-2:])
    level1 = uid.startswith("b1")
    # Levels 3 and 4 keep the rule in the unit file: lesson["rules"]
    own = {l["n"]: l.pop("rules") for l in lessons if "rules" in l}
    unit_rules = own or (getattr(rules_a if n < 9 else rules_b, f"U{n}") if level1 else getattr(rules_2, uid.upper()))
    for l in lessons:
        if l["kind"] == "grammar":
            # Level 1 has one grammar lesson in a unit, Level 2 has four: {lesson number: parts}
            parts = l["rule"] = unit_rules if level1 else unit_rules[l["n"]]
            # an example taken from the lesson is recorded with its role («ط١: …»): point to that recording
            said = {re.sub(r"^ط[١٢]: ", "", x): x for s in l["steps"] if s["t"] == "drill"
                    for x in s["example"] + [m for it in s["items"] for m in it["model"]]}
            for part in parts:
                for e in part["e"]:
                    if e["ar"] in said and audio_key(e["ar"]) not in clips and audio_key(said[e["ar"]]) in clips:
                        e["say"] = said[e["ar"]]
