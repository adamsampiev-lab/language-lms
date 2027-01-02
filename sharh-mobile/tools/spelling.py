"""Spelling of this app, applied to the built lessons (the texts themselves come from Yusr and stay as they are).
Owner, 2027-01-02: «Аллах» is written «Аллагь» (the sound ه), in every case and inside names («Абдуллагь»).
More words: add a pair to RULES. Runs after content-src/build.py (npm run content, tools/from-yusr.sh)."""
import glob, os, re

RULES = [(r"([Лл]л[аоя])х", r"\1гь")]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "content")
n = 0
for f in glob.glob(os.path.join(root, "**", "*.json"), recursive=True):
    with open(f, encoding="utf-8") as h:
        old = h.read()
    new = old
    for a, b in RULES:
        new, k = re.subn(a, b, new)
        n += k
    if new != old:
        with open(f, "w", encoding="utf-8") as h:
            h.write(new)
print("spelling:", n, "words")
