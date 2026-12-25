"""Level 2, Unit 11 (Islam): one illustration for every picture id u11_* in public/content/b2/b2u11.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, card, person, room, sky, sparkle, svg
from hajj import kaaba3d
from holiday import sack, saa_measure
from pray import mosque_v
from study import shelves
from weather import cloud
from b2unit1 import LONG
from b2unit7 import quran, table
from b2unit9 import globe

CAST.update({
    "carlos11": dict(g="m", skin="l", top="shirt", cloth="#5B4E7A", hair="brown", beard="none"),
    "ahmad11": dict(g="m", skin="m", top="thobe", cloth="#D9C8A6", hair="black", beard="full", head="cap"),
    "smith11": dict(g="m", skin="l", top="shirt", cloth="#C9783B", hair="brown", beard="none"),
    "david11": dict(g="m", skin="d", top="shirt", cloth="#2F7F8A", hair="black", beard="none"),
    "sara11": dict(g="f", skin="m", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "mother11": dict(g="f", skin="m", top="dress", cloth="#3F6E5B", hijab="#EFE3CB"),
    "p11a": dict(g="m", skin="d", top="thobe", cloth="#E7B84A", hair="black", beard="short", head="cap"),
    "p11b": dict(g="m", skin="l", top="shirt", cloth="#2F5D8A", hair="brown", beard="short"),
    "p11c": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="full"),
    "p11d": dict(g="m", skin="t", top="shirt", cloth="#8C3B4E", hair="black", beard="none"),
    "p11e": dict(g="m", skin="m", top="thobe", cloth="#5E8C6A", hair="grey", beard="grey", head="cap"),
})


def book(x, y, w, h, c, r=0):
    """A closed book lying on its side; (x, y) is its lower left corner."""
    return f'<g transform="translate({x},{y}) rotate({r})"><rect x="0" y="{-h}" width="{w}" height="{h}" rx="6" fill="{c}"/><rect x="{w - 14}" y="{-h + 6}" width="14" height="{h - 12}" fill="#FFF8E6"/><rect x="22" y="{-h}" width="8" height="{h}" fill="{GOLD}"/></g>'


def d1():
    """Two men talk in a library, books on the table."""
    return svg(shelves() + person("carlos11", 150, 480, 1.0, "talk", 1, turn=1) + person("ahmad11", 490, 480, 1.0, "stand", -1, turn=-1) + table(404) + book(262, 406, 118, 24, "#2E7D6B") + book(272, 382, 104, 22, "#7B2D3B") + book(266, 360, 98, 18, "#2E5E8C"))


def peoples():
    """Men of different peoples side by side."""
    g = sky("#CFE6F2", "#F3EBD8") + cloud(110, 70, 0.7) + cloud(540, 90, 0.6) + '<rect y="400" width="640" height="80" fill="#D8CFB8"/>'
    for who, x, b, s in (("p11d", 210, 420, 0.8), ("p11e", 430, 420, 0.8), ("p11a", 92, 462, 0.86), ("p11b", 320, 462, 0.86), ("p11c", 548, 462, 0.86)):
        g += person(LONG(who), x, b, s, "stand", 1 if x < 330 else -1)
    return svg(g)


def listen():
    return svg(room("living") + person("mother11", 156, 500, 1.0, "talk", 1, turn=1) + person("sara11", 484, 500, 1.0, "stand", -1, turn=-1))


def quran_blue():
    """The Quran on its stand, in blue and gold."""
    g = quran()
    for a, b in (("#1F5B4C", "#22395E"), ("#2F7562", "#36527E"), ("#7E2F2A", "#2E6B5A"), ("#5E221E", "#1E4B3F")):
        g = g.replace(a, b)
    return g


def d2():
    """Two friends in front of a mosque see a third one coming out of it."""
    return svg(mosque_v(0) + person(LONG("carlos11"), 322, 424, 0.62, "wave", -1) + person("smith11", 120, 500, 1.0, "talk", 1, turn=1) + person("david11", 524, 500, 1.0, "stand", -1, turn=-1))


def books():
    """Carlos lends his books to a friend."""
    g = room("living") + person("carlos11", 150, 500, 1.0, "shake", 1, turn=1) + person("smith11", 494, 500, 1.0, "shake", -1, turn=-1)
    return svg(g + book(262, 372, 122, 24, "#2E7D6B") + book(270, 348, 106, 22, "#7B2D3B") + book(264, 326, 100, 18, "#2E5E8C"))


def world():
    g = '<rect width="640" height="480" fill="#22395E"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#FFFFFF"/>' for x, y in ((60, 60), (140, 160), (90, 330), (560, 80), (600, 220), (540, 400), (200, 40), (460, 40), (40, 440), (610, 440)))
    g += globe(320, 240, 186)
    for x, y, k in ((262, 196, 1), (350, 156, 1), (430, 180, 1), (330, 270, 1), (186, 190, 1), (400, 250, 1)):    # small domes with a crescent
        g += f'<g transform="translate({x},{y}) scale({k})"><path d="M-20,14 L-20,0 Q0,-28 20,0 L20,14 Z" fill="#FFFDF6"/><path d="M-22,14 L22,14" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/><path d="M4,-34 A8,8 0 1 0 6,-22 A6,6 0 1 1 4,-34 Z" fill="{GOLD}"/></g>'
    return svg(g)


def pillars():
    """Five columns under one roof, each with its own sign."""
    g = '<rect width="640" height="480" fill="#F1E6CF"/><path d="M40,150 L320,46 L600,150 Z" fill="#2E7D6B"/><path d="M96,138 L320,56 L544,138" fill="none" stroke="#5FA391" stroke-width="5"/><rect x="40" y="148" width="560" height="26" fill="#23614F"/><path d="M328,92 A24,24 0 1 0 344,126 A19,19 0 1 1 328,92 Z" fill="' + GOLD + '"/><rect x="28" y="424" width="584" height="26" rx="4" fill="#23614F"/><rect x="12" y="450" width="616" height="30" fill="#2E7D6B"/>'
    for i in range(5):
        x = 60 + i * 108
        g += f'<rect x="{x}" y="186" width="88" height="226" fill="#FFFDF6"/><path d="M{x + 14},196 L{x + 14},404 M{x + 74},196 L{x + 74},404" stroke="#E4D8BC" stroke-width="5"/><rect x="{x - 8}" y="174" width="104" height="16" rx="4" fill="{GOLD}"/><rect x="{x - 8}" y="410" width="104" height="16" rx="4" fill="{GOLD}"/><circle cx="{x + 44}" cy="298" r="42" fill="{("#2E5E8C", "#2E7D6B", "#C9783B", "#22395E", "#8C3B4E")[4 - i]}"/>'
    c = lambda i: 60 + (4 - i) * 108 + 44                                                                    # right to left
    w = "#FFFDF6"
    g += f'<path d="M{c(0) - 9},326 L{c(0) - 9},280 Q{c(0)},258 {c(0) + 9},280 L{c(0) + 9},326 Z" fill="{w}"/><path d="M{c(0) - 9},302 L{c(0) - 20},296 Q{c(0) - 24},318 {c(0) - 9},326 L{c(0) + 16},326 Q{c(0) + 24},308 {c(0) + 9},300" fill="{w}"/>'      # one raised finger: the testimony
    g += f'<path d="M{c(1) - 24},322 L{c(1) - 24},304 Q{c(1)},260 {c(1) + 24},304 L{c(1) + 24},322 Z" fill="{w}"/><path d="M{c(1) - 7},322 L{c(1) - 7},308 Q{c(1)},298 {c(1) + 7},308 L{c(1) + 7},322 Z" fill="#2E7D6B"/><path d="M{c(1)},280 L{c(1)},266" stroke="{w}" stroke-width="5"/>'        # prayer
    g += "".join(f'<circle cx="{c(2) + a}" cy="{b}" r="13" fill="{GOLD}" stroke="{w}" stroke-width="5"/>' for a, b in ((-13, 306), (13, 306), (0, 286)))                       # zakat
    g += f'<path d="M{c(3) + 6},272 A27,27 0 1 0 {c(3) + 20},314 A22,22 0 1 1 {c(3) + 6},272 Z" fill="{w}"/><circle cx="{c(3) + 14}" cy="290" r="4.5" fill="{w}"/>'              # fasting
    return svg(g + kaaba3d(c(4) - 2, 322, 0.27))                                                               # hajj


def zakat():
    """Coins and grain set apart for the poor."""
    g = card("#E9E4D8") + '<path d="M60,404 L580,404 L560,440 L80,440 Z" fill="#B5743F"/>' + sack(170, 344, 0.9) + saa_measure(480, 328, 0.8)
    for n, x in ((5, 290), (8, 350)):
        for k in range(n):
            g += f'<ellipse cx="{x}" cy="{394 - k * 15}" rx="34" ry="11" fill="#A8741A"/><ellipse cx="{x}" cy="{389 - k * 15}" rx="34" ry="11" fill="{GOLD}"/><ellipse cx="{x}" cy="{389 - k * 15}" rx="22" ry="6" fill="none" stroke="#F6E3B4" stroke-width="3"/>'
    return svg(g + sparkle(290, 240, 16) + sparkle(400, 190, 20))


M = {'u11_d1': d1(), 'u11_peoples': peoples(), 'u11_listen': listen(), 'u11_quran': quran_blue(), 'u11_d2': d2(), 'u11_books': books(), 'u11_map': world(), 'u11_pillars': pillars(), 'u11_zakat': zakat()}
