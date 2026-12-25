"""Level 2, Unit 2 (Recreation): one illustration for every picture id u2_* in public/content/b2/b2u02.json."""
import sys; sys.path.insert(0, '.')
import math
from health import CAST, GOLD, T_, card, clinic_bg, person, room, sky, svg
from home import sofa, palm
from daily import armchair, book, tv
from weather import cloud, dunes, leafy_tree, pine, sun, tent
from b2unit1 import LONG

CAST.update({
    "hisham2": dict(g="m", skin="m", top="shirt", cloth="#2F4A6B", hair="black", beard="short"),
    "ibrahim2": dict(g="m", skin="t", top="shirt", cloth="#9DB7C6", hair="black", beard="short"),
    "khalid2": dict(g="m", skin="t", top="shirt", cloth="#7A5A3A", hair="black", beard="none"),
    "salman2": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
    "father2": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", beard="full"),
    "mother2": dict(g="f", skin="m", top="dress", cloth="#7B2D3B", hijab="#EADFC8"),
    "kid2a": dict(g="m", skin="m", top="shirt", cloth="#2E7D6B", hair="black", beard="none"),
    "kid2f": dict(g="f", skin="m", top="dress", cloth="#C9783B", hijab="#F0D9A8"),
    "kid2t": dict(g="m", skin="m", top="shirt", cloth="#B8372E", hair="brown", beard="none"),
    "camper2": dict(g="m", skin="t", top="shirt", cloth="#5F7A3A", hair="black", beard="short"),
    "builder2": dict(g="m", skin="t", top="shirt", cloth="#C98A2E", head="helmet", beard="short"),
    "builder2b": dict(g="m", skin="m", top="shirt", cloth="#3F6E8C", head="helmet", beard="none"),
})
GRASS = "#8DBE62"


def waves(ps, c="#BFE3F5"):
    return "".join(f'<path d="M{x},{y} q20,-12 40,0 t40,0" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ps)


def daisies(n=26, y0=330, seed=5):
    g = ""
    for i in range(n):
        x, y = (i * 137 + seed * 31) % 640, y0 + (i * 53 + seed * 17) % (470 - y0)
        s = 0.6 + (y - y0) / 260
        g += f'<g transform="translate({x},{y}) scale({s:.2f})">' + "".join(f'<ellipse cx="0" cy="-8" rx="4" ry="8" fill="#FFFFFF" transform="rotate({a})"/>' for a in range(0, 360, 60)) + '<circle r="5" fill="#F2B632"/></g>'
    return g


def open_book(x, y, s=1.0, c="#2E5E8C"):
    """An open book seen from outside (its cover), held in front of the reader."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-92,-52 Q-46,-70 0,-50 Q46,-70 92,-52 L92,44 Q46,28 0,46 Q-46,28 -92,44 Z" fill="#FFFFFF"/><path d="M-98,-44 Q-48,-60 0,-40 Q48,-60 98,-44 L98,56 Q48,40 0,58 Q-48,40 -98,56 Z" fill="{c}"/>'
            f'<path d="M0,-40 L0,58" stroke="#1E3F60" stroke-width="5"/><rect x="24" y="-18" width="50" height="9" rx="4" fill="{GOLD}"/><rect x="24" y="0" width="38" height="7" rx="3" fill="{GOLD}" opacity=".7"/></g>')


def d1():
    """A visit in hospital: Ibrahim sits up in bed, his friend stands by it."""
    g = clinic_bg() + person("hisham2", 150, 500, 1.0, "talk", 1, turn=1)
    g += '<rect x="560" y="190" width="24" height="290" rx="8" fill="#AEBBC4"/><rect x="404" y="214" width="160" height="150" rx="34" fill="#FFFFFF" stroke="#D5DDE2" stroke-width="4"/>'
    g += person("ibrahim2", 478, 452, 0.92, "stand", -1, turn=-1)
    g += '<path d="M300,400 Q330,366 420,372 L560,366 Q590,368 590,396 L590,452 L300,452 Z" fill="#6FA8BF"/><path d="M300,400 Q330,366 420,372 L560,366 Q590,368 590,396 L590,404 Q440,398 300,424 Z" fill="#FFFFFF"/>'
    return svg(g + '<rect x="286" y="446" width="312" height="18" rx="8" fill="#8FA0AB"/><rect x="300" y="464" width="12" height="16" fill="#5D6B78"/><rect x="572" y="464" width="12" height="16" fill="#5D6B78"/>')


def d2():
    g = room("living") + person("father2", 112, 500, 0.95, "talk", 1, turn=1) + person("mother2", 540, 500, 0.95, "stand", -1, turn=-1)
    return svg(g + person("kid2a", 236, 500, 0.62, "stand", 1) + person("kid2f", 334, 500, 0.62, "stand", -1) + person("kid2t", 430, 500, 0.56, "wave", -1))


def listen():
    return svg(room("living") + person("khalid2", 166, 500, 1.0, "stand", 1, turn=1) + person("salman2", 474, 500, 1.0, "talk", -1, turn=-1))


def pyramids():
    def pyr(x, y, w, h):
        return f'<path d="M{x},{y - h} L{x + w},{y} L{x + w * .18},{y} Z" fill="#B87F3C"/><path d="M{x},{y - h} L{x - w},{y} L{x + w * .18},{y} Z" fill="#DDA857"/>' + "".join(
            f'<path d="M{x - w * k:.0f},{y - h * (1 - k):.0f} L{x + w * .18 * k:.0f},{y - h * (1 - k):.0f}" stroke="#C48F42" stroke-width="3"/>' for k in (.3, .5, .7, .87))
    g = sky("#F2C98A", "#FBEBCB") + sun(530, 100, 44, False) + '<rect y="330" width="640" height="150" fill="#E6C386"/>'
    g += pyr(480, 340, 120, 140) + pyr(270, 352, 210, 240) + '<path d="M0,400 Q180,370 360,404 T640,392 L640,480 L0,480 Z" fill="#D9AF6C"/>'
    return svg(g + palm(70, 440, 0.8))


def istanbul():
    """A great mosque with a cascade of domes and six minarets (Istanbul)."""
    wall, shade, dome = "#DDE3E8", "#C4CDD5", "#7E93A6"

    def dm(x, y, r):
        return f'<path d="M{x - r},{y} A{r},{r * .82:.0f} 0 0 1 {x + r},{y} Z" fill="{dome}"/><path d="M{x},{y - r * .82:.0f} l0,-{max(10, r * .22):.0f}" stroke="{GOLD}" stroke-width="5"/>'

    def mn(x, y, h, w=15):
        return (f'<rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="{wall}"/><rect x="{x + 1}" y="{y - h}" width="{w / 2 - 1}" height="{h}" fill="{shade}"/>'
                + "".join(f'<rect x="{x - w / 2 - 5}" y="{y - h * k:.0f}" width="{w + 10}" height="9" rx="3" fill="{shade}"/>' for k in (.55, .78)) + f'<path d="M{x - w / 2 - 1},{y - h} L{x},{y - h - 46} L{x + w / 2 + 1},{y - h} Z" fill="{dome}"/>')
    g = sky("#8EC3EA", "#EAF4FA") + cloud(110, 90, 0.7) + '<rect y="380" width="640" height="100" fill="#6E9B4A"/>'
    g += "".join(mn(x, 390, h) for x, h in ((60, 230), (580, 230), (166, 280), (474, 280)))
    g += f'<rect x="110" y="300" width="420" height="92" fill="{wall}"/>' + dm(170, 302, 44) + dm(470, 302, 44) + dm(238, 270, 58) + dm(402, 270, 58) + f'<rect x="196" y="262" width="248" height="60" fill="{wall}"/>' + f'<rect x="246" y="212" width="148" height="56" fill="{shade}"/>' + dm(320, 216, 78)
    g += "".join(f'<path d="M{x},392 L{x},350 Q{x + 17},326 {x + 34},350 L{x + 34},392 Z" fill="#6F8294"/>' for x in range(128, 500, 56)) + "".join(f'<rect x="{x}" y="230" width="12" height="24" rx="6" fill="#6F8294"/>' for x in range(260, 380, 24))
    return svg(g + mn(250, 262, 150, 12) + mn(390, 262, 150, 12) + "".join(leafy_tree(x, 470, 0.42) for x in (40, 130, 510, 600)))


def towers():
    """Twin towers joined by a bridge (Kuala Lumpur)."""
    def tw(x):
        g = ""
        for w, y0, y1 in ((98, 230, 430), (80, 150, 230), (58, 96, 150), (34, 62, 96)):
            g += f'<rect x="{x - w / 2}" y="{y0}" width="{w}" height="{y1 - y0}" rx="5" fill="#B9C6D0"/><rect x="{x + w * .12:.0f}" y="{y0}" width="{w * .38:.0f}" height="{y1 - y0}" rx="5" fill="#8FA0AE"/>'
            g += "".join(f'<rect x="{x - w / 2}" y="{y}" width="{w}" height="4" fill="#6F8294"/>' for y in range(y0 + 10, y1 - 4, 14))
        return g + f'<path d="M{x - 10},62 L{x},14 L{x + 10},62 Z" fill="#8FA0AE"/><circle cx="{x}" cy="20" r="5" fill="{GOLD}"/>'
    g = sky("#7FC4EE", "#E2F3FB") + cloud(90, 110, 0.8) + cloud(560, 170, 0.7) + tw(236) + tw(404)
    g += '<rect x="276" y="252" width="88" height="18" fill="#6F8294"/><path d="M286,270 L320,330 L354,270" stroke="#6F8294" stroke-width="8" fill="none"/><rect y="420" width="640" height="60" fill="#5F8C40"/>'
    return svg(g + palm(80, 450, 1.0) + palm(560, 450, 1.15) + "".join(leafy_tree(x, 466, 0.4, "#3F6E3A", "#5F8C40") for x in (170, 320, 470)))


def reading():
    g = sky("#BFE0F2", "#EAF4FA") + sun(90, 80, 36, False) + cloud(500, 80, 0.8) + '<path d="M0,300 Q200,250 420,290 T640,270 L640,480 L0,480 Z" fill="#7FB55A"/>' + leafy_tree(560, 330, 0.9) + daisies(20, 320)
    g += person("kid2a", 300, 510, 1.05, "carry", 1) + open_book(322, 432, 0.95)
    return svg(g + daisies(9, 440, 9))


def run():
    """A runner on a path in the wood, whole figure."""
    sk, sh, pt, hr = "#F8C68C", "#C8323C", "#2F3B4C", "#3A2A28"
    g = sky("#CFE6F2", "#EAF4FA") + '<rect y="300" width="640" height="180" fill="#8DBE62"/>' + "".join(leafy_tree(x, y, s) for x, y, s in ((70, 330, .8), (190, 316, .6), (470, 318, .65), (585, 336, .85)))
    g += '<path d="M0,430 Q320,390 640,430 L640,480 L0,480 Z" fill="#D9C08F"/><ellipse cx="318" cy="446" rx="96" ry="10" fill="#B89B68"/>'
    limb = lambda d, c, w: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    g += limb("M296,226 L252,262 L222,232", _dk(sh), 26) + f'<circle cx="216" cy="226" r="14" fill="{sk}"/>'                       # back arm
    g += limb("M306,316 L268,364 L206,362", _dk(pt), 32) + limb("M204,360 L190,384", "#FFFFFF", 24)                              # back leg
    g += limb("M322,316 L372,352 L356,424", pt, 34) + limb("M354,434 L386,436", "#FFFFFF", 24)                                    # front leg
    g += f'<path d="M282,206 Q318,190 346,208 L346,318 Q318,332 290,318 Z" fill="{sh}" stroke="{sh}" stroke-width="12" stroke-linejoin="round"/>'
    g += limb("M334,228 L346,280 L396,258", _dk(sh, .9), 27) + f'<circle cx="406" cy="252" r="15" fill="{sk}"/>'
    g += f'<rect x="306" y="170" width="28" height="36" rx="12" fill="{_dk(sk, .88)}"/><ellipse cx="324" cy="136" rx="44" ry="48" fill="{sk}"/><circle cx="288" cy="144" r="11" fill="{sk}"/>'
    g += f'<path d="M282,140 Q268,84 326,80 Q376,82 368,122 Q340,102 312,112 Q304,136 294,136 Z" fill="{hr}"/><circle cx="336" cy="136" r="5" fill="{hr}"/><circle cx="358" cy="136" r="5" fill="{hr}"/><path d="M332,158 Q346,170 358,156" stroke="{hr}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return svg(g + "".join(f'<path d="M{x},{y} L{x - w},{y}" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>' for x, y, w in ((170, 200, 60), (150, 280, 80), (166, 330, 50))))


def _dk(c, k=.8):
    return "#" + "".join(f"{int(int(c[i:i + 2], 16) * k):02X}" for i in (1, 3, 5))


def watching():
    """Someone in an armchair in front of the television."""
    g = card("#EFE6D4") + '<rect y="400" width="640" height="80" fill="#D9C49A"/><rect x="40" y="330" width="280" height="90" rx="8" fill="#8E5A32"/><rect x="40" y="330" width="280" height="12" fill="#6B4226"/>' + f'<g transform="translate(6,0)">{tv(180, 200, .78)}</g>' + armchair(478, 480, 1.25, "#4D5B6A") + person("khalid2", 478, 456, 0.86, "stand", -1, turn=-1)
    return svg(g + '<rect x="388" y="428" width="180" height="52" rx="18" fill="#3E4A57"/>')


def bookman():
    g = card("#EFE6D4") + "".join(f'<rect x="{20 + (i % 15) * 41}" y="{40 + (i // 15) * 130 + (i * 7) % 18}" width="34" height="{100 - (i * 7) % 18}" rx="4" fill="{("#7B2D3B", "#2E5E8C", "#2E7D6B", "#C98A2E", "#5B4E7A")[i * 3 % 5]}"/>' for i in range(30))
    g += "".join(f'<rect y="{y}" width="640" height="14" fill="#8E5A32"/>' for y in (140, 270)) + person("salman2", 320, 500, 1.02, "carry", 1) + '<rect y="440" width="640" height="40" fill="#A8713F"/>'
    return svg(g + open_book(340, 420, 0.95, "#7B2D3B"))


def camp_bg():
    return sky("#9FD2F0", "#EAF4FA") + cloud(520, 80, 0.7) + '<path d="M0,300 L130,170 L250,280 L380,150 L520,290 L640,210 L640,480 L0,480 Z" fill="#8CA58C"/>' + "".join(pine(x, 350, s) for x, s in ((40, .7), (120, .55), (540, .6), (610, .8))) + '<path d="M0,330 Q320,300 640,336 L640,480 L0,480 Z" fill="#7FB55A"/>'


def small_tent(x, y, s=1.0, c="#D9772B"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-190 L170,0 L-170,0 Z" fill="{c}"/><path d="M0,-190 L170,0 L70,0 Z" fill="{_dk(c, .82)}"/><path d="M0,-150 L52,0 L-52,0 Z" fill="#3A2A28"/><path d="M0,-150 L-52,0 L-84,0 Q-30,-60 0,-150 Z" fill="#F3D9A8"/>'
            '<path d="M0,-190 L0,-206 M-170,0 L-196,14 M170,0 L196,14" stroke="#6B4226" stroke-width="7" stroke-linecap="round"/></g>')


def camp():
    fire = '<g transform="translate(330,430)"><path d="M-46,10 L46,-6 M-46,-6 L46,10" stroke="#6B4226" stroke-width="14" stroke-linecap="round"/><path d="M0,-76 Q34,-40 26,-14 Q14,4 0,2 Q-16,4 -26,-14 Q-30,-36 -12,-44 Q-10,-60 0,-76 Z" fill="#F08A24"/><path d="M0,-44 Q16,-24 10,-8 Q0,2 -10,-8 Q-14,-24 0,-44 Z" fill="#FFD25A"/></g>'
    return svg(camp_bg() + small_tent(170, 420, 1.15) + small_tent(500, 404, 0.9, "#2E7D9B") + fire)


def in_tent():
    """A camper with a book in front of the open tent."""
    return svg(camp_bg() + small_tent(330, 440, 1.75) + person("camper2", 320, 510, 0.98, "carry", 1) + open_book(340, 438, 0.9, "#2E7D6B"))


def build():
    """Friends building a mosque."""
    g = sky("#BFE0F2", "#EAF4FA") + sun(80, 80, 38, False) + '<rect y="390" width="640" height="90" fill="#D9C08F"/><rect x="150" y="230" width="340" height="170" fill="#F3EBD8"/>'
    g += "".join(f'<path d="M150,{y} L490,{y}" stroke="#DACDAE" stroke-width="3"/>' for y in range(254, 400, 24)) + '<path d="M230,232 Q232,130 320,120 Q408,130 410,232 Z" fill="#3E8E7E"/>' + f'<path d="M320,122 L320,84" stroke="{GOLD}" stroke-width="7"/><circle cx="320" cy="78" r="9" fill="{GOLD}"/>'
    g += '<rect x="512" y="96" width="46" height="304" fill="#F3EBD8"/><rect x="502" y="170" width="66" height="14" fill="#DACDAE"/><path d="M508,98 L535,36 L562,98 Z" fill="#3E8E7E"/><path d="M286,400 L286,320 Q320,280 354,320 L354,400 Z" fill="#8E5A32"/>'
    g += "".join(f'<path d="{d}" stroke="#B8873A" stroke-width="9" stroke-linecap="round"/>' for d in ("M118,400 L118,210", "M196,400 L196,210", "M100,300 L214,300", "M100,232 L214,232"))
    bricks = "".join(f'<rect x="{x}" y="{y}" width="44" height="20" rx="3" fill="#C46A4A" stroke="#A8543A" stroke-width="2"/>' for x, y in ((276, 446), (322, 446), (298, 425)))
    return svg(g + person("builder2", 160, 500, 0.88, "talk", 1, turn=1) + person("builder2b", 480, 500, 0.88, "wave", -1, turn=-1) + bricks)


def forest():
    g = sky("#DCEBD0", "#F4F8E8") + '<rect y="300" width="640" height="180" fill="#7FA85A"/><path d="M290,300 L350,300 L470,480 L170,480 Z" fill="#D9C08F"/>'
    for x, y, s in ((250, 316, .45), (394, 316, .45), (200, 340, .7), (446, 340, .7), (130, 380, 1.05), (520, 380, 1.05), (30, 440, 1.5), (620, 440, 1.5)):
        g += leafy_tree(x, y, s, "#4E7F3A", "#6FA04E")
    return svg(g)


def shore():
    g = sky("#8EC3EA", "#DDEFF9") + sun(520, 90, 42, False) + '<rect y="190" width="640" height="290" fill="#2E86B8"/>' + waves(((60, 230), (300, 214), (470, 246), (180, 270)))
    g += '<path d="M0,350 Q90,300 200,336 T420,330 T640,300 L640,480 L0,480 Z" fill="#FFFFFF"/><path d="M0,372 Q90,322 200,358 T420,352 T640,322 L640,480 L0,480 Z" fill="#EBD9AE"/>'
    shell = f'<path d="M430,430 q22,-34 44,0 q-22,14 -44,0 Z" fill="#E8A98A"/><path d="M440,428 L452,414 L464,428" stroke="#C98468" stroke-width="3" fill="none"/>'
    return svg(g + palm(110, 440, 1.25) + shell)


def desert2():
    return svg(sky("#F3D9A0", "#FBF0D8") + sun(500, 96, 46) + dunes())


M = {
    'u2_d1': d1(), 'u2_d2': d2(), 'u2_listen': listen(), 'u2_pyramids': pyramids(), 'u2_istanbul': istanbul(), 'u2_towers': towers(), 'u2_read': reading(), 'u2_run': run(), 'u2_tv': watching(), 'u2_bookman': bookman(),
    'u2_camp': camp(), 'u2_tent': in_tent(), 'u2_build': build(), 'u2_forest': forest(), 'u2_desert': desert2(), 'u2_shore': shore(),
}
