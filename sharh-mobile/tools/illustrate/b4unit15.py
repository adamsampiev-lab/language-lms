"""Level 4, Unit 15: pictures u15_*."""
from b3kit import *


def waste():
    """A digger on a dump, smoke behind; a green tree at the edge."""
    g = sky("#C7CCCB", "#E9DDC4") + '<path d="M60,300 V150 h40 V300 Z M130,300 V110 h40 V300 Z" fill="#8C6B62"/><path d="M60,166 h40 v14 h-40 Z M130,126 h40 v14 h-40 Z" fill="#C0563B"/><path d="M80,148 q-10,-50 30,-62 q10,-44 60,-34 q36,-30 70,0 q50,-10 50,30 q-10,34 -60,30 q-40,26 -76,2 q-36,20 -74,34 Z" fill="#8F9696" opacity=".85"/><path d="M0,300 H640 V480 H0 Z" fill="#B79A6A"/>'
    cs = ("#C8463C", "#2F7FA0", "#F2C14E", "#FFFDF6", "#3E9B5F", "#8A5A30", "#D88BA2")
    import random
    r = random.Random(4)
    g += '<path d="M0,420 Q60,330 170,346 Q260,300 360,352 Q440,380 500,440 L520,480 H0 Z" fill="#8A7452"/>'
    for i in range(120):
        x = r.randint(4, 490)
        top = 352 + abs(x - 220) * .24
        y = r.randint(int(top), 474)
        g += f'<rect x="{x}" y="{y}" width="{r.randint(14, 34)}" height="{r.randint(9, 20)}" rx="3" fill="{cs[i % 7]}" transform="rotate({r.randint(-40, 40)} {x} {y})"/>'
    g += '<rect x="330" y="230" width="130" height="62" rx="6" fill="#E9A52C"/><rect x="396" y="170" width="66" height="66" rx="6" fill="#E9A52C"/><rect x="408" y="182" width="42" height="36" fill="#CFE6F2"/><rect x="318" y="286" width="160" height="44" rx="22" fill="#3A3F46"/>' + "".join(f'<circle cx="{x}" cy="308" r="14" fill="#8F9696"/>' for x in (344, 380, 416, 452)) + '<path d="M336,250 L276,206 L246,290" stroke="#C98318" stroke-width="16" fill="none" stroke-linejoin="round"/><path d="M224,286 h48 l-8,40 h-46 Z" fill="#5E656C"/>'
    return svg(g + leafy_tree(574, 420, 1.0))


def nature():
    """Mountains, sun, a clean river to the sea, fish, grazing field and trees."""
    g = sky("#BFE0F2", "#F3F0DA") + sun(92, 84, 1.0) + cloud(300, 70, .8) + '<path d="M150,270 L270,96 L350,210 L420,120 L560,270 Z" fill="#7F93A3"/><path d="M270,96 L238,142 L262,134 L280,152 L302,142 Z M420,120 L396,154 L416,148 L432,160 L450,152 Z" fill="#FFFFFF"/><path d="M0,262 Q160,220 320,262 T640,250 V480 H0 Z" fill="#7DB158"/><path d="M330,262 Q300,300 350,330 Q420,370 260,480 H640 V400 Q480,360 440,322 Q400,292 352,262 Z" fill="#4E9AC7"/><path d="M360,300 q20,-8 40,0 M400,350 q28,-10 54,0 M420,420 q34,-12 68,0 M520,452 q30,-10 60,0" stroke="#BFE0F2" stroke-width="5" fill="none" stroke-linecap="round"/>'
    for x, y, s in ((400, 446, 1), (540, 428, .9), (470, 386, .7)):
        g += f'<g transform="translate({x},{y}) scale({s})"><ellipse rx="26" ry="13" fill="#F2A93B"/><path d="M-22,0 l-20,-14 v28 Z" fill="#F2A93B"/><circle cx="14" cy="-3" r="3" fill="#22262B"/></g>'
    g += leafy_tree(70, 380, .95) + leafy_tree(180, 320, .6) + leafy_tree(580, 330, .7)
    return svg(g + "".join(f'<path d="M{x},{y} v-22" stroke="#4C7A35" stroke-width="4"/><circle cx="{x}" cy="{y - 26}" r="8" fill="{c}"/><circle cx="{x}" cy="{y - 26}" r="3" fill="#FFF3CF"/>' for x, y, c in ((40, 460, "#C8463C"), (110, 450, "#F2C14E"), (160, 468, "#D88BA2"), (210, 430, "#C8463C"), (230, 466, "#F2C14E"))))


def factory():
    """Chimneys by a river with a drain, sacks of fertiliser in a field."""
    g = sky("#AEB6B8", "#E0D3BA") + '<path d="M150,84 q-20,-50 30,-54 q20,-36 64,-10 q44,-14 52,22 q-6,34 -50,30 q-44,22 -60,2 Z M330,64 q-10,-44 34,-44 q30,-26 64,0 q46,2 40,36 q-16,26 -54,18 q-44,16 -84,-10 Z" fill="#7A8082"/>'
    g += "".join(f'<path d="M{x},270 L{x + 6},{y} h34 L{x + 46},270 Z" fill="#A85A48"/><path d="M{x + 5},{y + 22} h36 v16 h-37 Z" fill="#FFFDF6"/>' for x, y in ((140, 96), (230, 122), (330, 84)))
    g += '<path d="M100,270 V200 L170,232 V200 L240,232 V200 L310,232 V200 L380,232 V200 L450,232 V330 H100 Z" fill="#6E5F66"/>' + "".join(f'<rect x="{x}" y="262" width="36" height="28" fill="#F2C14E"/>' for x in range(124, 430, 56)) + '<path d="M0,330 H640 V480 H0 Z" fill="#9DAA62"/><path d="M0,392 Q200,360 380,404 T640,400 V480 H0 Z" fill="#6E8F98"/><path d="M180,350 h70 v34 h-70 Z" fill="#4A4F55"/><path d="M186,384 h58 q10,40 60,50 q-90,24 -150,-8 q40,-10 32,-42 Z" fill="#5A4A2E"/><path d="M360,430 q30,-10 60,0 M70,446 q30,-10 60,0 M520,450 q30,-10 60,0" stroke="#A9C0C4" stroke-width="5" fill="none"/>'
    g += "".join(f'<path d="M{x},340 v-20 M{x},330 l-8,-8 M{x},330 l8,-8" stroke="#5E7A2E" stroke-width="4"/>' for x in range(470, 640, 20))
    return svg(g + '<path d="M500,392 q-12,-56 6,-74 h54 q18,18 6,74 Z" fill="#FFFDF6"/><path d="M510,324 h48" stroke="#8A6B45" stroke-width="6"/><path d="M533,340 l20,32 h-40 Z" fill="#E9A52C"/><path d="M533,350 v10 M533,364 v3" stroke="#22262B" stroke-width="4"/>')


def kites():
    """Kites raised high above a hill, others rest on the grass."""
    g = sky("#9CCBE6", "#F0F3DC") + cloud(110, 110, .8) + cloud(500, 70, .7)
    for x, y, c, d, a in ((190, 110, "#C8463C", "#F2C14E", -12), (330, 76, "#2E7D6B", "#FFF3CF", 6), (470, 150, "#E9A52C", "#C0563B", 14)):
        g += f'<path d="M{x},{y + 64} Q{x - 20},{y + 160} 320,410" stroke="#8A7A5A" stroke-width="3" fill="none"/><g transform="translate({x},{y}) rotate({a})"><path d="M0,-64 L46,0 L0,66 L-46,0 Z" fill="{c}"/><path d="M0,-64 L46,0 H0 Z M0,66 L-46,0 H0 Z" fill="{d}"/><path d="M0,66 q18,22 0,42 q-18,20 0,40" stroke="{c}" stroke-width="5" fill="none"/></g>'
    return svg(g + '<path d="M0,410 Q320,330 640,410 V480 H0 Z" fill="#7DB158"/><path d="M0,446 Q320,390 640,446 V480 H0 Z" fill="#5E9142"/><rect x="304" y="384" width="32" height="40" rx="7" fill="#8A5A30"/><path d="M300,396 h40 M300,412 h40" stroke="#FFF3CF" stroke-width="6"/>')


def home():
    """A sitting room: two armchairs turned away from each other, a cold tea table, a rainy window."""
    g = '<rect width="640" height="480" fill="#DDD3C6"/><rect y="350" width="640" height="130" fill="#A98560"/><rect x="230" y="50" width="180" height="170" fill="#8FA3B5" stroke="#FFFDF6" stroke-width="14"/><path d="M320,56 v158" stroke="#FFFDF6" stroke-width="8"/>' + "".join(f'<path d="M{x},{y} l-8,20" stroke="#DCE8F0" stroke-width="5" stroke-linecap="round"/>' for x, y in ((262, 76), (290, 110), (258, 150), (300, 170), (350, 84), (384, 120), (352, 150), (386, 176)))
    for x, s, c, d in ((150, -1, "#2F6F8C", "#255A73"), (490, 1, "#B5654A", "#944F38")):
        g += f'<g transform="translate({x},0) scale({s},1)"><path d="M-80,240 q0,-30 30,-30 h20 q26,0 26,30 v120 h-76 Z" fill="{d}"/><path d="M-70,320 h140 q16,0 16,16 v44 h-156 Z" fill="{c}"/><path d="M-20,300 h96 q18,0 18,18 v14 h-114 Z" fill="{c}"/><path d="M-60,380 v24 M72,380 v24" stroke="#5E3A1C" stroke-width="11"/></g>'
    return svg(g + '<ellipse cx="320" cy="372" rx="66" ry="16" fill="#8A5A30"/><path d="M320,384 v56 M286,446 h68" stroke="#6E4422" stroke-width="11" stroke-linecap="round"/><path d="M282,340 h30 q0,26 -15,26 q-15,0 -15,-26 Z M330,340 h30 q0,26 -15,26 q-15,0 -15,-26 Z" fill="#FFFDF6"/><path d="M321,290 l-10,16 l16,8 l-12,18" stroke="#C0563B" stroke-width="5" fill="none"/>')


def street():
    """An evening street: a ball under a lamp, lit windows far off."""
    g = '<defs><linearGradient id="e" x2="0" y2="1"><stop stop-color="#2A3458"/><stop offset="1" stop-color="#8A6A8C"/></linearGradient></defs><rect width="640" height="480" fill="url(#e)"/>'
    for x, w, h, c in ((0, 130, 230, "#3A3F62"), (136, 100, 180, "#464A70"), (240, 120, 250, "#3A3F62"), (366, 90, 190, "#464A70"), (462, 178, 240, "#3A3F62")):
        y = 350 - h
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' + "".join(f'<rect x="{x + 14 + i * 34}" y="{y + 20 + j * 44}" width="18" height="24" fill="{("#F2C14E", "#565B82", "#565B82")[(i * 2 + j + x) % 3]}"/>' for i in range((w - 14) // 34) for j in range((h - 30) // 44))
    g += '<rect y="350" width="640" height="130" fill="#4F4A5C"/><rect y="350" width="640" height="16" fill="#8D8797"/><path d="M40,426 h80 M200,426 h80 M360,426 h80 M520,426 h80" stroke="#E9E2C8" stroke-width="8"/><path d="M420,110 L300,420 H560 Z" fill="#FFE9A8" opacity=".28"/><path d="M500,400 V96 q0,-22 -30,-22 h-36" stroke="#22262B" stroke-width="11" fill="none"/><path d="M396,80 h56 l-10,26 h-36 Z" fill="#22262B"/><ellipse cx="424" cy="108" rx="18" ry="8" fill="#FFF3B5"/>'
    return svg(g + '<ellipse cx="410" cy="412" rx="40" ry="8" fill="#38344A"/><circle cx="410" cy="378" r="33" fill="#FFFDF6"/><path d="M410,362 l15,11 l-6,18 h-18 l-6,-18 Z M410,345 l-10,8 l10,9 l10,-9 Z M440,366 l-15,7 l6,16 l10,-4 Z M380,366 l15,7 l-6,16 l-10,-4 Z" fill="#22262B"/><rect x="262" y="372" width="48" height="40" rx="8" fill="#C0563B"/><path d="M272,374 q14,-26 28,0" stroke="#C0563B" stroke-width="7" fill="none"/>')


def caravan():
    """A caravan leaving at sunrise; cold ashes and tent pegs left behind."""
    g = sky("#F2B27A", "#FBE8C4") + '<circle cx="470" cy="200" r="62" fill="#FFF0BE"/><path d="M0,260 Q160,210 330,256 T640,240 V480 H0 Z" fill="#E1B97A"/><path d="M0,360 Q220,310 640,372 V480 H0 Z" fill="#D2A25E"/>'
    for x, y, s in ((560, 290, .34), (462, 300, .42), (346, 318, .52)):
        g += camel_at(x, y, s)
    g += '<ellipse cx="150" cy="424" rx="74" ry="18" fill="#6E5A4A"/><path d="M104,420 l30,-16 M176,404 l28,18 M130,430 l44,-6" stroke="#3A2F2A" stroke-width="10" stroke-linecap="round"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="11" fill="#9A8A78"/>' for x, y in ((84, 430), (112, 442), (150, 446), (190, 442), (216, 430)))
    return svg(g + '<path d="M300,420 v-34 M420,440 v-34 M360,404 v-28" stroke="#7E5A34" stroke-width="9" stroke-linecap="round"/><path d="M300,392 q30,20 56,-10" stroke="#B98D5A" stroke-width="4" fill="none"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4" fill="#B08244"/>' for x, y in ((470, 420), (490, 396), (500, 372), (512, 350), (452, 440))))


def fish():
    """A large fish on a board by an open door, a net and coins."""
    g = '<rect width="640" height="480" fill="#EAD9B8"/><rect x="400" y="40" width="190" height="300" fill="#BFE0EC"/><path d="M400,260 q90,-24 190,0 v80 h-190 Z" fill="#7DB158"/><path d="M400,40 h190 v300 h-190 Z" fill="none" stroke="#8A5A30" stroke-width="16"/><path d="M590,40 l50,-24 V370 l-50,-30 Z" fill="#8A5A30"/>'
    g += '<path d="M60,40 Q170,120 300,40 Q316,150 260,220 Q170,260 96,214 Q40,140 60,40 Z" fill="none" stroke="#7A6A4A" stroke-width="6"/>' + "".join(f'<path d="M{x},60 Q{x + 10},150 {175 + (x - 175) * .5},236" stroke="#9A8A62" stroke-width="3" fill="none"/>' for x in range(84, 290, 26)) + "".join(f'<path d="M{70 + i * 4},{86 + i * 32} Q175,{126 + i * 32} {290 - i * 8},{86 + i * 32}" stroke="#9A8A62" stroke-width="3" fill="none"/>' for i in range(4))
    g += '<rect y="340" width="640" height="140" fill="#B9824F"/><rect x="60" y="348" width="430" height="70" rx="12" fill="#8A5A30"/><rect x="60" y="342" width="430" height="60" rx="12" fill="#C98A52"/>'
    g += '<path d="M90,350 Q190,270 350,300 Q400,312 420,346 L478,300 Q466,350 480,396 L420,362 Q380,404 250,404 Q130,402 90,350 Z" fill="#6FA9C4"/><path d="M100,358 Q200,404 400,372 Q350,404 250,404 Q140,402 100,358 Z" fill="#DDEBF0"/><path d="M220,292 q40,-34 90,2 Z" fill="#4E88A6"/><path d="M168,312 q24,38 0,76" stroke="#4E88A6" stroke-width="6" fill="none"/><circle cx="130" cy="342" r="10" fill="#FFF"/><circle cx="130" cy="342" r="5" fill="#22262B"/>' + "".join(f'<path d="M{x},{y} q12,10 0,20" stroke="#4E88A6" stroke-width="4" fill="none"/>' for x, y in ((210, 322), (246, 318), (282, 320), (318, 326), (228, 346), (264, 346), (300, 348), (336, 346)))
    return svg(g + "".join(f'<ellipse cx="560" cy="{420 - i * 12}" rx="26" ry="10" fill="#E3B04B" stroke="#A8741F" stroke-width="4"/>' for i in range(3)) + '<ellipse cx="526" cy="444" rx="26" ry="10" fill="#E3B04B" stroke="#A8741F" stroke-width="4"/>')


def dawn():
    """Sunrise over a wide river, a small boat with a net cast into gold water."""
    g = '<defs><linearGradient id="d" x2="0" y2="1"><stop stop-color="#7FB2D9"/><stop offset=".7" stop-color="#F9D9A0"/><stop offset="1" stop-color="#F7B36B"/></linearGradient></defs><rect width="640" height="260" fill="url(#d)"/><circle cx="330" cy="222" r="62" fill="#F7A93B"/><circle cx="330" cy="222" r="92" fill="#FFE3A0" opacity=".4"/><path d="M0,240 Q120,206 260,244 L0,260 Z M400,246 Q520,204 640,236 V262 H400 Z" fill="#5E9142"/><rect y="252" width="640" height="228" fill="#4E93B5"/>'
    import random
    r = random.Random(7)
    for i in range(46):
        y = 262 + i * 4.6
        w = 20 + i * 1.2
        x = 330 + r.uniform(-1, 1) * (26 + i * 2.2)
        g += f'<path d="M{x - w / 2:.0f},{y:.0f} h{w:.0f}" stroke="{("#FFE9AE", "#F7B94E")[i % 2]}" stroke-width="5" stroke-linecap="round"/>'
    g += '<path d="M60,372 H260 Q246,416 210,418 H112 Q76,416 60,372 Z" fill="#8A5A30"/><path d="M60,372 H260 l-4,12 H64 Z" fill="#B9824F"/><path d="M96,372 L60,300" stroke="#5E3A1C" stroke-width="7"/><path d="M240,372 Q330,330 396,388 Q420,430 380,452 Q300,440 240,372 Z" fill="none" stroke="#FFFDF6" stroke-width="4"/>' + "".join(f'<path d="M{246 + i * 8},{374 + i * 5} Q{330 + i * 4},{346 + i * 16} {398 + i * 2},{392 + i * 10}" stroke="#FFFDF6" stroke-width="2.5" fill="none"/>' for i in range(1, 6))
    return svg(g + "".join(f'<path d="M{x},480 Q{x - 6},430 {x + d},{y}" stroke="#4C7A35" stroke-width="7" fill="none"/>' for x, y, d in ((560, 380, 8), (580, 350, 20), (600, 370, -6), (622, 340, 10))) + '<path d="M470,90 q16,-16 30,0 q14,-16 30,0 M540,130 q12,-12 22,0 q10,-12 22,0" stroke="#3A4A5C" stroke-width="5" fill="none" stroke-linecap="round"/>')


def hut():
    """A small warm hut by the river with a net on the wall; far off a palace behind a fence."""
    g = night() + '<path d="M0,300 Q170,250 340,296 T640,280 V480 H0 Z" fill="#3F5A48"/>'
    g += '<g transform="translate(470,0)"><rect x="-10" y="176" width="150" height="110" fill="#8C93B0"/><path d="M-20,176 H150 L65,128 Z" fill="#6E7596"/>' + "".join(f'<rect x="{x}" y="200" width="13" height="86" fill="#AEB4CC"/>' for x in (4, 34, 64, 94, 124)) + "".join(f'<path d="M{x},312 v-40 l5,-10 l5,10 v40 Z" fill="#22262B"/>' for x in range(-40, 170, 18)) + '<path d="M-44,286 H176" stroke="#22262B" stroke-width="6"/></g>'
    g += '<path d="M60,420 V260 H320 V420 Z" fill="#B9824F"/><path d="M30,270 L190,150 L350,270 Z" fill="#D9AE5E"/><path d="M60,262 L190,166 L320,262 M90,262 L190,186 L290,262" stroke="#B98A3E" stroke-width="5" fill="none"/><path d="M84,420 V320 q34,-34 68,0 v100 Z" fill="#FFD98A"/><rect x="200" y="300" width="80" height="62" fill="#FFE9AE"/><path d="M240,300 v62 M200,330 h80" stroke="#7E4E2B" stroke-width="7"/><path d="M196,374 q44,36 92,0" stroke="#E9DFC4" stroke-width="5" fill="none"/>' + "".join(f'<path d="M{204 + i * 14},{380 + (i % 3) * 3} v22" stroke="#E9DFC4" stroke-width="3"/>' for i in range(6))
    return svg(g + '<path d="M0,430 H640 V480 H0 Z" fill="#2E5F7A"/><path d="M30,452 h70 M200,460 h90 M400,450 h70 M540,462 h60" stroke="#FFD98A" stroke-width="5" stroke-linecap="round" opacity=".8"/><path d="M250,160 q-10,-20 4,-34 q12,-14 0,-32" stroke="#C9CCD6" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>' + palm(390, 430, .9))


M = {"u15_waste": waste(), "u15_nature": nature(), "u15_factory": factory(), "u15_kites": kites(), "u15_home": home(), "u15_street": street(), "u15_caravan": caravan(), "u15_fish": fish(), "u15_dawn": dawn(), "u15_hut": hut()}
