"""Builds public/content: one JSON per converted unit, plus index.json (all units) and words.json.
Run: python3 content-src/build.py"""
import glob, importlib.util, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lib import ROOT
from catalog import LEVELS, units

# 1. run every unit file (b1/u01.py ...)
for path in sorted(glob.glob(os.path.join(HERE, "b*", "u*.py"))):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    spec.loader.exec_module(importlib.util.module_from_spec(spec))

content = os.path.join(ROOT, "public", "content")
pages_dir = os.path.join(ROOT, "public", "pages")

# 2. index: catalog + what is converted
index_units, words, seen = [], [], set()
for u in units():
    path = os.path.join(content, f"b{u['book']}", u["id"] + ".json")
    if os.path.exists(path):
        data = json.load(open(path, encoding="utf-8"))
        by_n = {l["n"]: l for l in data["lessons"]}
        metas = []
        for l in u["lessons"] or data["lessons"]:
            full = by_n.get(l["n"])
            src = full or l
            metas.append({"n": l["n"], "kind": src["kind"], "title": src["title"], "pages": src["pages"],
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

books = []
for b, level in LEVELS.items():
    parts = []
    for p in "ab":
        pid = f"b{b}{p}"
        parts.append({"id": pid, "pagesAvailable": os.path.isdir(os.path.join(pages_dir, pid))})
    books.append({"n": b, "level": level, "parts": parts})

json.dump({"books": books, "units": index_units}, open(os.path.join(content, "index.json"), "w", encoding="utf-8"), ensure_ascii=False)
json.dump(words, open(os.path.join(content, "words.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("index:", len(index_units), "units,", sum(u["ready"] for u in index_units), "interactive;", len(words), "words")

# 3. word forms (conjugation / declension tables)
import morph
morph.build(content)
