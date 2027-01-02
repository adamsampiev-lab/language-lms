"""Level 4, Unit 13: pictures u13_*."""
import math
from b3kit import *
from b2unit9 import plane


def astro():
    """A brass astrolabe on a night sky."""
    g = night() + '<path d="M0,400 Q320,350 640,400 V480 H0 Z" fill="#3A3557"/><g transform="translate(320,256)">'
    g += '<path d="M0,-196 v-26" stroke="#E3B04B" stroke-width="10"/><circle cy="-216" r="17" fill="none" stroke="#E3B04B" stroke-width="9"/><path d="M-38,-164 L0,-204 L38,-164 Z" fill="#C58A2E"/><circle r="172" fill="#C58A2E"/><circle r="154" fill="#F0CB74"/><circle r="128" fill="#DDA944"/>'
    for i in range(36):
        a = math.radians(i * 10)
        r = 132 if i % 3 == 0 else 142
        g += f'<path d="M{154 * math.cos(a):.1f},{154 * math.sin(a):.1f} L{r * math.cos(a):.1f},{r * math.sin(a):.1f}" stroke="#7E5318" stroke-width="{5 if i % 3 == 0 else 3}"/>'
    g += '<circle r="92" fill="none" stroke="#FBE3A2" stroke-width="9"/><circle cy="34" r="58" fill="none" stroke="#FBE3A2" stroke-width="8"/><path d="M-126,0 H126 M0,-126 V126" stroke="#FBE3A2" stroke-width="7"/>'
    g += "".join(f'<path d="M{x},{y} l7,-20 l7,20 Z" fill="#7E5318"/>' for x, y in ((-76, -54), (52, -70), (66, 52), (-90, 62), (-20, -92)))
    return svg(g + '<g transform="rotate(-34)"><rect x="-150" y="-9" width="300" height="18" rx="9" fill="#8A5A1C"/><rect x="-118" y="-22" width="14" height="44" rx="3" fill="#8A5A1C"/><rect x="104" y="-22" width="14" height="44" rx="3" fill="#8A5A1C"/></g><circle r="17" fill="#7E5318"/><circle r="7" fill="#F0CB74"/></g>')


def library():
    """A library hall: shelves of bound books, a globe, a flask, an open book with geometry."""
    g = '<rect width="640" height="480" fill="#EFE0BF"/><path d="M40,330 V120 Q40,40 130,24 Q220,40 220,120 V330 Z M420,330 V120 Q420,40 510,24 Q600,40 600,120 V330 Z" fill="#8A5A30"/><path d="M250,330 V130 Q252,50 320,30 Q388,50 390,130 V330 Z" fill="#BFE0EC"/><path d="M320,30 V330 M250,150 H390 M250,240 H390" stroke="#8A5A30" stroke-width="7"/>'
    cs = ("#8C3B4E", "#2E7D6B", "#2F5D8A", "#D4A437", "#5B4E7A", "#C0563B")
    for x0 in (56, 436):
        for r, y in enumerate((150, 234, 318)):
            x = x0
            for i in range(8):
                w = (15, 19, 17, 21, 14, 18, 20, 16)[(i + r * 3) % 8]
                h = (56, 48, 60, 52, 62, 46, 58, 50)[(i * 3 + r) % 8]
                g += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{cs[(i + r * 2) % 6]}"/><rect x="{x}" y="{y - h + 9}" width="{w}" height="4" fill="#F2D78C"/>'
                x += w + 1
            g += f'<rect x="{x0 - 10}" y="{y}" width="168" height="9" fill="#5E3A1C"/>'
    g += '<rect y="330" width="640" height="150" fill="#C79A62"/><path d="M60,360 H580 V388 H60 Z" fill="#8A5A30"/><path d="M90,388 V480 M550,388 V480" stroke="#6E4422" stroke-width="20"/>'
    g += globe(150, 282, 46) + '<path d="M150,330 v24 M120,358 h60" stroke="#B9822F" stroke-width="10" stroke-linecap="round"/><path d="M104,282 a46,46 0 0 0 92,0" fill="none" stroke="#B9822F" stroke-width="7"/>'
    g += '<path d="M320,352 Q270,322 212,340 V272 Q270,256 320,284 Q370,256 428,272 V340 Q370,322 320,352 Z" fill="#FFFDF6" stroke="#8C3B4E" stroke-width="6"/><path d="M320,284 V352" stroke="#C9B98E" stroke-width="4"/><circle cx="262" cy="302" r="20" fill="none" stroke="#2F5D8A" stroke-width="4"/><path d="M262,302 L282,302 M248,288 L276,316" stroke="#2F5D8A" stroke-width="3"/><path d="M352,324 L390,324 L390,290 Z" fill="none" stroke="#C0563B" stroke-width="4"/>'
    return svg(g + '<path d="M486,272 h28 v28 l30,48 q4,12 -10,12 h-68 q-14,0 -10,-12 l30,-48 Z" fill="#DDEFF3"/><path d="M470,326 h60 l14,22 q4,12 -10,12 h-68 q-14,0 -10,-12 Z" fill="#3E9B8F"/><rect x="480" y="264" width="40" height="12" rx="5" fill="#9CC3CC"/>')


def medicine():
    """An old doctor's table: mortar, jars, herbs, a book, a glass lens with a light ray."""
    g = '<rect width="640" height="480" fill="#E7D9BE"/><rect y="70" width="640" height="14" fill="#8A5A30"/><rect y="200" width="640" height="14" fill="#8A5A30"/>'
    for x, c, h in ((40, "#2F7F8C", 86), (120, "#F4EBD8", 72), (200, "#C0763B", 92), (440, "#F4EBD8", 84), (522, "#2F7F8C", 70), (584, "#C0763B", 90)):
        g += f'<path d="M{x},{200} q-16,-{h // 2} 2,-{h - 14} h44 q18,{h // 2 - 14} 2,{h - 14} Z" fill="{c}"/><rect x="{x - 2}" y="{200 - h}" width="52" height="16" rx="6" fill="#7E4E2B"/><path d="M{x - 4},{200 - h // 2 + 4} h56" stroke="#2B4C7E" stroke-width="5"/>'
    for x in (320, 380):
        g += f'<path d="M{x},84 v70" stroke="#6B5A3A" stroke-width="4"/>' + "".join(f'<ellipse cx="{x + dx}" cy="{y}" rx="8" ry="19" fill="#5E9142" transform="rotate({a} {x + dx} {y})"/>' for dx, y, a in ((-13, 110, 30), (13, 116, -30), (-15, 138, 30), (15, 144, -30), (0, 164, 0)))
    g += '<rect y="350" width="640" height="130" fill="#A8703C"/><rect y="350" width="640" height="14" fill="#8A5A30"/>'
    g += '<path d="M60,316 H190 Q186,392 142,396 H108 Q64,392 60,316 Z" fill="#B98A3E"/><ellipse cx="125" cy="316" rx="65" ry="16" fill="#8A6428"/><rect x="96" y="392" width="58" height="14" rx="5" fill="#9C7230"/><path d="M130,322 L176,232" stroke="#D9AE5E" stroke-width="20" stroke-linecap="round"/>'
    g += '<path d="M330,404 Q280,378 224,394 V318 Q280,302 330,328 Q380,302 436,318 V394 Q380,378 330,404 Z" fill="#FFFDF6" stroke="#8C3B4E" stroke-width="7"/><path d="M330,328 V404" stroke="#C9B98E" stroke-width="4"/>' + "".join(f'<path d="M244,{y} q36,-10 68,4" stroke="#8A97A3" stroke-width="5" fill="none"/>' for y in (338, 354, 370)) + '<path d="M384,330 v46 M384,346 q-16,-2 -16,-16 M384,352 q16,-2 16,-16 M384,366 q-16,-2 -16,-14" stroke="#4C8A46" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return svg(g + '<path d="M640,236 L540,330 L480,392 L640,300 Z" fill="#FFF3B5" opacity=".7"/><circle cx="532" cy="336" r="46" fill="#DDF0F6" opacity=".8"/><circle cx="532" cy="336" r="46" fill="none" stroke="#7E4E2B" stroke-width="11"/><path d="M564,370 L606,420" stroke="#7E4E2B" stroke-width="17" stroke-linecap="round"/>')


def dates():
    """One date and many dates; one sheep column and many; a honey jar."""
    g = '<rect width="640" height="480" fill="#F3E8D0"/><rect x="24" y="24" width="592" height="208" rx="22" fill="#CFE3D2"/><rect x="24" y="248" width="288" height="208" rx="22" fill="#F6DDB0"/><rect x="328" y="248" width="288" height="208" rx="22" fill="#CFE0EE"/>'
    def d(x, y, a=0):
        return f'<g transform="translate({x},{y}) rotate({a})"><ellipse rx="22" ry="34" fill="#7B3F1D"/><ellipse cx="-7" cy="-6" rx="6" ry="16" fill="#A86233"/><path d="M-9,-32 q9,-12 18,0 Z" fill="#E0B45E"/></g>'
    g += d(140, 128) + '<path d="M240,60 V196" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>'
    g += "".join(d(x, y, a) for x, y, a in ((340, 140, -24), (400, 110, 14), (460, 140, -8), (520, 112, 24), (372, 176, 40), (430, 180, -34), (492, 178, 30), (552, 164, -14)))
    g += '<path d="M104,310 H232 Q246,372 226,428 H110 Q90,372 104,310 Z" fill="#E9A52C"/><path d="M118,324 Q108,372 122,414" stroke="#F8CF72" stroke-width="10" fill="none" stroke-linecap="round"/><rect x="98" y="284" width="140" height="30" rx="9" fill="#8A5A30"/><path d="M168,344 l22,13 v24 l-22,13 l-22,-13 v-24 Z" fill="#FFF3CF" stroke="#8A5A30" stroke-width="5"/>'
    for x, y, s in ((400, 420, .8), (472, 420, 1.15), (550, 420, .8)):
        g += f'<g transform="translate({x},{y}) scale({s})"><rect x="-22" y="-118" width="44" height="108" fill="#FFFFFF"/><rect x="-32" y="-134" width="64" height="18" rx="4" fill="#B9C7D4"/><rect x="-32" y="-12" width="64" height="16" rx="4" fill="#B9C7D4"/><path d="M-9,-112 V-16 M9,-112 V-16" stroke="#D5DEE6" stroke-width="5"/></g>'
    return svg(g)


def city():
    """A northern city: brick houses, a river bridge, and a mosque among them."""
    g = sky("#C8DCE8", "#F0EBDC") + cloud(110, 70, .9) + cloud(480, 60, .8)
    for x, w, h, c in ((0, 90, 170, "#B5654A"), (92, 80, 210, "#C98A63"), (460, 84, 200, "#A8574B"), (546, 94, 166, "#CDA073")):
        g += f'<rect x="{x}" y="{370 - h}" width="{w}" height="{h}" fill="{c}"/><path d="M{x - 6},{370 - h} h{w + 12} l-{w // 2 + 6},-44 Z" fill="#5E4A52"/>' + "".join(f'<rect x="{x + 14 + i * (w - 42)}" y="{y}" width="16" height="26" fill="#F6E7B8"/>' for i in (0, 1) for y in range(386 - h, 340, 46))
    g += '<rect x="206" y="250" width="222" height="120" fill="#F8F2E2"/><path d="M234,250 Q236,160 317,140 Q398,160 400,250 Z" fill="#D9A93E"/><path d="M317,140 v-24" stroke="#B9822F" stroke-width="6"/><path d="M316,92 a13,13 0 1 0 10,20 a10,10 0 1 1 -10,-20 Z" fill="#B9822F"/><rect x="178" y="110" width="26" height="260" fill="#F8F2E2"/><rect x="170" y="176" width="42" height="12" fill="#D9A93E"/><path d="M174,110 h34 l-17,-46 Z" fill="#D9A93E"/>' + "".join(f'<path d="M{x},370 v-62 q22,-34 44,0 v62 Z" fill="#4F8C85"/>' for x in (222, 295, 368))
    return svg(g + leafy_tree(446, 380, .55) + '<rect y="370" width="640" height="22" fill="#B7A888"/><rect y="392" width="640" height="88" fill="#6FA9C4"/><path d="M0,420 q30,-10 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 M0,452 q30,-10 60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0 t60,0" stroke="#A8D0E0" stroke-width="5" fill="none"/>')


def camels():
    """Camels in a red desert with a small mosque made of wood."""
    g = sky("#F6C98B", "#FBE8C4") + sun(540, 90, .9) + '<path d="M140,270 Q170,206 300,202 Q440,206 470,270 Z" fill="#B5452C"/><path d="M0,270 H640 V480 H0 Z" fill="#D9773F"/><path d="M0,340 Q200,300 420,344 T640,336 V480 H0 Z" fill="#C9622F"/>'
    g += '<rect x="40" y="230" width="130" height="88" fill="#E9D6B0"/><path d="M28,232 H182 L150,188 H60 Z" fill="#8FA3A8"/><path d="M90,318 v-44 q15,-22 30,0 v44 Z" fill="#7E4E2B"/><path d="M105,188 v-26" stroke="#7E4E2B" stroke-width="5"/><path d="M104,140 a11,11 0 1 0 9,17 a9,9 0 1 1 -9,-17 Z" fill="#7E4E2B"/>'
    g += "".join(f'<g stroke="#7FA050" stroke-width="5" stroke-linecap="round"><path d="M{x},{y} l-16,-22 M{x},{y} l-5,-28 M{x},{y} l8,-28 M{x},{y} l18,-20"/></g>' for x, y in ((40, 420), (596, 330), (300, 462), (560, 460)))
    return svg(g + camel_at(250, 410, .8) + camel_at(470, 424, .95))


def shop():
    """A greengrocer's stall: awning, crates of vegetables, scales."""
    g = '<rect width="640" height="480" fill="#E3C79A"/><rect x="40" y="110" width="560" height="290" fill="#6E4A2C"/><rect x="60" y="120" width="520" height="130" fill="#8E6540"/>'
    g += "".join(f'<path d="M{20 + i * 60},60 h60 v70 q-30,34 -60,0 Z" fill="{("#3E8A5C", "#FFF8E6")[i % 2]}"/>' for i in range(10)) + '<rect x="14" y="48" width="612" height="18" rx="6" fill="#5E3A1C"/><rect y="400" width="640" height="80" fill="#C9A577"/>'
    def crate(x, c, n, shape):
        s = "".join(shape(x + 24 + (i % 4) * 32 + (r % 2) * 10, 312 - r * 20, c) for r in range(2) for i in range(n))
        return s + f'<path d="M{x - 6},318 h152 l-10,82 h-132 Z" fill="#C08A4E"/><path d="M{x},344 h140 M{x + 4},370 h132" stroke="#8E5F2E" stroke-width="6"/>'
    egg = lambda x, y, c: f'<ellipse cx="{x}" cy="{y}" rx="15" ry="25" fill="{c}"/><path d="M{x - 11},{y - 19} q11,-16 22,0 Z" fill="#5E9142"/>'
    rad = lambda x, y, c: f'<path d="M{x},{y - 12} l-8,-20 M{x},{y - 12} l8,-20 M{x},{y - 12} v-24" stroke="#5E9142" stroke-width="6" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="15" fill="{c}"/><path d="M{x - 5},{y + 12} q5,16 10,0" fill="#FFF"/>'
    gr = lambda x, y, c: "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="9" fill="{c}"/>' for dx, dy in ((-9, -8), (9, -8), (0, 0), (-7, 8), (8, 8), (0, -15)))
    g += crate(60, "#5B3A78", 4, egg) + crate(244, "#D64A62", 4, rad) + crate(428, "#7FB04A", 4, gr)
    return svg(g + '<path d="M320,130 V172 M262,172 H378" stroke="#D9B25A" stroke-width="7"/><path d="M262,172 l-26,44 h52 Z M378,172 l-26,44 h52 Z" fill="none" stroke="#D9B25A" stroke-width="4"/><path d="M230,216 h64 q-6,20 -32,20 q-26,0 -32,-20 Z M346,216 h64 q-6,20 -32,20 q-26,0 -32,-20 Z" fill="#D9B25A"/>')


def paris():
    """Letters and coins on a table; a plane over an iron tower in the window."""
    g = '<rect width="640" height="480" fill="#E9DCC6"/><rect x="120" y="30" width="400" height="280" fill="#BFDDEE"/><path d="M120,250 H520 V310 H120 Z" fill="#A9BFA0"/>' + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{270 - y}" fill="#C7B8A6"/><path d="M{x - 3},{y} h{w + 6} l-8,-18 h-{w - 10} Z" fill="#7B8794"/>' for x, y, w in ((132, 210, 56), (192, 226, 50), (400, 216, 56), (460, 204, 52)))
    g += '<path d="M318,62 L306,170 L270,276 H300 Q320,232 340,276 H370 L334,170 L322,62 Z" fill="#7A6152"/><path d="M300,170 H340 M288,214 H352" stroke="#5E483B" stroke-width="8"/><path d="M320,62 v-18" stroke="#5E483B" stroke-width="4"/>' + plane(206, 100, .34)
    g += '<path d="M120,30 H520 V310 H120 Z M320,30" fill="none" stroke="#8A5A30" stroke-width="14"/><rect y="340" width="640" height="140" fill="#A8703C"/><rect y="340" width="640" height="14" fill="#8A5A30"/>'
    for x, y, a in ((180, 408, -8), (250, 424, 7)):
        g += f'<g transform="translate({x},{y}) rotate({a})"><rect x="-76" y="-44" width="152" height="88" rx="5" fill="#FFFDF6" stroke="#D5C7A8" stroke-width="3"/><path d="M-76,-42 L0,14 L76,-42" fill="none" stroke="#C9B48A" stroke-width="5"/><rect x="42" y="12" width="24" height="24" fill="#C0563B"/></g>'
    for x, n in ((430, 2), (484, 4), (540, 1)):
        g += "".join(f'<ellipse cx="{x}" cy="{440 - i * 13}" rx="25" ry="10" fill="#E3B04B" stroke="#A8741F" stroke-width="4"/>' for i in range(n))
    return svg(g)


def door():
    """A grand house with a closed door; worn shoes and a small bundle on the steps."""
    g = '<rect width="640" height="480" fill="#D9CDB8"/>' + "".join(f'<path d="M0,{y} H640" stroke="#C7B99F" stroke-width="4"/>' for y in range(50, 400, 50))
    for x in (60, 480):
        g += f'<rect x="{x}" y="90" width="100" height="160" rx="6" fill="#F6E1A4" stroke="#FFFDF6" stroke-width="12"/><path d="M{x + 50},90 v160 M{x},170 h100" stroke="#FFFDF6" stroke-width="7"/><path d="M{x},90 q20,70 4,150 M{x + 100},90 q-20,70 -4,150" stroke="#B5524A" stroke-width="18" fill="none"/><rect x="{x - 14}" y="262" width="128" height="14" fill="#B5A688"/>'
    g += '<rect x="206" y="70" width="30" height="310" fill="#FFFDF6"/><rect x="404" y="70" width="30" height="310" fill="#FFFDF6"/><path d="M180,74 H460 L320,14 Z" fill="#FFFDF6" stroke="#B5A688" stroke-width="6"/><rect x="242" y="90" width="156" height="290" fill="#2C4A44"/><path d="M320,90 V380" stroke="#1B312D" stroke-width="6"/>' + "".join(f'<rect x="{x}" y="{y}" width="50" height="{h}" fill="none" stroke="#54796F" stroke-width="5"/>' for x in (256, 334) for y, h in ((106, 110), (236, 124))) + '<circle cx="308" cy="226" r="7" fill="#E3B04B"/><circle cx="332" cy="226" r="7" fill="#E3B04B"/>'
    g += '<rect x="180" y="380" width="280" height="24" fill="#EDE5D3"/><rect x="150" y="404" width="340" height="24" fill="#DDD2BB"/><rect x="120" y="428" width="400" height="52" fill="#CBBE9F"/>'
    for x in (250, 300):
        g += f'<path d="M{x},424 v-20 h16 q4,10 26,12 v8 Z" fill="#7E5A3C"/><path d="M{x + 3},408 h10" stroke="#4E3620" stroke-width="4"/>'
    return svg(g + '<path d="M376,424 q-10,-38 24,-44 q36,4 30,44 Z" fill="#9A7B4F"/><path d="M400,382 q-16,-18 -22,-4 q8,10 22,6 q12,8 22,-4 q-8,-14 -22,2" fill="#B59463"/><path d="M388,396 h30 M384,410 h38" stroke="#7E6038" stroke-width="4" stroke-dasharray="8 7"/>')


M = {"u13_astro": astro(), "u13_library": library(), "u13_medicine": medicine(), "u13_dates": dates(), "u13_city": city(), "u13_camels": camels(), "u13_talk": one(classroom(), "man4", "talk"), "u13_shop": shop(), "u13_paris": paris(), "u13_door": door()}
