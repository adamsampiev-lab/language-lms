"""Level 4, Unit 11: pictures u11_*."""
from b3kit import *


def doors():
    """Three doors in a hall; light comes from the open one."""
    g = '<rect width="640" height="480" fill="#33405E"/><rect y="390" width="640" height="90" fill="#232D45"/>'
    for x, c in ((50, "#5A6788"), (450, "#5A6788")):
        g += f'<rect x="{x}" y="120" width="140" height="272" rx="6" fill="{c}"/><rect x="{x + 18}" y="142" width="104" height="96" rx="4" fill="none" stroke="#46526F" stroke-width="7"/><rect x="{x + 18}" y="258" width="104" height="112" rx="4" fill="none" stroke="#46526F" stroke-width="7"/><circle cx="{x + 122}" cy="250" r="8" fill="#F2C14E"/>'
    g += '<path d="M245,392 V90 H395 V392 Z" fill="#FFE9A8"/><path d="M245,392 L150,480 H490 L395,392 Z" fill="#FFE9A8" opacity=".55"/><path d="M245,90 L190,64 V420 L245,392 Z" fill="#7E4E2B"/><circle cx="208" cy="250" r="8" fill="#F2C14E"/>' + sun(320, 180, .9)
    return svg(g)


def road():
    """A way on a map: from a fire through four towns to the palms."""
    g = '<rect width="640" height="480" fill="#C9A777"/><path d="M36,46 Q180,26 320,42 T606,40 L598,436 Q430,452 320,436 T44,440 Z" fill="#F5E7C4"/><path d="M36,46 Q180,26 320,42 T606,40 L598,436 Q430,452 320,436 T44,440 Z" fill="none" stroke="#A98250" stroke-width="5"/>'
    g += '<path d="M540,150 Q470,90 400,130 T280,120 T170,150 Q110,190 190,230 T360,260 T330,350" stroke="#B9483C" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round" fill="none"/>'
    g += '<path d="M514,166 h56 l-10,26 h-36 Z" fill="#8A6039"/><path d="M542,92 Q516,130 522,150 Q528,168 542,168 Q558,168 564,150 Q566,124 542,92 Z" fill="#E8792F"/><path d="M542,126 Q530,146 534,156 Q542,166 552,156 Q556,144 542,126 Z" fill="#F9D15C"/>'
    for x, y, c in ((400, 130, "#7C8FB0"), (280, 120, "#9C7BA8"), (172, 156, "#6B9C8A"), (196, 234, "#B98A52")):
        g += f'<rect x="{x - 30}" y="{y - 24}" width="60" height="36" fill="{c}"/><path d="M{x - 30},{y - 24} l15,-18 l15,18 l15,-18 l15,18 Z" fill="{c}"/><path d="M{x - 8},{y + 12} v-16 q8,-10 16,0 v16 Z" fill="#F5E7C4"/>'
    return svg(g + '<path d="M210,410 l20,-22 l18,22 l20,-16 l16,16 Z M420,410 l20,-22 l18,22 l20,-16 l16,16 Z" fill="#6E6257"/>' + palm(310, 420, .5) + palm(352, 424, .6) + palm(390, 418, .45))


def palms():
    """Palms with dates and a basket; the small white mosque of Quba far away."""
    g = sky("#BFE0EF", "#F8EBCF") + sun(540, 76, .8) + '<path d="M0,330 Q160,290 320,330 T640,320 V480 H0 Z" fill="#E3C488"/><rect x="380" y="272" width="120" height="60" fill="#FFFDF6"/><path d="M412,272 q28,-44 56,0 Z" fill="#FFFDF6"/><rect x="500" y="222" width="20" height="110" fill="#FFFDF6"/><path d="M496,222 h28 l-14,-24 Z" fill="#5FA08C"/><path d="M428,332 v-28 q12,-14 24,0 v28 Z" fill="#8A6A48"/>'
    g += palm(140, 430, 1.35) + palm(290, 400, .8) + palm(590, 420, 1.0)
    g += '<path d="M356,392 h130 l-16,66 h-98 Z" fill="#B98A52"/><path d="M360,410 h122 M364,428 h114 M370,446 h102" stroke="#96693A" stroke-width="5"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="8" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, r, c in ((372, 388, 20, "#7A3F1D"), (396, 380, -20, "#8F4D25"), (420, 374, 10, "#7A3F1D"), (446, 380, 30, "#8F4D25"), (468, 388, -10, "#7A3F1D"), (408, 392, 0, "#8F4D25"), (436, 392, -16, "#7A3F1D")))
    return svg(g)


def scales():
    """A balance: a green tick outweighs a red cross."""
    g = '<rect width="640" height="480" fill="#E4ECE4"/><rect y="400" width="640" height="80" fill="#9A6A3C"/><rect x="308" y="90" width="24" height="300" rx="8" fill="#C98A2E"/><path d="M230,400 Q320,350 410,400 Z" fill="#C98A2E"/><circle cx="320" cy="88" r="20" fill="#F2C14E"/><path d="M130,170 L510,90" stroke="#C98A2E" stroke-width="16" stroke-linecap="round"/>'
    for x, y, c in ((130, 170, 1), (510, 90, 0)):
        g += f'<path d="M{x},{y} L{x - 76},{y + 150} M{x},{y} L{x + 76},{y + 150}" stroke="#A8702A" stroke-width="5"/><path d="M{x - 90},{y + 150} H{x + 90} Q{x + 70},{y + 196} {x},{y + 196} Q{x - 70},{y + 196} {x - 90},{y + 150} Z" fill="#F2C14E"/>'
        g += f'<circle cx="{x}" cy="{y + 106}" r="44" fill="{"#3E9B5F" if c else "#C8463C"}"/>' + (f'<path d="M{x - 20},{y + 108} l14,16 l28,-34" stroke="#FFF" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if c else f'<path d="M{x - 16},{y + 90} l32,32 M{x + 16},{y + 90} l-32,32" stroke="#FFF" stroke-width="12" stroke-linecap="round"/>')
    return svg(g)


def light():
    """Night, a hill path to tents; a light like a lantern on a staff by the path."""
    g = sky("#16233F", "#3D4D78") + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF3CF"/>' for x, y, r in ((60, 60, 3), (150, 110, 4), (250, 50, 3), (360, 90, 3), (600, 60, 4), (560, 140, 3), (90, 170, 3)))
    g += '<path d="M640,220 Q480,190 400,270 T140,370 L0,390 V480 H640 Z" fill="#6B5B4B"/><path d="M640,250 Q520,240 440,310 T200,400 L150,480 H300 Q360,400 480,350 T640,290 Z" fill="#9C8362"/>'
    for x, y in ((70, 400), (160, 430)):
        g += f'<path d="M{x - 60},{y + 30} L{x},{y - 50} L{x + 60},{y + 30} Z" fill="#A8703C"/><path d="M{x - 12},{y + 30} L{x},{y - 16} L{x + 12},{y + 30} Z" fill="#F9D15C"/>'
    return svg(g + '<circle cx="452" cy="130" r="104" fill="#FFE08A" opacity=".18"/><circle cx="452" cy="130" r="64" fill="#FFE08A" opacity=".32"/><path d="M452,142 L470,312" stroke="#7E4E2B" stroke-width="11" stroke-linecap="round"/><path d="M452,90 q24,30 24,48 a24,24 0 0 1 -48,0 q0,-18 24,-48 Z" fill="#FFD75E"/><path d="M452,116 q11,16 11,25 a11,11 0 0 1 -22,0 q0,-9 11,-25 Z" fill="#FFF8DC"/>')


def bull(x, y, s, c, d, f=1):
    g = "".join(f'<rect x="{a}" y="-76" width="24" height="76" rx="7" fill="{e}"/><rect x="{a}" y="-12" width="24" height="12" rx="3" fill="#2A2420"/>' for a, e in ((-80, d), (50, d), (-104, c), (74, c)))
    g += f'<path d="M-112,-140 Q-112,-170 -76,-172 Q40,-196 90,-184 Q114,-166 106,-110 L98,-64 L-100,-62 Z" fill="{c}"/><path d="M-110,-150 Q-134,-110 -126,-66" stroke="{d}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M78,-178 Q92,-212 130,-208 Q168,-200 172,-150 Q166,-118 138,-118 Q100,-120 92,-144 Z" fill="{c}"/><path d="M136,-138 Q172,-146 176,-132 Q176,-110 148,-110 Q130,-114 136,-138 Z" fill="#D9A79A"/><path d="M98,-196 Q78,-210 70,-192 Q80,-176 100,-180 Z" fill="{d}"/><path d="M106,-206 Q88,-236 104,-256 M138,-206 Q160,-226 150,-256" stroke="#F0E2C0" stroke-width="11" fill="none" stroke-linecap="round"/><circle cx="138" cy="-172" r="8" fill="#FFF"/><circle cx="140" cy="-172" r="5" fill="#1B1F24"/>'
    return f'<g transform="translate({x},{y}) scale({s * f},{s})">{g}</g>'


def bulls():
    """Three bulls together in a wood; a lion looks at them from behind a bush."""
    g = sky("#CDE6D8", "#EEF3D2") + leafy_tree(80, 300, 1.0) + leafy_tree(250, 270, .8) + leafy_tree(560, 290, 1.1) + '<path d="M0,290 Q320,250 640,290 V480 H0 Z" fill="#8DB765"/>'
    g += bull(190, 360, .78, "#FBF7EE", "#D6CDBD") + bull(118, 440, .84, "#3C3632", "#221E1C") + bull(290, 458, .84, "#B4532F", "#8A3A1E")
    g += '<g transform="translate(536,330)"><circle r="74" fill="#9A5524"/>' + "".join(f'<circle cx="{round(66 * __import__("math").cos(a * .628))}" cy="{round(66 * __import__("math").sin(a * .628))}" r="22" fill="#9A5524"/>' for a in range(10)) + '<circle cx="-34" cy="-46" r="15" fill="#E0A24A"/><circle cx="34" cy="-46" r="15" fill="#E0A24A"/><ellipse rx="48" ry="50" fill="#E9B45C"/><path d="M-30,-18 l20,7 M30,-18 l-20,7" stroke="#6E3A17" stroke-width="6" stroke-linecap="round"/><circle cx="-18" cy="-2" r="6" fill="#22262B"/><circle cx="18" cy="-2" r="6" fill="#22262B"/><ellipse cy="24" rx="24" ry="18" fill="#F7DFAE"/><path d="M-9,13 h18 l-9,10 Z" fill="#6E3A17"/><path d="M0,22 v7 q-8,8 -14,1 M0,29 q8,8 14,1" stroke="#6E3A17" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
    g += '<path d="M430,480 Q420,400 470,410 Q480,370 530,394 Q570,368 596,404 Q640,396 640,430 V480 Z" fill="#4F8A4A"/>'
    return svg(g)


def village():
    """The village square: a big tree with benches round it, houses, a mosque."""
    g = sky("#CFE6F2", "#F6E9CE") + cloud(500, 70, .7) + '<path d="M0,300 Q320,270 640,300 V480 H0 Z" fill="#E1C793"/>'
    for x, w, h, c in ((10, 120, 110, "#D9AE7C"), (510, 120, 120, "#CF9A68"), (400, 100, 90, "#E3C08C")):
        g += f'<rect x="{x}" y="{330 - h}" width="{w}" height="{h}" fill="{c}"/><rect x="{x - 6}" y="{324 - h}" width="{w + 12}" height="14" fill="#A8703C"/><path d="M{x + w // 2 - 16},330 v-46 q16,-20 32,0 v46 Z" fill="#7E4E2B"/><rect x="{x + 12}" y="{350 - h}" width="18" height="20" fill="#7E4E2B"/>'
    g += '<rect x="148" y="236" width="100" height="94" fill="#FBF4E2"/><path d="M158,236 q40,-62 80,0 Z" fill="#5FA08C"/><rect x="252" y="160" width="22" height="170" fill="#FBF4E2"/><path d="M247,160 h32 l-16,-32 Z" fill="#5FA08C"/><path d="M184,330 v-36 q14,-20 28,0 v36 Z" fill="#8A6A48"/>'
    return svg(g + leafy_tree(340, 410, 1.15) + '<ellipse cx="340" cy="426" rx="150" ry="26" fill="#C7A66C"/><path d="M200,412 h84 M396,412 h84 M214,412 v30 M270,412 v30 M410,412 v30 M466,412 v30 M280,446 h120 M296,446 v28 M384,446 v28" stroke="#8A6039" stroke-width="12" stroke-linecap="round"/>')


def wheat():
    """A heavy sack of wheat by a closed door."""
    g = '<rect width="640" height="480" fill="#E3C08C"/><path d="M0,0 H640 V26 H0 Z" fill="#A8703C"/><rect y="400" width="640" height="80" fill="#C9A265"/><path d="M90,400 V130 q90,-84 180,0 V400 Z" fill="#7E4E2B"/><path d="M180,84 V400" stroke="#5E3416" stroke-width="6"/><circle cx="162" cy="262" r="9" fill="#F2C14E"/><circle cx="198" cy="262" r="9" fill="#F2C14E"/><rect x="470" y="96" width="100" height="100" fill="#7E4E2B"/><path d="M520,96 v100 M470,146 h100" stroke="#E3C08C" stroke-width="8"/>'
    g += '<path d="M350,440 Q320,330 380,262 L366,232 H494 L480,262 Q544,330 512,440 Z" fill="#D8BE8E"/><path d="M374,262 H486" stroke="#8A5E33" stroke-width="11" stroke-linecap="round"/><path d="M366,232 H494 L486,256 H374 Z" fill="#E8D3A8"/>'
    g += '<g transform="translate(430,410)"><path d="M0,0 V-110" stroke="#B9822F" stroke-width="7"/>' + "".join(f'<ellipse cx="{d}" cy="{-44 - i * 20}" rx="9" ry="15" fill="#E0A238" transform="rotate({r} {d} {-44 - i * 20})"/>' for i in range(4) for d, r in ((-12, -30), (12, 30))) + '<ellipse cy="-126" rx="8" ry="15" fill="#E0A238"/></g>'
    return svg(g + "".join(f'<ellipse cx="{560 + (i * 29) % 60}" cy="{440 + (i * 13) % 26}" rx="7" ry="5" fill="#E0A238"/>' for i in range(7)))


def wall():
    """A tall house with a smoking grill throws its shadow over a small house."""
    g = sky("#BFE0EF", "#F8EBCF") + sun(590, 60, .9) + '<rect y="380" width="640" height="100" fill="#C9B06F"/>'
    g += '<rect x="340" y="60" width="220" height="324" fill="#C77F55"/><rect x="328" y="48" width="244" height="18" fill="#8C3B4E"/>' + "".join(f'<rect x="{x}" y="{y}" width="46" height="52" rx="4" fill="#8FC3DE" stroke="#FFF3DC" stroke-width="5"/>' for y in (92, 180, 268) for x in (368, 484)) + '<path d="M426,384 v-70 h50 v70 Z" fill="#7E4E2B"/>'
    g += '<path d="M340,160 L60,384 H340 Z" fill="#2C3550" opacity=".28"/><rect x="90" y="262" width="170" height="122" fill="#D9AE7C"/><path d="M78,262 h194 l-22,-30 h-150 Z" fill="#9A6A3C"/><path d="M152,384 v-62 q22,-24 44,0 v62 Z" fill="#7E4E2B"/><rect x="106" y="290" width="30" height="32" fill="#56627A"/><path d="M90,262 h170 v122 h-170 Z M78,262 h194 l-22,-30 h-150 Z" fill="#2C3550" opacity=".3"/>'
    g += '<path d="M566,430 l14,40 M622,430 l-14,40" stroke="#3A4048" stroke-width="8"/><path d="M548,402 h92 q-6,34 -46,34 q-40,0 -46,-34 Z" fill="#3A4048"/><rect x="556" y="390" width="74" height="12" rx="6" fill="#9C4A24"/><path d="M576,380 q-16,-22 0,-42 t0,-44 M606,380 q-16,-22 0,-42 t0,-44" stroke="#FFF" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>'
    return svg(g)


M = {"u11_doors": doors(), "u11_road": road(), "u11_palms": palms(), "u11_scales": scales(), "u11_light": light(), "u11_bulls": bulls(), "u11_talk": two(park(), "teen1", "man4", "talk", "stand"), "u11_village": village(), "u11_wheat": wheat(), "u11_wall": wall()}
