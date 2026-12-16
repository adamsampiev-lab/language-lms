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

def unit(uid, part, lessons):
    book = uid[: uid.index("u")]
    out = os.path.join(ROOT, "public", "content", book)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, uid + ".json"), "w", encoding="utf-8") as f:
        json.dump({"id": uid, "part": part, "lessons": lessons}, f, ensure_ascii=False, indent=1)
    print("wrote", uid, sum(len(l["steps"]) for l in lessons), "steps")
