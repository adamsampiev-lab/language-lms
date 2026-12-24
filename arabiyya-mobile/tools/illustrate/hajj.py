"""Hajj and umrah for Unit 14: Kaaba from above (tawaf, rounds), Safa and Marwa, miqat, ihram, Arafat, Muzdalifa, Mina, jamarat,
sky times, counting cards (11-19), day cards of Dhu al-Hijjah, and the dialogue scenes."""
import random
import art
import sys; sys.path.insert(0, '.')
from travel import *  # noqa
from travel import T_, P, bag, terminal
from art import CAST, person, svg, room, GOLD, GOLD2, BLACK, SKIN, label, _shade
from kit import card, mosque
from pray import kaaba_scene, nabawi_scene, prayer_sky, mosque_v, plane
from weather import sky, sun, leafy_tree, split
from shop import shirt
from daily import bus
from home import palm

CAST.update({
    "pilgrim": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="short"),
    "pilgrim2": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", hair="black", beard="full"),
    "pilgrim3": dict(g="m", skin="l", top="thobe", cloth="#FFFFFF", hair="brown", beard="short"),
    "pilgrim_f": dict(g="f", skin="m", top="abaya", cloth="#FFFFFF", hijab="#FFFFFF"),
    "salim14": dict(g="m", skin="m", top="shirt", cloth="#2E5E8C", hair="black", beard="none"),
    "jamil14": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
    "father14": dict(g="m", skin="m", top="thobe", cloth="#F3EBD8", head="ghutra", ghutra="white", beard="full"),
    "son14": dict(g="m", skin="m", top="shirt", cloth="#7B2D3B", hair="black", beard="none"),
    "adnan": dict(g="m", skin="d", top="thobe", cloth="#FFFFFF", hair="black", beard="full"),
    "plain14": dict(g="m", skin="l", top="thobe", cloth="#E8E2D2", hair="black", beard="short"),
    "shaved": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="shaved", beard="short"),
})
WHITE = "#FFFFFF"


def ihram(p, x, base, s=1.0, pose="stand", face=1, turn=0):
    """Pilgrim in ihram: white wrap over the left shoulder, right shoulder bare, fold line across the chest."""
    c = CAST[p]
    skin = SKIN[c["skin"]]
    if art.LOOK == 3:
        return person(dict(c, top="ihram"), x, base, s, pose, face, turn=turn)
    g = person(p, x, base, s, pose, face, turn=turn)
    sh = 62 if c["g"] == "m" else 54
    g += (f'<g transform="translate({x},{base}) scale({s})"><path d="M{sh-30},-202 Q{sh-4},-200 {sh+2},-188 L{sh+4},-160 Q{sh-20},-170 {sh-34},-186 Z" fill="{skin}"/>'
          f'<path d="M{-sh+8},-196 L{sh-4},-150" stroke="#D8D6D0" stroke-width="4"/><path d="M{-sh},-70 L{sh},-70" stroke="#E6E4DE" stroke-width="4"/></g>')
    return g


def shaved_head(x, base, s=1.0, turn=0):
    """Overlay: skin-toned head top (no hair) for the shaved pilgrim."""
    return f'<g transform="translate({x},{base}) scale({s})"><path d="M-38,-276 Q-42,-326 0,-322 Q40,-328 38,-276 Q30,-300 0,-304 Q-24,-304 -38,-276 Z" fill="{SKIN["m"]}"/></g>'


def arrow_circle(cx, cy, r, c=GOLD, w=9, n=3, ccw=True):
    """Arc arrows going round a centre (counter-clockwise like tawaf)."""
    g = ""
    import math
    for i in range(n):
        a0 = i * 360 / n + 10
        a1 = a0 + 360 / n - 34
        if ccw:
            a0, a1 = -a0, -a1
        p0 = (cx + r * math.cos(math.radians(a0)), cy + r * 0.62 * math.sin(math.radians(a0)))
        p1 = (cx + r * math.cos(math.radians(a1)), cy + r * 0.62 * math.sin(math.radians(a1)))
        sweep = 0 if ccw else 1
        g += f'<path d="M{p0[0]:.0f},{p0[1]:.0f} A{r},{r*0.62} 0 0 {sweep} {p1[0]:.0f},{p1[1]:.0f}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
        # arrow head: tangent direction at a1
        t = math.radians(a1)
        dx, dy = (-math.sin(t) * r, math.cos(t) * r * 0.62)
        if ccw:
            dx, dy = -dx, -dy
        L = math.hypot(dx, dy)
        dx, dy = dx / L, dy / L
        hx, hy = p1[0] + dx * 18, p1[1] + dy * 18
        g += (f'<path d="M{hx:.0f},{hy:.0f} L{p1[0]-dy*14-dx*6:.0f},{p1[1]+dx*14-dy*6:.0f} L{p1[0]+dy*14-dx*6:.0f},{p1[1]-dx*14-dy*6:.0f} Z" fill="{c}"/>')
    return g


def kaaba3d(x, y, s=1.0):
    """Kaaba in a 3/4 view, bottom centre (x, y)."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-170 L60,-170 L90,-150 L90,0 L-50,0 L-80,-20 Z" fill="#15120D"/>'
            f'<path d="M60,-170 L90,-150 L90,0 L60,-20 Z" fill="#2A2620"/><rect x="-80" y="-130" width="140" height="14" fill="{GOLD}"/>'
            f'<path d="M60,-130 L90,-110 L90,-96 L60,-116 Z" fill="#B58A2A"/><rect x="0" y="-84" width="34" height="54" fill="{GOLD}"/></g>')


def haram_floor(dots=60, seed=3):
    g = '<rect width="640" height="480" fill="#FBF8EE"/>' + "".join(
        f'<line x1="0" y1="{y}" x2="640" y2="{y}" stroke="#EDE6D6" stroke-width="2"/>' for y in range(60, 480, 60))
    return g


def crowd(n, x0, x1, y0, y1, seed=7, cols=(WHITE, "#E8E2D2", WHITE, "#2A2620"), avoid=None, r=(5, 8)):
    rnd = random.Random(seed)
    g = ""
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if avoid and avoid(x, y):
            continue
        g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(*r):.1f}" fill="{rnd.choice(cols)}" stroke="#C9BFA8" stroke-width="1"/>'
    return g


def tawaf_ring(people=True, arrows=True, numbers=False):
    g = haram_floor() + '<ellipse cx="320" cy="250" rx="250" ry="160" fill="#F3EEE2" stroke="#E2D8C4" stroke-width="3"/>'
    if people:
        g += crowd(220, 80, 560, 100, 410, avoid=lambda x, y: ((x - 320) / 130) ** 2 + ((y - 250) / 95) ** 2 < 1 or ((x - 320) / 250) ** 2 + ((y - 250) / 160) ** 2 > 1)
    g += kaaba3d(320, 300, 0.9)
    if arrows:
        g += arrow_circle(320, 260, 200)
    if numbers:
        import math
        for i in range(7):
            a = math.radians(-90 - i * 360 / 7)
            x, y = 320 + 262 * math.cos(a), 252 + 190 * math.sin(a)
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="{BLACK}"/>' + T_(x, y + 11, "١٢٣٤٥٦٧"[i], 30, GOLD2)
    return g


def w_tawaf():
    return svg(tawaf_ring())


def w_around():
    g = haram_floor() + kaaba3d(320, 320, 1.1)
    import math
    for i in range(10):
        a = math.radians(i * 36)
        x, y = 320 + 220 * math.cos(a), 250 + 150 * math.sin(a)
        g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="{GOLD}"/>'
    g += '<ellipse cx="320" cy="250" rx="220" ry="150" fill="none" stroke="' + GOLD + '" stroke-width="4" stroke-dasharray="10 12"/>'
    return svg(g)


def w_rounds():
    return svg(tawaf_ring(people=False, arrows=True, numbers=True))


def maqam(x, y, s=1.0):
    """Golden cage with a small dome over the standing stone."""
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-50" y="-120" width="100" height="120" fill="#E8D7A0" opacity=".35"/>'
            + "".join(f'<line x1="{xx}" y1="-120" x2="{xx}" y2="0" stroke="{GOLD}" stroke-width="5"/>' for xx in range(-50, 51, 14))
            + f'<rect x="-58" y="-128" width="116" height="14" fill="{GOLD}"/><path d="M-46,-128 Q0,-200 46,-128 Z" fill="{GOLD}"/>'
            f'<path d="M-2,-196 L0,-214 L2,-196 Z" fill="{GOLD}"/><circle cx="0" cy="-214" r="5" fill="{GOLD}"/><rect x="-60" y="-6" width="120" height="14" fill="#B58A2A"/>'
            f'<rect x="-24" y="-46" width="48" height="40" rx="6" fill="#B8A88A"/></g>')


def w_maqam():
    g = haram_floor() + crowd(60, 0, 640, 330, 470) + kaaba3d(180, 330, 1.2) + maqam(470, 360, 1.3)
    g += f'<path d="M470,110 L470,140" stroke="{GOLD}" stroke-width="0"/>'
    return svg(g)


def hill(x, y, w, h, c="#A38B6C"):
    return (f'<path d="M{x-w/2},{y} Q{x-w*0.35},{y-h} {x-w*0.05},{y-h} Q{x+w*0.25},{y-h*1.05} {x+w/2},{y} Z" fill="{c}"/>'
            f'<path d="M{x-w*0.2},{y-h*0.6} Q{x},{y-h*0.8} {x+w*0.15},{y-h*0.55}" stroke="{_shade(c,0.8)}" stroke-width="5" fill="none"/>')


def masa_hall(hi=None):
    """Long hall of the sa'y with the hill of Safa on the right and Marwa on the left (book view)."""
    g = '<rect width="640" height="480" fill="#F3EBD8"/><rect y="0" width="640" height="70" fill="#E2D8C4"/>'
    g += "".join(f'<rect x="{x}" y="70" width="18" height="300" fill="#E8E2D2"/><path d="M{x},120 Q{x+40},80 {x+80},120" stroke="#D8CFB8" stroke-width="6" fill="none"/>' for x in range(20, 640, 80))
    g += '<rect y="370" width="640" height="110" fill="#FBF8EE"/><rect x="290" y="370" width="60" height="110" fill="#E8E2D2"/>'
    g += hill(560, 380, 170, 120, "#A38B6C" if hi in (None, "safa") else "#C7B9A4") + hill(80, 380, 170, 110, "#A38B6C" if hi in (None, "marwa") else "#C7B9A4")
    if hi == "safa":
        g += label("الصَّفا", 520, 452)
    if hi == "marwa":
        g += label("المَرْوَةُ", 120, 452)
    return g


def w_safa():
    return svg(masa_hall("safa") + crowd(30, 300, 480, 390, 470))


def w_marwa():
    return svg(masa_hall("marwa") + crowd(30, 160, 340, 390, 470))


def w_between():
    g = masa_hall() + ihram("pilgrim", 320, 470, 0.75, "stand", 1)
    g += f'<path d="M200,300 L150,300 M170,282 L150,300 L170,318 M440,300 L490,300 M470,282 L490,300 L470,318" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def w_say():
    g = masa_hall() + ihram("pilgrim2", 230, 470, 0.7, "stand", -1, turn=-1) + ihram("pilgrim3", 420, 480, 0.7, "stand", 1, turn=1)
    g += f'<path d="M500,200 L140,200 M170,180 L140,200 L170,220" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<path d="M140,240 L500,240 M470,220 L500,240 L470,260" stroke="{BLACK}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".6"/>'
    return svg(g)


def w_miqat():
    return svg(mosque_v(3) + ihram("pilgrim", 120, 500, 0.6, "stand", 1, turn=1) + ihram("pilgrim2", 540, 500, 0.6, "stand", -1, turn=-1)
               + label("الميقاتُ", 320, 140))


def cloth_piece(x, y, w, h, r=0):
    return (f'<g transform="translate({x},{y}) rotate({r})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="#D8D6D0" stroke-width="4"/>'
            + "".join(f'<line x1="{-w/2+12}" y1="{-h/2+yy}" x2="{w/2-12}" y2="{-h/2+yy}" stroke="#ECEAE4" stroke-width="3"/>' for yy in range(20, int(h) - 10, 22)) + '</g>')


def sandal(x, y, s=1.0, flip=1):
    return (f'<g transform="translate({x},{y}) scale({s*flip},{s})"><path d="M-30,-80 Q0,-100 30,-80 L34,70 Q0,92 -34,70 Z" fill="#8C5A3C"/>'
            f'<path d="M-30,-20 Q0,0 30,-20" stroke="#4A3020" stroke-width="12" fill="none"/><path d="M0,-80 L0,-30" stroke="#4A3020" stroke-width="8"/></g>')


def w_ihram():
    return svg(card("#E9E4D8") + cloth_piece(230, 220, 260, 170, -6) + cloth_piece(400, 270, 240, 160, 5) + sandal(170, 400, 0.6, 1) + sandal(250, 410, 0.6, -1))


def w_wears():
    return svg(room("living") + ihram("pilgrim", 320, 500, 1.1, "stand", 1) + cloth_piece(520, 380, 120, 80, 8))


def w_takesoff():
    g = room("living") + person("plain14", 300, 500, 1.1, "wave", 1)
    g += shirt(470, 170, 0.45, "#2E5E8C")
    g += f'<path d="M520,260 Q560,300 540,340 M528,322 L540,340 L558,324" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return svg(g)


def arafat_hill(x=320, y=380, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">' + hill(0, 0, 420, 190, "#9C8466") + hill(-150, 0, 200, 90, "#B09A7A")
    g += '<rect x="-2" y="-260" width="22" height="80" fill="#FFFFFF" stroke="#D8D6D0" stroke-width="3"/><rect x="-6" y="-266" width="30" height="10" fill="#E8E2D2"/>'
    g += crowd(80, -200, 200, -170, -10, seed=11, r=(3, 5)) + '</g>'
    return g


def tents(y0=300, rows=3, c=WHITE):
    g = ""
    for r in range(rows):
        y = y0 + r * 50
        for i in range(-1, 11):
            x = i * 66 + (33 if r % 2 else 0)
            g += f'<path d="M{x-30},{y+40} L{x},{y} L{x+30},{y+40} Z" fill="{c}" stroke="#C9C2B4" stroke-width="2"/><path d="M{x},{y} L{x},{y+40}" stroke="#C9C2B4" stroke-width="2"/>'
    return g


def w_arafat():
    return svg(sky("#BFE0F2", "#F3E7CE") + '<rect y="380" width="640" height="100" fill="#D9C8A0"/>' + arafat_hill(320, 390) + crowd(120, 0, 640, 395, 475, seed=5))


def w_wuquf():
    g = sky("#BFE0F2", "#F3E7CE") + sun(540, 80, 40) + '<rect y="330" width="640" height="150" fill="#D9C8A0"/>' + arafat_hill(320, 340, 0.8)
    for i, (p, x) in enumerate((("pilgrim", 150), ("pilgrim2", 320), ("pilgrim3", 490))):
        g += ihram(p, x, 520, 0.75, "wave", 1 if i % 2 else -1)
    return svg(g)


def night():
    return '<rect width="640" height="480" fill="#141A2E"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((60, 50), (180, 110), (300, 40), (420, 90), (560, 50), (610, 150), (250, 160), (120, 190)))


def w_muzdalifa():
    g = night() + '<path d="M440,60 A44,44 0 1 0 476,130 A36,36 0 1 1 440,60 Z" fill="#F3EBD8"/>' + '<path d="M0,300 L140,230 L260,290 L400,220 L640,300 L640,480 L0,480 Z" fill="#3A332B"/>'
    g += '<rect y="330" width="640" height="150" fill="#5A4E40"/>'
    rnd = random.Random(4)
    for i in range(18):
        x, y = 20 + i * 36 + rnd.uniform(-8, 8), 380 + (i % 3) * 30
        g += f'<ellipse cx="{x:.0f}" cy="{y}" rx="22" ry="12" fill="#E8E2D2"/><circle cx="{x-14:.0f}" cy="{y-10}" r="9" fill="{SKIN[rnd.choice("lmtd")]}"/>'
    g += "".join(f'<circle cx="{x}" cy="{470 - (x % 7)}" r="5" fill="#9A948C"/>' for x in range(30, 640, 23))
    return svg(g)


def w_mina():
    g = sky("#CFE6F2") + '<path d="M0,260 L120,150 L220,230 L330,130 L470,240 L560,170 L640,220 L640,480 L0,480 Z" fill="#A38B6C"/>'
    g += '<rect y="290" width="640" height="190" fill="#E8E2D2"/>' + tents(290, 4)
    return svg(g)


def jamarat(x=320, y=430, s=1.0, levels=3):
    """Long oval wall of the jamrah inside a multi-level bridge."""
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for i in range(levels):
        yy = -i * 110
        g += f'<rect x="-300" y="{yy-24}" width="600" height="24" fill="#D8D2C4"/><rect x="-300" y="{yy-24}" width="600" height="6" fill="#B9AE9C"/>'
        if i:
            g += "".join(f'<rect x="{xx}" y="{yy}" width="16" height="86" fill="#E8E2D2"/>' for xx in (-280, -120, 104, 264))
    g += '<rect x="-36" y="-330" width="72" height="320" rx="14" fill="#B9AE9C"/><rect x="-26" y="-330" width="20" height="320" fill="#CFC5B2"/>'
    g += '<ellipse cx="0" cy="-8" rx="110" ry="20" fill="#9A948C"/></g>'
    return g


def w_jamra():
    return svg(sky("#CFE6F2") + '<rect y="400" width="640" height="80" fill="#E8E2D2"/>' + jamarat(320, 440, 1.0) + label("الكُبْرى", 320, 470))


def w_stoning():
    g = sky("#CFE6F2") + '<rect y="400" width="640" height="80" fill="#E8E2D2"/>' + jamarat(470, 440, 0.8, 2)
    g += ihram("pilgrim", 180, 520, 0.9, "wave", 1, turn=1)
    g += '<path d="M245,170 Q330,110 420,200" stroke="#9A948C" stroke-width="3" fill="none" stroke-dasharray="6 8"/><circle cx="420" cy="200" r="7" fill="#7A746C"/><circle cx="350" cy="140" r="6" fill="#7A746C"/>'
    return svg(g)


def sheep(x, y, s=1.0, flip=1):
    rnd = random.Random(int(x))
    wool = "".join(f'<circle cx="{rnd.uniform(-80, 70):.0f}" cy="{rnd.uniform(-70, -20):.0f}" r="{rnd.uniform(22, 30):.0f}" fill="#F7F3EA"/>' for _ in range(14))
    return (f'<g transform="translate({x},{y}) scale({s*flip},{s})"><rect x="-60" y="-30" width="12" height="60" rx="5" fill="#3A332B"/><rect x="-30" y="-30" width="12" height="62" rx="5" fill="#3A332B"/>'
            f'<rect x="30" y="-30" width="12" height="60" rx="5" fill="#3A332B"/><rect x="54" y="-30" width="12" height="62" rx="5" fill="#3A332B"/>'
            f'<ellipse cx="0" cy="-45" rx="95" ry="50" fill="#EFE9DC"/>{wool}'
            f'<ellipse cx="110" cy="-80" rx="30" ry="22" fill="#3A332B" transform="rotate(20,110,-80)"/><ellipse cx="94" cy="-96" rx="14" ry="7" fill="#2A2620" transform="rotate(-30,94,-96)"/>'
            f'<circle cx="120" cy="-86" r="4" fill="#FFFFFF"/></g>')


def w_hady():
    return svg(sky("#CFE6F2") + '<rect y="330" width="640" height="150" fill="#D9C8A0"/>' + sheep(220, 380, 1.0, 1) + sheep(470, 420, 0.8, -1) + palm(590, 360, 0.6))


def w_head():
    g = card("#E9E4D8") + person("plain14", 320, 700, 1.9, "stand", 1)
    g += f'<path d="M520,110 L440,150 M462,126 L440,150 L470,156" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def w_heads():
    g = card("#E9E4D8")
    for p, x in (("plain14", 130), ("salim14", 320), ("adnan", 510)):
        g += person(p, x, 640, 1.3, "stand", 1)
    return svg(g)


def razor(x, y, s=1.0, r=-30):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-14" y="0" width="28" height="120" rx="12" fill="#2F3B4C"/>'
            f'<rect x="-40" y="-26" width="80" height="30" rx="6" fill="#C9D3DB" stroke="#9AA3AD" stroke-width="3"/></g>')


def w_shave():
    g = room("living") + ihram("shaved", 300, 540, 1.15, "stand", 1) + (shaved_head(300, 540, 1.15) if art.LOOK != 3 else "") + razor(410, 240, 0.9, -40)
    rnd = random.Random(2)
    g += "".join(f'<path d="M{x:.0f},{y:.0f} q6,8 0,16" stroke="#1E1A17" stroke-width="3" fill="none"/>' for x, y in ((rnd.uniform(220, 420), rnd.uniform(300, 460)) for _ in range(12)))
    return svg(g)


def w_talbiya():
    g = sky("#CFE6F2") + '<rect y="400" width="640" height="80" fill="#D9C8A0"/>' + ihram("pilgrim", 220, 520, 0.95, "wave", -1, turn=1)
    g += (f'<rect x="300" y="60" width="320" height="110" rx="26" fill="#FFFFFF" stroke="{GOLD}" stroke-width="4"/><path d="M320,160 L290,210 L350,166 Z" fill="#FFFFFF" stroke="{GOLD}" stroke-width="4"/>'
          f'<rect x="318" y="150" width="40" height="18" fill="#FFFFFF"/>' + T_(460, 108, "لَبَّيْكَ اللّهُمَّ", 34, "#15120D") + T_(460, 150, "لَبَّيْكَ", 34, "#15120D"))
    return svg(g)


def plate_no(x, y):
    return (f'<g transform="translate({x},{y})"><ellipse cx="0" cy="0" rx="90" ry="34" fill="#FFFFFF" stroke="#D8D6D0" stroke-width="4"/>'
            f'<ellipse cx="0" cy="-4" rx="60" ry="20" fill="#F3EEE2"/><rect x="104" y="-74" width="36" height="74" rx="6" fill="#CFE3EE" stroke="#9AA3AD" stroke-width="3"/>'
            f'<circle cx="30" cy="-20" r="110" fill="none" stroke="#C8323C" stroke-width="12"/><line x1="-48" y1="58" x2="108" y2="-98" stroke="#C8323C" stroke-width="12"/></g>')


def w_fasts():
    g = sky("#9FD0EA") + sun(540, 80, 42) + '<rect y="380" width="640" height="100" fill="#D9C8A0"/>'
    g += person("salim14", 190, 520, 0.95, "stand", 1, turn=1) + plate_no(440, 300)
    return svg(g)


def lantern(x, y, s=1.0, c=GOLD):
    return (f'<g transform="translate({x},{y}) scale({s})"><line x1="0" y1="-120" x2="0" y2="-60" stroke="#6E6258" stroke-width="3"/>'
            f'<path d="M-20,-60 L20,-60 L30,-40 L-30,-40 Z" fill="{c}"/><path d="M-30,-40 L30,-40 L22,40 L-22,40 Z" fill="#F8D25A" stroke="{c}" stroke-width="5"/>'
            f'<path d="M0,-40 L0,40 M-26,0 L26,0" stroke="{c}" stroke-width="3"/><path d="M-22,40 L22,40 L12,58 L-12,58 Z" fill="{c}"/></g>')


def w_eid():
    g = '<rect width="640" height="480" fill="#1F2A3D"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((80, 260), (560, 300), (300, 60), (420, 200)))
    g += lantern(120, 170, 1.1) + lantern(520, 150, 1.0, "#C8323C") + lantern(220, 120, 0.7, "#2E8B57") + lantern(420, 110, 0.7)
    g += '<path d="M300,250 A70,70 0 1 0 360,360 A56,56 0 1 1 300,250 Z" fill="#F3EBD8"/>'
    g += T_(320, 430, "عيدٌ مُبارَكٌ", 48, GOLD2)
    return svg(g)


def sparkle(x, y, r=14, c=GOLD):
    return f'<path d="M{x},{y-r} L{x+r*0.3},{y-r*0.3} L{x+r},{y} L{x+r*0.3},{y+r*0.3} L{x},{y+r} L{x-r*0.3},{y+r*0.3} L{x-r},{y} L{x-r*0.3},{y-r*0.3} Z" fill="{c}"/>'


def w_joy():
    g = room("living") + person("jamil14", 320, 520, 1.15, "wave", 1)
    g += sparkle(170, 120, 20) + sparkle(470, 90, 16) + sparkle(500, 220, 12) + sparkle(140, 260, 12)
    return svg(g)


def w_feels():
    g = room("living") + person("pilgrim", 320, 520, 1.15, "self", 1)
    g += f'<path d="M300,370 C288,352 262,362 268,382 C274,398 300,410 300,410 C300,410 326,398 332,382 C338,362 312,352 300,370 Z" fill="#C8323C" opacity=".9"/>'
    g += sparkle(200, 140, 16) + sparkle(450, 130, 14)
    return svg(g)


def w_man():
    return svg(room("living") + person("father14", 320, 500, 1.15, "stand", 1))


def w_arrives():
    g = sky("#CFE6F2") + '<rect y="380" width="640" height="100" fill="#C9C2B4"/>'
    g += '<rect x="380" y="140" width="240" height="250" fill="#E8E2D2"/><rect x="380" y="140" width="240" height="30" fill="' + GOLD + '"/>'
    g += "".join(f'<rect x="{x}" y="{y}" width="40" height="36" fill="#BFDDEB"/>' for x in (400, 460, 520, 570) for y in (190, 250))
    g += '<rect x="470" y="310" width="60" height="80" fill="#7A5534"/>'
    g += bus(220, 430, 0.62, school=False) + f'<path d="M440,420 L520,420 M500,404 L520,420 L500,436" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def sky_time(kind):
    if kind == "noon":
        g = prayer_sky("dhuhr")
        g += f'<path d="M320,180 L320,230" stroke="{BLACK}" stroke-width="0"/>'
        return svg(g)
    if kind == "sunrise":
        g = '<rect width="640" height="480" fill="#F6C98A"/><rect width="640" height="200" fill="#9FC3E0" opacity=".7"/><circle cx="320" cy="360" r="72" fill="#F8D25A"/>'
        g += '<rect y="360" width="640" height="120" fill="#8C7356"/>'
        g += f'<path d="M520,330 L520,230 M500,252 L520,230 L540,252" stroke="{BLACK}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        return svg(g)
    g = '<rect width="640" height="480" fill="#F2A35A"/><rect width="640" height="200" fill="#B5543A" opacity=".55"/><circle cx="320" cy="360" r="72" fill="#F8D25A"/>'
    g += '<rect y="360" width="640" height="120" fill="#5E3F25"/>'
    g += f'<path d="M520,230 L520,330 M500,308 L520,330 L540,308" stroke="{BLACK}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


# ---------------------------------------------------------------- counting
def pencil(x, y, s=1.0, c="#E9B82E", r=0):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-9" y="-60" width="18" height="100" fill="{c}"/><rect x="-9" y="-70" width="18" height="12" fill="#E7A1A1"/>'
            f'<path d="M-9,40 L9,40 L0,64 Z" fill="#F1D3A8"/><path d="M-3,56 L3,56 L0,64 Z" fill="#1E1A17"/></g>')


def pens(n):
    """n pencils in rows of five, easy to count."""
    cols = ["#E9B82E", "#C8323C", "#2E5E8C", "#2E8B57", "#7B2D3B"]
    g = card("#F3EBD8")
    rows = (n + 4) // 5
    for i in range(n):
        r, k = divmod(i, 5)
        x = 120 + k * 100
        y = 250 + (r - (rows - 1) / 2) * 106
        g += pencil(x, y, 0.72, cols[k])
    return svg(g)


def squares(n):
    g = card("#F3EBD8")
    rows = (n + 4) // 5
    for i in range(n):
        r, k = divmod(i, 5)
        g += f'<rect x="{120 + k*84}" y="{240 - rows*42 + r*84 + 4}" width="70" height="70" rx="10" fill="{GOLD if r % 2 == 0 else "#2E5E8C"}"/>'
    return svg(g)


def day_card(n):
    g = card("#E9E4D8") + '<rect x="190" y="80" width="260" height="320" rx="20" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/>'
    g += f'<rect x="190" y="80" width="260" height="80" rx="20" fill="{BLACK}"/><rect x="190" y="130" width="260" height="30" fill="{BLACK}"/>'
    g += "".join(f'<rect x="{x}" y="62" width="14" height="40" rx="7" fill="#9AA3AD"/>' for x in (250, 376))
    g += T_(320, 138, "ذو الحِجَّةِ", 34, GOLD2) + T_(320, 330, ad(n), 140, "#15120D")
    return svg(g)


def ad(n):
    return "".join("٠١٢٣٤٥٦٧٨٩"[int(c)] for c in str(n))


# ---------------------------------------------------------------- dialogues + reading
def d1():
    g = room("living") + '<rect x="250" y="60" width="140" height="110" rx="10" fill="#1F2A3D"/><path d="M300,84 A26,26 0 1 0 334,140 A21,21 0 1 1 300,84 Z" fill="' + GOLD2 + '"/>'
    g += person("salim14", 170, 500, 1.05, "talk", 1, turn=1) + person("jamil14", 470, 500, 1.05, "stand", -1, turn=-1)
    return svg(g)


def d2():
    g = room("living") + '<rect x="250" y="50" width="150" height="120" rx="8" fill="#FFFFFF" stroke="' + GOLD + '" stroke-width="6"/>'
    g += f'<g transform="translate(325,110) scale(.2)">{kaaba3d(0, 200, 1.4)}</g>'
    g += person("son14", 180, 520, 0.95, "talk", 1, turn=1) + person("father14", 470, 500, 1.05, "stand", -1, turn=-1)
    return svg(g)


def d3():
    g = sky("#CFE6F2") + '<rect y="250" width="640" height="230" fill="#E8E2D2"/>' + tents(220, 2)
    g += ihram("plain14", 180, 520, 1.0, "talk", 1, turn=1) + ihram("adnan", 470, 520, 1.0, "stand", -1, turn=-1)
    return svg(g)


def r_salih():
    return split(svg(kaaba_scene()), svg(nabawi_scene()), "مَكَّةُ", "المَدينَةُ")
