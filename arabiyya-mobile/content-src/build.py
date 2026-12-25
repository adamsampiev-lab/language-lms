"""Builds public/content: one JSON per converted unit, plus index.json (all units) and words.json.
Run: python3 content-src/build.py (DRAFTS=1 also builds the units not yet shown to students)"""
import glob, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lib import ROOT
from catalog import DRAFTS, LEVELS, units

# 1. run every unit file (b1/u01.py ...)
for path in sorted(glob.glob(os.path.join(HERE, "b*", "u*.py"))):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    spec.loader.exec_module(importlib.util.module_from_spec(spec))

content = os.path.join(ROOT, "public", "content")
if not os.environ.get("DRAFTS"):
    for uid in DRAFTS:
        path = os.path.join(content, uid[: uid.index("u")], uid + ".json")
        if os.path.exists(path):
            os.remove(path)

# 2. index: catalog + what is converted
index_units, words, seen = [], [], set()
for u in units():
    path = os.path.join(content, f"b{u['book']}", u["id"] + ".json")
    if os.path.exists(path):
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
books = [{"n": b, "level": level} for b, level in LEVELS.items()]


def dump(x, name):
    with open(os.path.join(content, name), "w", encoding="utf-8") as f:
        json.dump(x, f, ensure_ascii=False, separators=(",", ":"))


dump({"books": books, "units": index_units}, "index.json")
dump(words, "words.json")
print("index:", len(index_units), "units,", sum(u["ready"] for u in index_units), "interactive;", len(words), "words")

# 3. word forms (conjugation / declension tables)
import morph
morph.build(content)
