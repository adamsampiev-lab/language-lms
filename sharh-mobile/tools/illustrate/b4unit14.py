"""Level 4, Unit 14: pictures u14_*."""
from b3kit import *


def peace():
    """Two open hands hold the Earth under a roof of light; an olive branch."""
    g = '<defs><radialGradient id="b"><stop stop-color="#FFF6DC"/><stop offset="1" stop-color="#8FC3DD"/></radialGradient></defs><rect width="640" height="480" fill="url(#b)"/>'
    g += '<path d="M90,214 L320,48 L550,214" fill="none" stroke="#2E7D6B" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>' + globe(320, 244, 112)
    for s in (1, -1):
        g += f'<g transform="translate(320,0) scale({s},1)"><path d="M-16,430 C-60,420 -90,400 -112,366 C-134,332 -160,296 -182,270 C-196,256 -214,268 -206,286 C-192,322 -184,370 -160,408 C-142,436 -120,452 -96,480 H-16 Z" fill="#D9A06E"/><path d="M-170,300 C-150,330 -128,366 -100,392" fill="none" stroke="#B97E4C" stroke-width="5" stroke-linecap="round"/><path d="M-100,392 C-72,388 -44,376 -14,384 C-2,392 -6,408 -20,410 C-44,410 -62,424 -84,420" fill="#E2AF80" stroke="#B97E4C" stroke-width="4"/></g>'
    g += '<path d="M470,110 q60,-6 108,-52" stroke="#6B7F3A" stroke-width="6" fill="none" stroke-linecap="round"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="9" fill="#7FA050" transform="rotate({a} {x} {y})"/>' for x, y, a in ((492, 92, -70), (512, 120, 20), (524, 80, -80), (548, 106, 10), (556, 60, -90), (590, 76, 0)))
    return svg(g)


def town():
    """A calm village in the evening: lit windows, open doors, ears of grain and fruit."""
    g = '<defs><linearGradient id="v" x2="0" y2="1"><stop stop-color="#3E5A86"/><stop offset=".6" stop-color="#E79A6B"/><stop offset="1" stop-color="#F7D79A"/></linearGradient></defs><rect width="640" height="480" fill="url(#v)"/><path d="M506,54 a36,36 0 1 0 26,58 a30,30 0 1 1 -26,-58 Z" fill="#FFF3CF"/><path d="M0,300 Q150,220 320,280 T640,250 V480 H0 Z" fill="#7E8B5A"/>'
    for x, w, h, c in ((40, 130, 120, "#D6B184"), (190, 110, 90, "#E3C49A"), (320, 150, 140, "#CFA374"), (490, 120, 104, "#E3C49A")):
        y = 370 - h
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/><rect x="{x - 6}" y="{y - 12}" width="{w + 12}" height="14" fill="#A9794B"/><path d="M{x + w // 2 - 18},370 v-48 q18,-24 36,0 v48 Z" fill="#FFD98A"/><rect x="{x + 12}" y="{y + 18}" width="22" height="26" fill="#FFE9AE"/><rect x="{x + w - 34}" y="{y + 18}" width="22" height="26" fill="#FFE9AE"/>'
    g += '<rect y="370" width="640" height="110" fill="#B99562"/>' + palm(178, 380, .8) + palm(480, 384, .9)
    for x in range(20, 160, 22):
        g += f'<path d="M{x},476 q4,-40 0,-66" stroke="#D9AE3F" stroke-width="5" fill="none"/><ellipse cx="{x}" cy="406" rx="7" ry="18" fill="#F0CB5E"/>'
    return svg(g + '<path d="M420,440 h160 l-20,34 h-120 Z" fill="#8A5A30"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>' for x, y, c in ((446, 430, "#C8463C"), (476, 426, "#E9A52C"), (508, 430, "#C8463C"), (538, 426, "#7FB04A"), (492, 406, "#E9A52C"), (522, 404, "#C8463C"))))


def scales():
    """Balanced scales: one person on the left pan, a group on the right."""
    g = '<rect width="640" height="480" fill="#E5EEE8"/><circle cx="320" cy="230" r="190" fill="#D3E4DA"/><path d="M320,80 V400" stroke="#8A5A30" stroke-width="18"/><path d="M220,420 h200 l-26,-26 h-148 Z" fill="#8A5A30"/><path d="M130,120 H510" stroke="#B9822F" stroke-width="16" stroke-linecap="round"/><circle cx="320" cy="110" r="24" fill="#E3B04B"/>'
    for x in (140, 500):
        g += f'<path d="M{x},124 L{x - 84},300 M{x},124 L{x + 84},300" stroke="#B9822F" stroke-width="5"/><path d="M{x - 96},300 h192 q-14,46 -96,46 q-82,0 -96,-46 Z" fill="#E3B04B"/>'
    def man(x, c, s=1.0):
        return f'<g transform="translate({x},300) scale({s})"><circle cy="-76" r="19" fill="#C98E5E"/><path d="M-20,-80 q0,-22 20,-22 q20,0 20,22 q-20,-10 -40,0 Z" fill="#FFFDF6"/><path d="M-27,0 v-34 q2,-20 27,-20 q25,0 27,20 v34 Z" fill="{c}"/></g>'
    return svg(g + man(140, "#2E7D6B", 1.15) + man(452, "#8C3B4E", .9) + man(548, "#2F5D8A", .9) + man(500, "#D4A437", 1.0))


def boxes():
    """A long box with an empty place, and a small closed sentence-box that fits it."""
    g = '<rect width="640" height="480" fill="#F3E8D0"/><path d="M50,250 h540 v110 h-540 Z" fill="#2E7D6B"/><path d="M70,270 h120 v70 h-120 Z" fill="#F2C14E"/><path d="M450,270 h120 v70 h-120 Z" fill="#F2C14E"/><path d="M210,270 h220 v70 h-220 Z" fill="#1E574A" stroke="#F3E8D0" stroke-width="5" stroke-dasharray="16 11"/>'
    g += '<g transform="rotate(-5 320 140)"><rect x="214" y="92" width="212" height="88" rx="6" fill="#C0563B"/>' + "".join(f'<rect x="{x}" y="112" width="52" height="48" rx="4" fill="#FFF3CF"/>' for x in (228, 294, 360)) + '</g><path d="M320,196 V238 M304,222 l16,18 l16,-18" stroke="#5E3A1C" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g + "".join(f'<circle cx="{x}" cy="392" r="26" fill="#5E3A1C"/><circle cx="{x}" cy="392" r="10" fill="#D9AE5E"/>' for x in (130, 510)) + '<path d="M0,420 H640 V480 H0 Z" fill="#D2B47C"/>')


def moon():
    """A child's questions at the window: the round moon, a lamp, a sprout."""
    g = '<rect width="640" height="480" fill="#E7CFA3"/><rect x="60" y="40" width="330" height="310" fill="#22365C"/><circle cx="226" cy="176" r="78" fill="#FBEFC4"/><circle cx="200" cy="150" r="14" fill="#E8D698"/><circle cx="250" cy="196" r="20" fill="#E8D698"/><circle cx="206" cy="214" r="9" fill="#E8D698"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#FFF"/>' for x, y in ((96, 80), (350, 90), (330, 280), (110, 290), (150, 60), (360, 190)))
    g += '<path d="M60,40 H390 V350 H60 Z M225,40" fill="none" stroke="#FFFDF6" stroke-width="16"/><path d="M225,48 V112 M225,258 V342" stroke="#FFFDF6" stroke-width="8"/><rect x="40" y="346" width="370" height="20" fill="#FFFDF6"/>'
    g += '<path d="M100,346 h62 l-10,-50 h-42 Z" fill="#C0563B"/><path d="M131,296 V252" stroke="#5E9142" stroke-width="7"/><path d="M131,262 q-34,2 -38,-28 q34,-2 38,28 Z M131,254 q32,-2 36,-32 q-34,0 -36,32 Z" fill="#7DB158"/>'
    g += '<circle cx="520" cy="170" r="106" fill="#FFF3B5" opacity=".7"/><path d="M520,372 V210" stroke="#8A5A30" stroke-width="11"/><path d="M474,210 h92 l-22,-74 h-48 Z" fill="#F2C14E"/><rect x="480" y="366" width="80" height="14" rx="6" fill="#8A5A30"/><rect y="380" width="640" height="100" fill="#A8703C"/><rect y="380" width="640" height="12" fill="#8A5A30"/>'
    return svg(g + '<text x="436" y="120" font-family="Georgia,serif" font-weight="700" font-size="76" fill="#C0563B">؟</text><text x="590" y="330" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="60" fill="#2E7D6B">؟</text><path d="M240,428 h120 l16,30 h-152 Z" fill="#2F5D8A"/><path d="M300,428 v30" stroke="#FFF" stroke-width="4"/>')


def sea():
    """Under the sea: an open shell with a pearl, fish and a diver's boat above."""
    g = '<rect width="640" height="480" fill="#BFE0EC"/><path d="M0,110 H640 V480 H0 Z" fill="#2F7FA0"/><path d="M0,240 H640 V480 H0 Z" fill="#246A8C"/><path d="M0,110 q32,-16 64,0 t64,0 t64,0 t64,0 t64,0 t64,0 t64,0 t64,0 t64,0 t64,0" stroke="#E6F4F8" stroke-width="7" fill="none"/><path d="M180,110 L60,480 H220 L260,110 Z M380,110 L460,480 H600 L460,110 Z" fill="#FFFFFF" opacity=".08"/>'
    g += '<path d="M250,78 H400 Q388,118 356,120 H290 Q262,118 250,78 Z" fill="#8A5A30"/><path d="M325,78 V16 L376,66 H325" fill="#FFF3CF" stroke="#5E3A1C" stroke-width="5"/><path d="M0,420 Q160,386 330,420 T640,404 V480 H0 Z" fill="#E1C38D"/>'
    g += '<path d="M206,372 Q216,262 320,258 Q424,262 434,372 Z" fill="#E8B8A6"/>' + "".join(f'<path d="M320,372 L{x},{y}" stroke="#C98C7A" stroke-width="5"/>' for x, y in ((226, 318), (262, 280), (320, 260), (378, 280), (414, 318))) + '<path d="M200,372 Q320,346 440,372 Q420,440 320,444 Q220,440 200,372 Z" fill="#D99C88"/><path d="M220,376 Q320,356 420,376 Q400,414 320,416 Q240,414 220,376 Z" fill="#FFF1E8"/><circle cx="320" cy="368" r="34" fill="#FDFBF4"/><circle cx="308" cy="356" r="10" fill="#FFFFFF"/><path d="M344,384 a30,30 0 0 1 -40,12" stroke="#D5D8DE" stroke-width="5" fill="none"/>'
    for x, y, s, c in ((110, 220, 1, "#F2A93B"), (520, 280, -1, "#F2C14E"), (480, 190, -1, "#E8722E")):
        g += f'<g transform="translate({x},{y}) scale({s},1)"><ellipse rx="34" ry="19" fill="{c}"/><path d="M-30,0 l-28,-18 v36 Z" fill="{c}"/><circle cx="18" cy="-4" r="4" fill="#22262B"/></g>'
    return svg(g + '<path d="M70,430 q-20,-40 4,-70 q16,-26 0,-54 M96,432 q20,-30 2,-62 M560,420 q-18,-40 4,-76 M590,420 q16,-30 0,-60" stroke="#3E9B5F" stroke-width="11" fill="none" stroke-linecap="round"/>')


def dinner():
    """A laden family table with plates all around, seen from above."""
    g = '<rect width="640" height="480" fill="#B9824F"/><path d="M0,96 H640 M0,192 H640 M0,288 H640 M0,384 H640" stroke="#A5713F" stroke-width="5"/><ellipse cx="320" cy="240" rx="280" ry="200" fill="#8A4B2A"/><ellipse cx="320" cy="234" rx="270" ry="190" fill="#FFF8EA"/>'
    for x, y in ((128, 180), (128, 300), (250, 94), (392, 94), (512, 180), (512, 300), (320, 384)):
        g += f'<circle cx="{x}" cy="{y}" r="38" fill="#CFE0EE"/><circle cx="{x}" cy="{y}" r="27" fill="#FFFFFF"/>'
    g += '<circle cx="248" cy="226" r="60" fill="#D9AE5E"/><circle cx="248" cy="226" r="50" fill="#F5E3B5"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="15" ry="10" fill="#B5652E"/>' for x, y in ((232, 210), (262, 214), (246, 236), (224, 236), (270, 236), (250, 198)))
    g += '<circle cx="388" cy="222" r="54" fill="#8A5A30"/><circle cx="388" cy="222" r="44" fill="#4F8A3C"/><path d="M364,222 q12,-12 24,0 t24,0" stroke="#7DB158" stroke-width="6" fill="none"/><ellipse cx="312" cy="306" rx="58" ry="30" fill="#C98A45"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="13" fill="#E8BE7E"/>' for x, y in ((290, 302), (332, 300), (312, 314)))
    return svg(g + '<circle cx="424" cy="304" r="32" fill="#7FB04A"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#C8463C"/>' for x, y in ((414, 296), (432, 300), (422, 314))) + '<circle cx="200" cy="316" r="24" fill="#FFFFFF" stroke="#9CC3CC" stroke-width="5"/><circle cx="200" cy="316" r="15" fill="#C0763B"/><circle cx="320" cy="150" r="22" fill="#FFFFFF" stroke="#9CC3CC" stroke-width="5"/><circle cx="320" cy="150" r="13" fill="#E9A52C"/>')


def letters():
    """A desk buried in envelopes, a prize of coins on a card."""
    g = '<rect width="640" height="480" fill="#E3D5BC"/><rect x="70" y="40" width="190" height="130" rx="8" fill="#FFFDF6" stroke="#C0563B" stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="21" fill="#F2C14E" stroke="#B9822F" stroke-width="5"/>' for x, y in ((124, 118), (164, 92), (206, 118))) + '<path d="M500,350 V190" stroke="#8A5A30" stroke-width="11"/><path d="M446,190 h108 l-26,-76 h-56 Z" fill="#2E7D6B"/><path d="M452,194 L380,350 H620 L548,194 Z" fill="#FFF3B5" opacity=".6"/><rect y="350" width="640" height="130" fill="#A8703C"/><rect y="350" width="640" height="14" fill="#8A5A30"/>'
    for i, (x, y, a) in enumerate(((150, 330, -12), (250, 340, 8), (350, 326, -5), (200, 296, 14), (300, 290, -10), (250, 254, 4), (130, 400, 6), (270, 410, -7), (400, 396, 11), (520, 410, -4))):
        g += f'<g transform="translate({x},{y}) rotate({a})"><rect x="-64" y="-38" width="128" height="76" rx="4" fill="{("#FFFDF6", "#F6E7C6", "#DCE8F0")[i % 3]}" stroke="#C7B48C" stroke-width="3"/><path d="M-64,-36 L0,10 L64,-36" fill="none" stroke="#B9A578" stroke-width="5"/></g>'
    return svg(g + '<path d="M560,360 L604,300" stroke="#2F5D8A" stroke-width="13" stroke-linecap="round"/><path d="M552,372 l6,-16 l10,8 Z" fill="#22262B"/>')


def kunafa():
    """A round tray of kunafa with pistachio, one piece lifted out."""
    g = '<rect width="640" height="480" fill="#7E3F4E"/><path d="M0,0 L640,480 M160,0 L640,360 M0,120 L480,480 M320,0 L640,240 M0,240 L320,480 M640,0 L0,480 M480,0 L0,360 M640,120 L160,480 M320,0 L0,240 M640,240 L320,480" stroke="#8F5060" stroke-width="5"/><circle cx="290" cy="246" r="200" fill="#C9D0D6"/><circle cx="290" cy="246" r="182" fill="#9AA5AE"/><path d="M290,246 L462,206 A176,176 0 1 0 424,358 Z" fill="#E08A2B"/><path d="M290,246 L440,212 A154,154 0 1 0 408,344 Z" fill="#F0A33E"/>'
    for i in range(46):
        a = i * 137.5 * 3.14159 / 180
        import math
        r = 22 + (i * 31) % 122
        x, y = 262 + r * math.cos(a), 246 + r * math.sin(a)
        if math.hypot(x - 290, y - 246) < 146 and not (x > 300 and -.34 < math.atan2(y - 246, x - 290) < .8):
            g += f'<rect x="{x - 5:.0f}" y="{y - 4:.0f}" width="11" height="8" rx="3" fill="{("#6FA24E", "#8CBF5F")[i % 2]}" transform="rotate({i * 40 % 180} {x:.0f} {y:.0f})"/>'
    g += '<path d="M290,246 L160,128 M290,246 L120,300 M290,246 L240,416 M290,246 L330,74" stroke="#B96A1C" stroke-width="5"/><g transform="translate(540,350)"><ellipse rx="86" ry="74" fill="#FFFDF6"/><ellipse rx="64" ry="54" fill="#E7EEF2"/><path d="M-44,22 L44,-10 Q52,20 34,38 Z" fill="#F0A33E"/><path d="M-44,22 L34,38 v10 L-44,32 Z" fill="#FFF3CF"/><rect x="6" y="10" width="11" height="8" rx="3" fill="#6FA24E"/><rect x="24" y="16" width="11" height="8" rx="3" fill="#8CBF5F"/></g>'
    return svg(g + '<circle cx="552" cy="120" r="52" fill="#FFFDF6"/><circle cx="552" cy="120" r="34" fill="#A8541E"/><path d="M600,120 q28,4 20,28 q-10,14 -32,6" stroke="#FFFDF6" stroke-width="10" fill="none"/>')


M = {"u14_peace": peace(), "u14_village": town(), "u14_scales": scales(), "u14_boxes": boxes(), "u14_ask": two(room(), "man1", "teen1", "stand", "talk"), "u14_moon": moon(), "u14_sea": sea(), "u14_dinner": dinner(), "u14_letters": letters(), "u14_kunafa": kunafa()}
