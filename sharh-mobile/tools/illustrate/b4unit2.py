"""Level 4, Unit 2: pictures u2_*."""
from b3kit import *
from pray import kaaba_scene


def time():
    """An hourglass beside a list of tasks."""
    g = '<rect width="640" height="480" fill="#E7EEF0"/><rect y="400" width="640" height="80" fill="#A0723C"/>'
    g += '<rect x="96" y="70" width="210" height="26" rx="8" fill="#7E4E2B"/><rect x="96" y="384" width="210" height="26" rx="8" fill="#7E4E2B"/><path d="M116,96 H286 Q286,196 222,238 Q286,284 286,384 H116 Q116,284 180,238 Q116,196 116,96 Z" fill="#DCEBF2" stroke="#9DB8C4" stroke-width="5"/><path d="M134,160 H268 Q258,206 201,236 Q144,206 134,160 Z" fill="#E7B65A"/><path d="M201,236 V350" stroke="#E7B65A" stroke-width="6"/><path d="M124,382 Q140,330 201,318 Q262,330 278,382 Z" fill="#E7B65A"/>'
    g += '<rect x="366" y="90" width="210" height="290" rx="10" fill="#FFFFFF" stroke="#CFC6B4" stroke-width="4"/><rect x="430" y="76" width="82" height="28" rx="8" fill="#8E959C"/>'
    for i, y in enumerate((150, 210, 270, 330)):
        g += f'<rect x="390" y="{y - 16}" width="32" height="32" rx="6" fill="none" stroke="#2E7D6B" stroke-width="5"/><path d="M440,{y} h{(108, 90, 112, 76)[i]}" stroke="#B9B6AE" stroke-width="9" stroke-linecap="round"/>' + (f'<path d="M397,{y} l8,9 l14,-20" fill="none" stroke="#2E7D6B" stroke-width="6" stroke-linecap="round"/>' if i < 2 else "")
    return svg(g)


def waste():
    """A desk with piles of papers and a phone that keeps ringing."""
    g = '<rect width="640" height="480" fill="#F0E7D8"/><rect y="372" width="640" height="108" fill="#9A6A3C"/>'
    for i in range(13):
        g += f'<rect x="{60 + (i * 37) % 23}" y="{352 - i * 20}" width="190" height="18" rx="3" fill="{("#FFFFFF", "#EFEAE0", "#DCE8F4")[i % 3]}" stroke="#CFC6B4" stroke-width="2"/>'
    for i in range(7):
        g += f'<rect x="{276 + (i * 29) % 19}" y="{352 - i * 20}" width="150" height="18" rx="3" fill="{("#EFEAE0", "#FFFFFF")[i % 2]}" stroke="#CFC6B4" stroke-width="2"/>'
    g += '<g transform="rotate(8 530 300)"><rect x="474" y="190" width="112" height="210" rx="18" fill="#22303C"/><rect x="484" y="210" width="92" height="166" rx="6" fill="#5FB0A0"/><circle cx="530" cy="270" r="26" fill="#FFFFFF"/><path d="M518,262 q4,24 24,22 l-2,-8 l-7,1 q-6,-5 -7,-11 l3,-6 Z" fill="#2E7D6B"/></g>'
    g += '<path d="M446,190 q-18,-34 4,-66 M612,186 q22,-28 8,-62 M476,160 q-8,-20 4,-36 M588,154 q10,-14 4,-32" fill="none" stroke="#C8453C" stroke-width="8" stroke-linecap="round"/>'
    return svg(g)


def gardens():
    """Two gardens of vines with palms, a field and a river between them."""
    g = sky("#CFE6F2", "#F3EBD8") + sun(560, 76, 0.7) + '<rect y="250" width="640" height="230" fill="#B9CF93"/><path d="M290,250 Q300,350 250,480 H390 Q350,350 340,250 Z" fill="#7FB9D6"/><path d="M200,260 L286,260 Q290,360 240,470 H130 Z M352,260 H440 L510,470 H404 Q362,360 352,260 Z" fill="#E3C766"/>'
    for cx in (96, 544):
        for r, y in enumerate((300, 360, 424)):
            g += f'<path d="M{cx - 76},{y} V{y - 46} M{cx + 76},{y} V{y - 46} M{cx - 84},{y - 46} H{cx + 84}" stroke="#7E4E2B" stroke-width="6"/>'
            for i in range(6):
                x = cx - 66 + i * 26
                g += f'<circle cx="{x}" cy="{y - 46}" r="16" fill="#4F8A4B"/>' + (f'<path d="M{x - 8},{y - 32} h16 l-8,22 Z" fill="#6B4A8A"/>' if i % 2 else "")
    return svg(g + palm(190, 262, 0.62) + palm(450, 262, 0.62) + palm(30, 256, 0.55) + palm(610, 256, 0.55))


def chamber():
    """A bare clay room: a low bed, a pillow, a small window that looks onto a mosque."""
    g = '<rect width="640" height="480" fill="#E5CBA0"/><rect y="376" width="640" height="104" fill="#B98D5A"/>'
    g += '<path d="M360,250 V140 Q440,60 520,140 V250 Z" fill="#CFE6F2"/><path d="M360,250 V214 H520 V250 Z" fill="#E9CF9C"/><path d="M404,214 v-34 h66 v34 Z" fill="#F3EBD8"/><path d="M410,180 q27,-44 54,0 Z" fill="#2E8B57"/><rect x="486" y="128" width="12" height="86" fill="#F3EBD8"/><path d="M486,128 l6,-18 l6,18 Z" fill="#D4A437"/><path d="M360,250 V140 Q440,60 520,140 V250 Z" fill="none" stroke="#9A7344" stroke-width="12"/>'
    g += '<path d="M60,420 v30 M390,420 v30" stroke="#5E3A1E" stroke-width="16"/><rect x="46" y="392" width="360" height="30" rx="8" fill="#8A5A34"/><rect x="50" y="366" width="352" height="30" rx="12" fill="#F4EEE2"/><rect x="58" y="334" width="96" height="42" rx="18" fill="#FFFFFF" stroke="#DDD5C4" stroke-width="3"/><path d="M180,394 V368 Q280,346 404,366 V402 H190 Z" fill="#8C6B4A"/><path d="M210,372 V400 M260,364 V400 M310,360 V400 M360,362 V400" stroke="#6E5238" stroke-width="5"/>'
    g += '<path d="M500,436 q-26,-50 8,-62 v-20 h32 v20 q34,12 8,62 Z" fill="#B5683F"/><ellipse cx="524" cy="354" rx="18" ry="5" fill="#7E4325"/>' + "".join(f'<path d="M{x},{y} h46" stroke="#D3B27E" stroke-width="6" stroke-linecap="round"/>' for x, y in ((40, 90), (150, 140), (70, 230), (220, 70), (250, 230), (560, 300)))
    return svg(g)


def ball():
    g = park() + '<g transform="translate(474 320)"><circle r="40" fill="#FFFFFF" stroke="#2A2620" stroke-width="4"/><path d="M0,-17 L16,-5 L10,14 L-10,14 L-16,-5 Z" fill="#2A2620"/><path d="M0,-17 V-39 M16,-5 L37,-13 M10,14 L23,32 M-10,14 L-23,32 M-16,-5 L-37,-13" stroke="#2A2620" stroke-width="4"/></g><path d="M420,346 q-24,8 -40,2 M416,320 q-20,2 -36,-6" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" fill="none"/>'
    return svg(g + person("teen1", 210, 510, 1.0, "point", 1, turn=1))


M = {"u2_ball": ball(), "u2_time": time(), "u2_waste": waste(), "u2_gardens": gardens(), "u2_mecca": svg(kaaba_scene()), "u2_room": chamber()}
