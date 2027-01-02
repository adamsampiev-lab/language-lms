"""Level 4, Unit 9: pictures u9_*."""
from b3kit import *
from b2unit9 import boat, plane
from b3unit10 import cow
from hajj import sheep


def world():
    """The Earth with goods and a plane on a ring around it."""
    g = '<rect width="640" height="480" fill="#1F3B57"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#DCE8F4"/>' for x, y, r in ((60, 60, 3), (140, 380, 2), (580, 90, 3), (540, 400, 2), (40, 250, 2), (610, 260, 3), (420, 40, 2), (220, 36, 2)))
    g += globe(320, 240, 150) + '<ellipse cx="320" cy="250" rx="262" ry="74" fill="none" stroke="#F2C14E" stroke-width="6" stroke-dasharray="26 14" transform="rotate(-14 320 250)"/>'
    g += '<g transform="rotate(-18 480 150)">' + plane(480, 150, .55) + '</g>'
    for x, y, c, d in ((96, 306, "#C9783B", "M-18,-2 h36 M0,-20 v40"), (560, 250, "#2E7D6B", "M-16,10 v-20 h32 v20 M-22,14 h44"), (170, 416, "#8C3B4E", "M-14,-10 q14,-12 28,0 v20 h-28 Z"), (470, 420, "#5B4E7A", "M-10,-18 h20 v36 h-20 Z M-3,11 h6")):
        g += f'<g transform="translate({x},{y})"><rect x="-36" y="-36" width="72" height="72" rx="16" fill="#FFF8E6"/><path d="{d}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return svg(g)


def port():
    """A harbour: a container ship, a crane, boxes of many colours."""
    g = sky("#CFE6F2", "#F6E9CE") + cloud(120, 80, .8) + cloud(420, 60, .7) + '<rect y="340" width="640" height="140" fill="#5FA3C4"/><path d="M0,372 q40,-14 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0" stroke="#9CCBE0" stroke-width="6" fill="none"/>'
    cs = ("#C0563B", "#2E7D6B", "#D4A437", "#2F5D8A", "#8C3B4E")
    g += "".join(f'<rect x="{96 + c * 62}" y="{262 - r * 36}" width="58" height="33" rx="3" fill="{cs[(c * 2 + r) % 5]}"/><path d="M{108 + c * 62},{267 - r * 36} v23 M{125 + c * 62},{267 - r * 36} v23 M{142 + c * 62},{267 - r * 36} v23" stroke="#FFFFFF" stroke-width="3" opacity=".45"/>' for r in range(4) for c in range(5) if r < (3, 4, 4, 2, 3)[c])
    g += '<rect x="26" y="196" width="62" height="100" fill="#FFFFFF"/><rect x="34" y="208" width="46" height="18" fill="#4E9AC7"/><rect x="44" y="160" width="26" height="36" fill="#C0563B"/><path d="M8,296 H436 L404,376 H44 Q20,352 8,296 Z" fill="#2B3A55"/><path d="M16,322 H426 l-5,13 H22 Z" fill="#C0563B"/>'
    g += '<path d="M500,400 V110 M590,400 V110 M484,110 H606 M360,110 H620 M500,250 H590 M500,250 L590,110 M500,400 L590,250" stroke="#D08A2E" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M400,110 V160" stroke="#5E656C" stroke-width="5"/><rect x="366" y="160" width="68" height="36" rx="3" fill="#2E7D6B"/><rect x="450" y="396" width="190" height="84" fill="#B7A888"/>'
    return svg(g)


def fire():
    """A cold night in the desert: a pot over a fire, sacks of flour."""
    g = night() + '<path d="M0,330 Q170,280 330,326 T640,300 V480 H0 Z" fill="#4A4363"/><path d="M0,390 Q320,340 640,392 V480 H0 Z" fill="#6A5A58"/><circle cx="320" cy="390" r="200" fill="#F3A04B" opacity=".14"/><circle cx="320" cy="390" r="130" fill="#F3A04B" opacity=".18"/>'
    g += '<path d="M222,440 l196,-26 M222,414 l196,26" stroke="#7E4E2B" stroke-width="20" stroke-linecap="round"/><path d="M270,424 q-12,-46 18,-70 q4,22 18,28 q0,-46 30,-68 q0,38 24,52 q12,-8 12,-24 q26,40 0,82 Z" fill="#E8722E"/><path d="M296,424 q-4,-26 14,-40 q8,14 16,14 q4,-18 16,-26 q14,30 2,52 Z" fill="#F8D25A"/>'
    g += '<path d="M200,444 L296,196 M440,444 L344,196 M320,196 V232" stroke="#8A6B45" stroke-width="10" stroke-linecap="round"/><path d="M256,252 H384 Q394,344 320,346 Q246,344 256,252 Z" fill="#2B2F36"/><ellipse cx="320" cy="252" rx="68" ry="13" fill="#4A525C"/><path d="M262,248 Q320,196 378,248" fill="none" stroke="#4A525C" stroke-width="6"/>'
    g += "".join(f'<path d="M{x},440 q-20,-70 8,-98 q-8,-16 6,-22 h44 q14,6 6,22 q28,28 8,98 Z" fill="{c}"/><path d="M{x + 8},342 h56" stroke="#8A6B45" stroke-width="7"/>' for x, c in ((70, "#E8D3A8"), (500, "#D9BE8C")))
    return svg(g + "".join(f'<path d="M{x},{y} q-14,-22 2,-40 q14,-18 0,-38" fill="none" stroke="#C9CCD6" stroke-width="7" stroke-linecap="round" opacity=".6"/>' for x, y in ((296, 180), (336, 168))))


def tree():
    """A small clay house and a broad tree with its shade, no guards, no palace."""
    g = sky("#BFDDEE", "#F6E9CE") + sun(90, 80, .8) + '<rect y="350" width="640" height="130" fill="#DCC08C"/>' + palm(600, 360, .8)
    g += '<rect x="40" y="220" width="200" height="146" fill="#CF9A68"/><rect x="30" y="206" width="220" height="20" fill="#B9824F"/><path d="M112,366 V290 q28,-34 56,0 V366 Z" fill="#7E4E2B"/><rect x="62" y="256" width="32" height="30" fill="#7E4E2B"/><rect x="186" y="256" width="32" height="30" fill="#7E4E2B"/>'
    g += '<ellipse cx="430" cy="406" rx="170" ry="26" fill="#B99A62"/><path d="M414,404 Q424,320 404,250 H452 Q438,330 454,404 Z" fill="#7E5A34"/><path d="M420,290 L360,230 M438,280 L500,220" stroke="#7E5A34" stroke-width="14" stroke-linecap="round"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((350, 200, 66, "#5E9142"), (510, 200, 66, "#5E9142"), (430, 150, 84, "#6FA24E"), (380, 130, 52, "#86B860"), (478, 136, 50, "#7DB158"), (430, 214, 58, "#6FA24E")))
    return svg(g)


def speaker():
    """A young man speaks at a stand, listeners in rows."""
    bg = '<rect width="640" height="480" fill="#F0E4CC"/><rect x="0" width="70" height="480" fill="#8C3B4E"/><rect x="570" width="70" height="480" fill="#8C3B4E"/><path d="M24,0 V480 M48,0 V480 M592,0 V480 M616,0 V480" stroke="#73303F" stroke-width="5"/><rect y="400" width="640" height="80" fill="#9A6A3C"/>'
    f = '<path d="M226,330 H414 L396,480 H244 Z" fill="#7E4E2B"/><rect x="214" y="314" width="212" height="24" rx="6" fill="#9A6A3C"/><path d="M250,314 q-6,-22 10,-38" stroke="#2B2F36" stroke-width="6" fill="none"/><rect x="254" y="250" width="18" height="30" rx="9" fill="#2B2F36" transform="rotate(30 263 265)"/><path d="M320,368 l12,26 l28,4 l-20,19 l5,28 l-25,-13 l-25,13 l5,-28 l-20,-19 l28,-4 Z" fill="#D4A437"/>'
    f += "".join(f'<path d="M{x - 52},480 q0,-46 52,-46 q52,0 52,46 Z" fill="{c}"/><circle cx="{x}" cy="414" r="29" fill="{h}"/>' for x, c, h in ((92, "#2F5D8A", "#3A2A20"), (178, "#C9783B", "#F4F1E8"), (462, "#2E7D6B", "#3A2A20"), (550, "#5B4E7A", "#F4F1E8")))
    return one(bg, "man4", "talk", 326, 1.0, 440, f)


def tools():
    """A board with tools: a saw, pliers, a screwdriver, scissors, a ruler, a key."""
    g = '<rect width="640" height="480" fill="#EAD9B8"/><rect x="30" y="30" width="580" height="420" rx="14" fill="#C69A62"/><rect x="46" y="46" width="548" height="388" rx="8" fill="#D9B27C"/>'
    g += '<path d="M90,110 L300,92 V120 L96,168 Z" fill="#C9D0D6"/><path d="M96,168 ' + " ".join(f'l6.5,8 l6.5,-11' for _ in range(15)) + '" fill="none" stroke="#8E979F" stroke-width="4"/><path d="M296,76 q56,-10 66,30 q4,38 -46,36 l-20,-10 Z" fill="#B4532E"/><ellipse cx="328" cy="108" rx="16" ry="11" fill="#D9B27C"/>'
    g += '<g transform="translate(500,130) rotate(34)"><path d="M-8,-4 L-4,-74 Q0,-84 6,-74 L12,-4 Z" fill="#B7C0C7"/><path d="M8,-4 L26,-70 Q30,-80 20,-76 L-2,-4 Z" fill="#9DA7AF"/><circle cx="-20" cy="34" r="22" fill="none" stroke="#2F5D8A" stroke-width="11"/><circle cx="26" cy="36" r="22" fill="none" stroke="#2F5D8A" stroke-width="11"/><circle cx="3" cy="2" r="6" fill="#5E656C"/></g>'
    g += '<g transform="translate(150,300) rotate(-38)"><rect x="-14" y="-96" width="28" height="76" rx="10" fill="#C0563B"/><rect x="-6" y="-22" width="12" height="84" fill="#AEB7BE"/><path d="M-10,62 h20 l-5,18 h-10 Z" fill="#8E979F"/></g>'
    g += '<g transform="translate(320,290)"><circle cy="-52" r="34" fill="none" stroke="#D4A437" stroke-width="15"/><path d="M-8,-20 h16 v104 h-16 Z M8,50 h26 v14 h-26 Z M8,72 h20 v14 h-20 Z" fill="#D4A437"/></g>'
    g += '<g transform="translate(490,310) rotate(12)"><rect x="-90" y="-20" width="180" height="42" rx="5" fill="#F7E3A1" stroke="#C9A44A" stroke-width="4"/>' + "".join(f'<path d="M{-78 + i * 13},-18 v{20 if i % 3 == 0 else 12}" stroke="#7E5A24" stroke-width="3"/>' for i in range(13)) + '</g>'
    g += '<g transform="translate(470,394)"><path d="M-34,-11 H62 Q84,-8 92,11 H-34 Z" fill="#AEB7BE"/><rect x="-100" y="-12" width="70" height="24" rx="9" fill="#7E4E2B"/></g>'
    return svg(g)


def rock():
    """A cave whose mouth is closed by a boulder, a line of light beside it."""
    g = '<rect width="640" height="480" fill="#F4E2BE"/><path d="M0,480 V250 Q70,110 190,140 Q260,30 380,70 Q480,80 530,190 Q620,210 640,330 V480 Z" fill="#9C7A55"/><path d="M0,480 V300 Q70,180 170,210 Q250,120 350,140 Q300,260 200,300 Q100,330 80,480 Z" fill="#8A6A48"/>'
    g += '<path d="M206,440 Q200,230 330,224 Q462,230 456,440 Z" fill="#2B2018"/><path d="M420,440 Q436,300 380,240 Q462,270 456,440 Z" fill="#F8D98A"/><circle cx="312" cy="346" r="112" fill="#B9A083"/><path d="M220,300 Q260,236 330,238 Q280,270 262,330 Q240,330 220,300 Z" fill="#CDB698"/><path d="M330,300 l26,30 l-10,34 M270,390 l34,14 l26,-10" stroke="#8C7458" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return svg(g + '<path d="M0,436 Q320,416 640,440 V480 H0 Z" fill="#D9BE8C"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6}" fill="#A98A66"/>' for x, y, r in ((130, 446, 24), (500, 448, 28), (560, 456, 16), (176, 458, 12))))


def herds():
    """Three green valleys: camels, cattle and sheep."""
    g = sky("#CFE6F2", "#F3EBD8") + sun(560, 64, .7) + '<path d="M0,190 Q120,110 260,180 Q400,90 640,190 V480 H0 Z" fill="#A9C888"/><path d="M0,290 Q200,240 400,290 T640,280 V480 H0 Z" fill="#8FB86C"/><path d="M0,392 Q220,350 430,392 T640,386 V480 H0 Z" fill="#7AA658"/>'
    g += "".join(camel_at(x, y, .42) for x, y in ((120, 214), (310, 206), (500, 210)))
    return svg(g + "".join(cow(x, y, .62) for x, y in ((90, 336), (270, 330), (450, 336))) + "".join(sheep(x, y, .8) for x, y in ((100, 446), (260, 452), (420, 446), (570, 452))))


def sea():
    """A mountain by a stormy sea with an empty boat."""
    g = '<rect width="640" height="480" fill="#8FA9BE"/><path d="M0,120 Q90,70 180,110 T380,90 T640,110 V0 H0 Z" fill="#6E8AA2"/><path d="M0,360 L70,210 L120,250 L210,70 L290,230 L330,200 L400,360 Z" fill="#7E6A58"/><path d="M210,70 L170,160 L206,146 L230,176 L254,158 Z" fill="#F2F2EE"/>'
    g += '<path d="M0,350 Q80,310 160,350 T320,350 T480,350 T640,350 V480 H0 Z" fill="#3F7696"/>' + '<g transform="rotate(10 490 360)">' + boat(480, 372, .8) + '</g>'
    return svg(g + '<path d="M0,392 Q80,356 160,392 T320,392 T480,392 T640,392 V480 H0 Z" fill="#2F6080"/><path d="M0,440 Q80,412 160,440 T320,440 T480,440 T640,440 V480 H0 Z" fill="#244E6B"/>' + "".join(f'<path d="M{x},{y} q20,-18 42,-2" stroke="#DCE8F0" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((60, 372), (220, 372), (380, 376), (560, 374), (140, 422), (300, 424), (450, 420))))


M = {"u9_globe": world(), "u9_port": port(), "u9_fire": fire(), "u9_tree": tree(), "u9_speaker": speaker(), "u9_tools": tools(), "u9_rock": rock(), "u9_herds": herds(), "u9_sea": sea()}
