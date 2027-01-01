"""Quick checks of Level 3-4 units. Usage: python3 tools/lint3.py b3u01 [...]: builds each unit and reports
words without vowel marks, repeated options or pairs, pictures that do not exist."""
import importlib.util, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "content-src"))
M = "\u064b-\u0652\u0670"
os.chdir(R)
import glob
KNOWN = set(re.findall(f"[ء-ي{M}]+", " ".join(open(f, encoding="utf-8").read() for f in glob.glob("content-src/b[12]/*.py") + ["tools/known3.txt"] if os.path.exists(f))))
for uid in sys.argv[1:]:
    b, n = uid[:2], uid[-2:]
    sp = importlib.util.spec_from_file_location("u", f"content-src/{b}/u{n}.py"); sp.loader.exec_module(importlib.util.module_from_spec(sp))
    d = json.load(open(f"public/content/{b}/{uid}.json", encoding="utf-8"))
    bad = {}
    for l in d["lessons"]:
        for k, s in enumerate(l["steps"], 1):
            at = f"{uid} L{l['n']} step {k} {s['t']}"
            js = json.dumps(s, ensure_ascii=False)
            for i in re.findall(r'"img": "([^"]+)"', js):
                m = re.match(r"(b\d):(u(\d+)_.+)", i) or re.match(r"()(u(\d+)_.+)", i)
                p = m and f"public/img/{m[1] or b}/{m[1] or b}u{int(m[3]):02d}/{m[2]}.svg"
                if not p or not os.path.exists(p): print(at, "NO PICTURE", i)
            for i in s.get("items", []):
                if isinstance(i, dict) and "opts" in i:
                    o = [x if isinstance(x, str) else x.get("ar") for x in i["opts"]]
                    if len(set(o)) < len(o): print(at, "same options", i)
                    if "…" in i.get("q", "") and i["q"].count("…") > 1: print(at, "two gaps", i["q"])
            if s["t"] == "match":
                A, B = [p["ar"] for p in s["pairs"]], [p.get("b") for p in s["pairs"]]
                if len(set(A)) < len(A) or len(set(B)) < len(B): print(at, "same pairs", A, B)
                if len(A) > 8: print(at, len(A), "pairs")
            ar = " ".join(x for x in re.findall(r'"([^"]*)"', js) if re.search("[ء-ي]", x))
            for w in re.findall(f"[ء-ي{M}]+", ar):
                c = re.sub(f"[{M}]", "", w)
                if len(c) > 2 and not re.search(f"[{M}]", w) and w not in KNOWN: bad.setdefault(w, at)
                if re.search("[\u064b-\u0650\u0652][\u064b-\u0650\u0652]", w): print(at, "double mark:", w)
    if bad: print(uid, "no marks:", " ".join(f"{w} ({a.split()[1]}/{a.split()[3]})" for w, a in bad.items()))
