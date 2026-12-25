"""Builds public/content: one JSON per converted unit, plus index.json (all units) and words.json.
Run: python3 content-src/build.py
CHECK=1  also writes the draft units, with their own lists in public/content/draft: the app shows them only to
         the admin and the co-admin, everyone else gets the same lists as without it
DRAFTS=1 shows the draft units to everyone (for local tests)"""
import glob, importlib.util, json, os, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lib import ROOT
from catalog import DRAFTS, LEVELS, units

# 1. run every unit file (b1/u01.py ...)
for path in sorted(glob.glob(os.path.join(HERE, "b*", "u*.py"))):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    spec.loader.exec_module(importlib.util.module_from_spec(spec))

content = os.path.join(ROOT, "public", "content")
SHOW, CHECK = os.environ.get("DRAFTS"), os.environ.get("CHECK")
shutil.rmtree(os.path.join(content, "draft"), ignore_errors=True)
if not SHOW and not CHECK:
    for uid in DRAFTS:
        path = os.path.join(content, uid[: uid.index("u")], uid + ".json")
        if os.path.exists(path):
            os.remove(path)

import morph


def lists(folder, hidden=()):
    """index.json (catalog + what is converted), words.json and forms.json; hidden units count as not converted."""
    index_units, words, seen = [], [], set()
    for u in units():
        path = os.path.join(content, f"b{u['book']}", u["id"] + ".json")
        if os.path.exists(path) and u["id"] not in hidden:
            data = json.load(open(path, encoding="utf-8"))
            by_n = {l["n"]: l for l in data["lessons"]}
            metas = []
            # lesson 0 (the alphabet) is not in the catalog
            for l in [x for x in data["lessons"] if x["n"] == 0 and u["lessons"]] + (u["lessons"] or data["lessons"]):
                full = by_n.get(l["n"])
                src = full or l
                metas.append({"n": l["n"], "kind": src["kind"], "title": src["title"],
                              "steps": len(full["steps"]) if full else 0, "mins": full.get("mins") if full else None})
            u["lessons"] = metas
            u["ready"] = True
            if u["id"] in DRAFTS and not SHOW:
                u["draft"] = True
            for l in data["lessons"]:
                for s in l["steps"]:
                    if s["t"] == "vocab":
                        for w in s["items"]:
                            key = (w["ar"], (w.get("tr") or {}).get("en"))
                            if key not in seen:
                                seen.add(key)
                                words.append({**w, "unit": u["id"]})
        else:
            u["ready"] = False
            for l in u["lessons"]:
                l["steps"] = 0
        index_units.append(u)

    # page numbers of the source stay in content-src: the app never shows them
    for u in index_units:
        for k in ("part", "pages"):
            u.pop(k, None)
        for l in u["lessons"]:
            l.pop("pages", None)
    books = [{"n": b, "level": level, **({"draft": True} if any(u.get("draft") and u["book"] == b for u in index_units) else {})}
             for b, level in LEVELS.items()]

    def dump(x, name):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            json.dump(x, f, ensure_ascii=False, separators=(",", ":"))

    os.makedirs(folder, exist_ok=True)
    dump({"books": books, "units": index_units}, "index.json")
    dump(words, "words.json")
    print("index:", len(index_units), "units,", sum(u["ready"] for u in index_units), "interactive;", len(words), "words")
    morph.build(folder)  # word forms (conjugation / declension tables)


# 2. the lists for everyone, and with CHECK=1 the lists for those who check the drafts
lists(content, hidden=() if SHOW else DRAFTS)
if CHECK and not SHOW:
    lists(os.path.join(content, "draft"))
