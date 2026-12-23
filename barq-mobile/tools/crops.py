# usage: crops.py hi_dir ann_dir out_dir pages...  -> writes p{page}_{i}.webp (max 480px)
import sys, json, os
from PIL import Image
hi, ann, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
extra = json.load(open(sys.argv[4])) if sys.argv[4].endswith('.json') else {}
pages = sys.argv[5:]
for p in pages:
    boxes = json.load(open(f'{ann}/b{p}.json'))
    im = Image.open(f'{hi}/p-0{p}.png').convert('RGB')
    allb = [(str(i), b) for i, b in enumerate(boxes)] + list(extra.get(p, {}).items())
    for name, (x, y, w, h) in allb:
        c = im.crop((x + 3, y + 3, x + w - 3, y + h - 3))
        if c.width > 480: c = c.resize((480, round(c.height * 480 / c.width)))
        c.save(f'{out}/p{p}_{name}.webp', quality=72)
