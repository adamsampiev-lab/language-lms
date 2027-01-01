"""Level 4, Unit 7: pictures u7_*."""
from b3kit import *
from b4unit1 import cave


def quran():
    """An open Quran with ornament on a wooden stand, light above."""
    g = '<rect width="640" height="480" fill="#1F4E46"/><circle cx="320" cy="190" r="220" fill="#F2D48A" opacity=".16"/><circle cx="320" cy="190" r="140" fill="#F8E4A8" opacity=".22"/><rect y="400" width="640" height="80" fill="#7E4E2B"/>'
    g += '<path d="M200,420 L400,300 M440,420 L240,300" stroke="#B9783C" stroke-width="24" stroke-linecap="round"/>'
    g += '<path d="M320,340 Q220,262 90,292 V130 Q220,102 320,180 Q420,102 550,130 V292 Q420,262 320,340 Z" fill="#8C3B4E"/><path d="M320,324 Q222,250 104,278 V116 Q222,92 320,168 Z M320,324 Q418,250 536,278 V116 Q418,92 320,168 Z" fill="#FFF8E6"/>'
    g += '<path d="M118,260 V132 Q216,112 304,176 V298 Q216,238 118,260 Z M522,260 V132 Q424,112 336,176 V298 Q424,238 522,260 Z" fill="none" stroke="#D4A437" stroke-width="7"/>'
    g += "".join(f'<path d="M140,{160 + i * 22} Q214,{146 + i * 22} 284,{196 + i * 20} M500,{160 + i * 22} Q426,{146 + i * 22} 356,{196 + i * 20}" fill="none" stroke="#4B3A2A" stroke-width="5" stroke-dasharray="26 7 14 8 34 9" stroke-linecap="round"/>' for i in range(4))
    return svg(g + '<path d="M312,176 h16 v196 l-8,-12 l-8,12 Z" fill="#C0392B"/>')


def arch():
    """An arcade of tiled arches with a few Arabic letters: a school of language."""
    g = '<rect width="640" height="480" fill="#E9D3A6"/><rect y="400" width="640" height="80" fill="#B98D5A"/>'
    for i, (x, ch, c) in enumerate(((30, "ع", "#2E6B57"), (230, "ض", "#2F5D8A"), (430, "ق", "#8C3B4E"))):
        g += f'<path d="M{x},400 V190 Q{x + 90},60 {x + 180},190 V400 Z" fill="{c}"/><path d="M{x + 18},400 V200 Q{x + 90},92 {x + 162},200 V400 Z" fill="#FBF1DA"/>' + f'<text x="{x + 90}" y="310" font-size="130" font-weight="700" text-anchor="middle" fill="{c}" font-family="Noto Naskh Arabic, serif">{ch}</text>'
    return svg(g + "".join(f'<path d="M{x},34 l16,16 l-16,16 l-16,-16 Z" fill="{c}"/>' for x, c in zip(range(30, 640, 58), ["#2E6B57", "#D4A437", "#2F5D8A", "#8C3B4E"] * 3)))


def wall():
    """A fine wall with a single empty place for a brick in the corner."""
    g = sky("#CFE6F2", "#F6E9CE") + sun(550, 70, .6) + '<rect y="410" width="640" height="70" fill="#CDB684"/>'
    for r in range(7):
        for c in range(7):
            x, y = 92 + c * 76 - (38 if r % 2 else 0), 120 + r * 42
            if (r, c) == (1, 6): continue
            x0, x1 = max(x, 92), min(x + 72, 560)
            if x1 - x0 > 8: g += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="38" rx="4" fill="{("#D98E5A", "#CF8350", "#E09A66")[(r * 3 + c) % 3]}"/>'
    g = g.replace('<rect y="410"', '<rect x="86" y="114" width="480" height="300" rx="6" fill="#F4E8CE"/><rect y="410"', 1)
    g += '<rect x="510" y="162" width="50" height="38" fill="#6E4A34" stroke="#8C3B4E" stroke-width="5"/>'
    return svg(g + '<path d="M76,118 L326,40 L576,118 Z" fill="#8C3B4E"/>' + leafy_tree(34, 420, .6) + leafy_tree(612, 424, .6))


def vine(x, y, alive):
    c, b = ("#4F8F3F", "#7B3F7D") if alive else ("#B08A55", "#8A6A3C")
    g = f'<path d="M{x},{y} q-8,-50 6,-96 M{x + 6},{y - 90} q-34,-22 -50,-4 M{x + 6},{y - 90} q34,-22 52,0" fill="none" stroke="#7E5A34" stroke-width="8" stroke-linecap="round"/>'
    if alive:
        g += "".join(f'<path d="M{x + d},{y - 96 + e} q18,-20 34,0 q4,20 -17,26 q-20,-6 -17,-26 Z" fill="{c}"/>' for d, e in ((-62, -6), (-34, -22), (-6, -26), (22, -20), (44, -4)))
        g += "".join(f'<g fill="{b}">' + "".join(f'<circle cx="{x + d + dx}" cy="{y - 62 + dy}" r="6.5"/>' for dx, dy in ((-9, 0), (0, 0), (9, 0), (-5, 10), (5, 10), (0, 20))) + '</g>' for d in (-36, 42))
    return g


def gardens():
    """Two gardens of vines with tall palms around and a river between them."""
    g = sky("#CFE6F2", "#F3EBD8") + sun(320, 66, .6) + '<path d="M0,250 Q160,210 320,240 Q480,210 640,250 V480 H0 Z" fill="#9CC077"/><path d="M290,236 Q310,300 270,360 Q240,420 260,480 H390 Q400,410 370,350 Q340,290 346,236 Z" fill="#6FB1D0"/><path d="M314,270 q8,20 -4,44 M330,360 q-10,26 0,56" stroke="#C9E6F2" stroke-width="6" fill="none" stroke-linecap="round"/>'
    g += "".join(palm(x, y, s) for x, y, s in ((40, 300, .95), (150, 270, .75), (600, 300, .95), (490, 270, .75)))
    return svg(g + "".join(vine(x, y, True) for x, y in ((80, 420), (190, 400), (470, 400), (580, 420))))


def ruin():
    """The same gardens dried up."""
    g = '<rect width="640" height="480" fill="#D8C5A4"/><path d="M0,250 Q160,210 320,240 Q480,210 640,250 V480 H0 Z" fill="#B99A68"/><path d="M290,236 Q310,300 270,360 Q240,420 260,480 H390 Q400,410 370,350 Q340,290 346,236 Z" fill="#9A7C4E"/><path d="M300,290 l24,18 l-16,26 l30,20 M290,400 l34,10 l-8,30 l30,16 M340,260 l-14,20" stroke="#6E5632" stroke-width="5" fill="none"/>'
    for x, y in ((40, 300), (150, 270), (600, 300), (490, 270)):
        g += f'<path d="M{x},{y} q-10,-60 4,-130" stroke="#7E6A48" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M{x + 4},{y - 130} q-26,6 -34,40 M{x + 4},{y - 130} q26,6 34,40 M{x + 4},{y - 130} q-8,20 -6,44" stroke="#8A7346" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += "".join(vine(x, y, False) for x, y in ((80, 420), (190, 400), (470, 400), (580, 420))) + "".join(f'<path d="M{x},{y} q10,-8 20,0 q-10,8 -20,0 Z" fill="#8A6A3C"/>' for x, y in ((60, 440), (120, 452), (210, 430), (440, 440), (520, 456), (600, 440), (160, 466)))
    return svg(g)


CAST["rich"] = dict(g="m", skin="m", top="thobe", cloth="#7B2D3B", head="ghutra", ghutra="white", beard="short")
CAST["poor"] = dict(g="m", skin="m", top="thobe", cloth="#A98F68", hair="black", beard="full", head="cap")
GR = sky("#CFE6F2", "#F3EBD8") + '<path d="M0,300 Q320,250 640,300 V480 H0 Z" fill="#9CC077"/>' + palm(320, 340, 1.1) + palm(60, 320, .9) + palm(590, 320, .9)
M = {"u7_book": quran(), "u7_arch": arch(), "u7_cave": cave(), "u7_wall": wall(), "u7_talk": two(park(), "teen2", "man3", "talk", "stand"), "u7_gardens": gardens(), "u7_brothers": two(GR, "rich", "poor", "talk", "stand"), "u7_ruin": ruin()}
