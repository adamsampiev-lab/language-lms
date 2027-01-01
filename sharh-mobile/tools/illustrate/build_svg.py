"""Animated pictures, style «живая мини-сцена» (owner 2026-12-24): unitN.py -> public/img/b1/b1uNN/<id>.svg,
b2unitN.py -> public/img/b2/b2uNN/<id>.svg.
Text is turned into outlines (text2path.py), so each picture is a plain file that the app shows with <img>:
the movement (SMIL) runs there, no font is needed and ids can't clash between pictures.
Usage: python3 build_svg.py [units...], e.g. 15 b2u1 (no units = all of Level 1)"""
import importlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from text2path import outline
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'img')
for a in sys.argv[1:] or map(str, range(1, 17)):
    book, n = a.split('u') if 'u' in a else ('b1', a)
    unit = f'{book}u{int(n):02d}'
    mod = importlib.import_module(f'unit{int(n)}' if book == 'b1' else f'{book}unit{int(n)}')
    d = os.path.join(OUT, book, unit); os.makedirs(d, exist_ok=True)
    total = 0
    for k, svg in mod.M.items():
        svg = outline(svg)
        svg = re.sub(r'(?<![\d.])([1-9]\d*\.\d)\d+', r'\1', svg)
        if 'xmlns=' not in svg[:200]:
            svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        with open(os.path.join(d, f'{k}.svg'), 'w') as f:
            f.write(svg)
        total += len(svg.encode())
    print(unit, len(mod.M), 'pictures', total // 1024, 'KB')
