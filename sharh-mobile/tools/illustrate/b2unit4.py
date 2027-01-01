"""Level 2, Unit 4 (Life in the city): one illustration for every picture id u4_* in public/content/b2/b2u04.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, person, room, sky, svg
from home import palm
from daily import car
from places import city_skyline, pollution, traffic, village
from weather import cloud, leafy_tree, sun
from b2unit1 import LONG

CAST.update({
    "umm4": dict(g="f", skin="m", top="dress", cloth="#6B4A7A", hijab="#EFE3CB"),
    "abu4": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", beard="full"),
    "husayn4": dict(g="m", skin="t", top="shirt", cloth="#2E7D6B", hair="black", beard="short"),
    "rahman4": dict(g="m", skin="m", top="thobe", cloth="#E8DCC4", head="ghutra", ghutra="white", beard="full"),
    "driver4": dict(g="m", skin="m", top="shirt", cloth="#C98A2E", hair="black", beard="short"),
    "police4": dict(g="m", skin="t", top="shirt", cloth="#3F6E9C", head="police", beard="none"),
    "man4": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "woman4": dict(g="f", skin="l", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "boy4": dict(g="m", skin="m", top="shirt", cloth="#B8372E", hair="black", beard="none"),
    "girl4": dict(g="f", skin="m", top="dress", cloth="#5B4E7A", hijab="#E9D5EE"),
})
ROAD = "#6E6A66"


def tower(x, base, w, h, c, dk, win="#DCEAF2", cols=3):
    """A tall building standing on `base`, its right side in shadow."""
    g = f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{c}"/><rect x="{x + w * .72:.0f}" y="{base - h}" width="{w * .28:.0f}" height="{h}" fill="{dk}"/>'
    step = (w - 12) / cols
    return g + "".join(f'<rect x="{x + 8 + i * step:.0f}" y="{y}" width="{step - 7:.0f}" height="11" rx="2" fill="{win}" opacity=".85"/>' for i in range(cols) for y in range(int(base - h + 14), int(base - 14), 22))


def avenue():
    """A wide avenue between skyscrapers."""
    g = sky("#8EC3EA", "#EAF4FA") + cloud(330, 90, 0.7)
    for x, w, h, c, d in ((236, 34, 90, "#B8C6D2", "#94A6B6"), (370, 34, 110, "#C8BFAF", "#A89E8C"), (190, 52, 170, "#C8BFAF", "#A89E8C"), (402, 52, 190, "#9FB2C4", "#7E93A6"),
                          (112, 84, 262, "#9FB2C4", "#7E93A6"), (448, 84, 240, "#D9CDB6", "#B8AB92"), (0, 118, 320, "#D9CDB6", "#B8AB92"), (526, 114, 330, "#8EA3B8", "#6F859B")):
        g += tower(x, 350, w, h, c, d)
    g += f'<rect y="346" width="640" height="134" fill="#C9C1B0"/><path d="M290,346 L350,346 L600,480 L40,480 Z" fill="{ROAD}"/><path d="M320,352 L320,372 M320,388 L320,416 M320,436 L320,474" stroke="#F3EBD8" stroke-width="7"/>'
    g += "".join(palm(x, y, s) for x, y, s in ((206, 384, .34), (434, 384, .34), (120, 430, .6), (520, 430, .6)))
    return svg(g + car(240, 462, 0.32, "#C8323C") + car(416, 424, 0.2, "#FFFFFF"))


def couple():
    return svg(room("living") + person("umm4", 166, 500, 1.0, "talk", 1, turn=1) + person(dict(CAST["abu4"], sad=True), 474, 500, 1.0, "stand", -1, turn=-1))


def friends():
    return svg(sky("#C9DDEA", "#EFF4F6") + city_skyline(1.0, 400) + '<rect y="396" width="640" height="84" fill="#C9C1B0"/>' + person("husayn4", 166, 500, 1.0, "stand", 1, turn=1) + person("rahman4", 474, 500, 1.0, "talk", -1, turn=-1))


def road():
    """A quiet village road with a donkey."""
    g = sky("#BFE0F2", "#EAF4FA") + sun(560, 80, 36, False) + '<path d="M0,280 Q160,200 340,260 T640,230 L640,480 L0,480 Z" fill="#8DBE62"/>'
    for x, y, c in ((110, 300, "#E8D7B4"), (520, 290, "#F0E2C4")):
        g += f'<rect x="{x - 60}" y="{y - 70}" width="120" height="84" fill="{c}"/><path d="M{x - 74},{y - 66} L{x},{y - 118} L{x + 74},{y - 66} Z" fill="#A0523C"/><rect x="{x - 14}" y="{y - 34}" width="28" height="48" fill="#7A5534"/>'
    g += '<path d="M250,300 L330,300 L620,480 L40,480 Z" fill="#D9C08F"/>' + leafy_tree(230, 320, 0.7) + leafy_tree(620, 330, 0.8)
    f, d = "#9A8B7C", "#7C6E60"
    g += '<ellipse cx="330" cy="452" rx="130" ry="12" fill="#B89B68"/>' + "".join(f'<rect x="{x}" y="380" width="20" height="70" rx="8" fill="{c}"/><rect x="{x}" y="438" width="20" height="12" rx="4" fill="#4A3F36"/>' for x, c in ((262, d), (384, d), (240, f), (364, f)))
    g += f'<path d="M222,330 Q226,296 270,296 L372,300 Q410,304 408,344 Q404,396 360,398 L262,398 Q218,396 222,330 Z" fill="{f}"/><path d="M226,322 Q204,350 210,392" stroke="{d}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M368,308 L418,236 Q436,220 456,232 L506,282 Q512,300 492,304 L452,292 L408,356 Z" fill="{f}"/><path d="M426,238 L412,172 Q428,176 442,228 Z M446,230 L446,164 Q464,176 460,232 Z" fill="{d}"/><circle cx="462" cy="258" r="6" fill="#2A2320"/><path d="M486,284 Q504,284 506,294 Q500,306 486,302 Z" fill="#E8DCCB"/>'
    g += '<path d="M262,292 L346,294 L352,350 Q304,364 258,350 Z" fill="#B8372E"/>' + f'<path d="M260,336 L351,338" stroke="{GOLD}" stroke-width="8"/>'
    return svg(g)


def crash():
    """A damaged car behind a warning triangle."""
    g = sky("#C9DDEA", "#EFF4F6") + city_skyline(0.7, 300) + f'<rect y="296" width="640" height="184" fill="{ROAD}"/><path d="M0,380 L70,380 M150,380 L220,380 M560,380 L640,380" stroke="#F3EBD8" stroke-width="6"/>'
    g += car(350, 410, 0.95, "#2E5E8C")
    g += '<path d="M500,300 L566,312 L556,336 L574,356 L562,376 L500,376 Z" fill="#6E6A66"/><path d="M470,302 L510,286 L504,314 L532,322 L512,342 L534,366 L490,372 Z" fill="#24496E"/><path d="M380,236 L404,262 L392,284 M404,262 L424,258" stroke="#FFFFFF" stroke-width="4" fill="none"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EDEFF0" opacity=".8"/>' for x, y, r in ((516, 262, 20), (534, 230, 26), (510, 196, 22)))
    return svg(g + f'<path d="M120,330 L190,456 L50,456 Z" fill="#FFFFFF" stroke="{RED}" stroke-width="16" stroke-linejoin="round"/><rect x="114" y="376" width="12" height="44" rx="5" fill="#1E1A17"/><circle cx="120" cy="435" r="7" fill="#1E1A17"/>')


def crowd():
    """A crowded shopping street."""
    g = sky("#BFE0F2", "#EAF4FA") + "".join(tower(x, 330, w, h, c, d) for x, w, h, c, d in ((0, 130, 300, "#D9CDB6", "#B8AB92"), (130, 90, 230, "#9FB2C4", "#7E93A6"), (420, 90, 250, "#C8BFAF", "#A89E8C"), (510, 130, 310, "#8EA3B8", "#6F859B"), (236, 70, 150, "#B8C6D2", "#94A6B6"), (330, 76, 180, "#D9CDB6", "#B8AB92")))
    g += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}"/>' for x, y, w, h, c in ((132, 150, 34, 90, "#C8323C"), (470, 140, 34, 90, "#2E7D6B"), (20, 250, 90, 34, "#E8B92E"), (530, 250, 90, 34, "#C8323C"))) + '<rect y="326" width="640" height="154" fill="#C9C1B0"/>'
    for row, (y, s, n) in enumerate(((410, 0.34, 9), (450, 0.44, 8), (504, 0.56, 6))):
        for i in range(n):
            who = ("man4", "woman4", "abu4", "boy4", "girl4", "husayn4", "umm4", "rahman4")[(i * 3 + row * 2) % 8]
            g += person(LONG(who), 30 + i * 580 / (n - 1) + (row % 2) * 14, y, s, "stand", 1 if i % 2 else -1)
    return svg(g)


def police():
    """A driver asks a traffic officer the way."""
    g = sky("#C9DDEA", "#EFF4F6") + city_skyline(0.9, 380) + f'<rect y="376" width="640" height="104" fill="{ROAD}"/><path d="M0,430 L640,430" stroke="#F3EBD8" stroke-width="6" stroke-dasharray="60 40"/>'
    return svg(g + light(320, 380, 0.62) + person("driver4", 160, 500, 1.0, "stand", 1, turn=1) + person("police4", 480, 500, 1.0, "talk", -1, turn=-1))


def light(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-10" y="-120" width="20" height="120" fill="#4A4F57"/><rect x="-52" y="-370" width="104" height="256" rx="26" fill="#23272D"/>'
            '<circle cx="0" cy="-324" r="32" fill="#D8392F"/><circle cx="0" cy="-243" r="32" fill="#5A4A1E"/><circle cx="0" cy="-162" r="32" fill="#1F4A33"/></g>')


def signal():
    return svg(sky("#BFE0F2", "#EAF4FA") + city_skyline(0.7, 420) + '<rect y="416" width="640" height="64" fill="#C9C1B0"/>' + light(320, 450, 1.08))


BLOCK, STREET = "#EADFC6", "#FFFFFF"


def sign(x, y, w, text, c, size=22):
    return f'<rect x="{x}" y="{y}" width="{w}" height="42" rx="8" fill="{c}"/>' + T_(x + w / 2, y + 29, text, size, "#FFFFFF")


def way(d):
    return f'<path d="{d}" stroke="{RED}" stroke-width="8" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="2 17"/>'


def head(x, y, a):
    return f'<path d="M0,-15 L24,0 L0,15 Z" fill="{RED}" transform="translate({x},{y}) rotate({a})"/>'


def tlight(x, y):
    return f'<rect x="{x - 9}" y="{y - 24}" width="18" height="48" rx="6" fill="#23272D"/><circle cx="{x}" cy="{y - 14}" r="5" fill="#D8392F"/><circle cx="{x}" cy="{y}" r="5" fill="#E8B92E"/><circle cx="{x}" cy="{y + 14}" r="5" fill="#2E9B5B"/>'


def map1():
    """The way from the dialogue: west, left at the third light, back at the roundabout, right, 200 metres."""
    g = f'<rect width="640" height="480" fill="{BLOCK}"/><rect y="56" width="640" height="56" fill="{STREET}"/><rect x="100" y="56" width="68" height="424" fill="{STREET}"/><rect x="100" y="216" width="540" height="50" fill="{STREET}"/><rect y="392" width="640" height="50" fill="{STREET}"/>'
    g += "".join(f'<rect x="{x}" y="0" width="46" height="112" fill="{STREET}"/>' for x in (300, 500)) + f'<circle cx="134" cy="416" r="62" fill="{STREET}"/><circle cx="134" cy="416" r="24" fill="#8DBE62"/>'
    g += tlight(560, 40) + tlight(360, 40) + tlight(182, 40)
    g += T_(430, 106, "شارِعُ طارِقِ بْنِ زِيادٍ", 24, "#5A4E3A") + f'<g transform="translate(66,330) rotate(-90)">{T_(0, 0, "طَريقُ خالِدِ بْنِ الوَليدِ", 23, "#5A4E3A")}</g>'
    g += sign(180, 276, 140, "صَيْدَلِيَّةٌ", "#2E8B57") + sign(420, 286, 200, "المُسْتَشْفى الجامِعِيُّ", "#C8323C", 21) + f'<rect x="420" y="130" width="200" height="72" rx="10" fill="#2E5E8C"/>' + T_(520, 178, "الجامِعَةُ", 34, "#FFFFFF")
    g += way("M630,66 L116,66 L116,372") + way("M152,372 L152,242 L500,242") + head(606, 66, 180) + head(116, 340, 90) + head(152, 330, -90) + head(500, 242, 0)
    return svg(g + '<circle cx="40" cy="28" r="22" fill="#1E1A17"/><path d="M40,12 L48,34 L40,28 L32,34 Z" fill="#E8C266"/>')


def map2():
    """Badr stands in the lower right corner; the hospital is in the upper left one."""
    g = f'<rect width="640" height="480" fill="{STREET}"/>'
    cols, rows = ((10, 130), (194, 130), (384, 104), (548, 84)), ((10, 80), (104, 80), (246, 80), (384, 86))
    for i, (x, w) in enumerate(cols):
        for j, (y, h) in enumerate(rows):
            if (i, j) != (3, 3):
                g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BLOCK}"/>'
    lab = lambda x, y, w, h, t, c: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>' + T_(x + w / 2, y + h / 2 + 9, t, 24, "#FFFFFF")
    g += lab(10, 10, 130, 80, "المُسْتَشْفى", "#C8323C") + lab(194, 10, 130, 80, "حَديقَةٌ", "#5F9B45") + lab(194, 104, 130, 80, "مَسْجِدٌ", "#2E7D6B") + lab(384, 104, 104, 80, "الجامِعَةُ", "#2E5E8C") + lab(384, 246, 104, 80, "السّوقُ", "#C98A2E") + lab(10, 384, 130, 86, "صَيْدَلِيَّةٌ", "#2E8B57")
    g += T_(420, 224, "شارِعُ سُفْيانَ", 25, "#5A4E3A") + T_(420, 364, "شارِعُ سَعيدٍ", 25, "#5A4E3A")
    ar = "١٢٣"
    g += "".join(f'<rect x="{x - 17}" y="{y}" width="34" height="34" rx="9" fill="#1E1A17"/>' + T_(x, y + 26, ar[k], 24, "#E8C266") for k, (x, y) in enumerate(((518, 128), (354, 128), (167, 270))))
    return svg(g + person("boy4", 592, 512, 0.44, "stand", -1) + T_(592, 366, "بَدْرٌ", 22, "#1E1A17"))


def trip():
    """The family in front of its hotel."""
    g = sky("#BFE0F2", "#EAF4FA") + city_skyline(0.75, 380) + '<rect y="376" width="640" height="104" fill="#C9C1B0"/>' + tower(210, 380, 220, 330, "#F0E2C4", "#D5C49E", "#8FB9D2", 4)
    g += '<rect x="236" y="64" width="168" height="48" rx="8" fill="#1E1A17"/>' + T_(320, 98, "فُنْدُقٌ", 32, "#E8C266") + '<rect x="276" y="304" width="88" height="76" fill="#8C5A3C"/>'
    return svg(g + palm(80, 400, 0.8) + palm(570, 400, 0.8) + person("man4", 130, 500, 0.92, "stand", 1) + person("woman4", 510, 500, 0.92, "stand", -1) + person("boy4", 262, 500, 0.62, "wave", 1) + person("girl4", 378, 500, 0.6, "stand", -1))


def tokyo():
    """A red and white lattice tower above a sea of buildings."""
    g = sky("#F2C9B8", "#FBEBDD") + '<path d="M60,330 L210,190 L250,212 L290,188 L440,330 Z" fill="#8FA3BD"/><path d="M168,230 L210,190 L250,212 L290,188 L334,230 L300,222 L270,240 L240,224 L206,240 Z" fill="#FFFFFF"/>'
    g += "".join(tower(x, 440, w, h, c, d) for x, w, h, c, d in ((0, 80, 170, "#B8C6D2", "#94A6B6"), (80, 70, 120, "#D9CDB6", "#B8AB92"), (150, 84, 190, "#9FB2C4", "#7E93A6"), (234, 80, 130, "#C8BFAF", "#A89E8C"), (560, 80, 210, "#9FB2C4", "#7E93A6")))
    for y0, y1, w0, w1, c in ((60, 130, 5, 14, "#D8392F"), (130, 200, 14, 26, "#FFFFFF"), (200, 290, 26, 48, "#D8392F"), (290, 350, 48, 68, "#FFFFFF"), (350, 440, 68, 104, "#D8392F")):
        g += f'<path d="M{440 - w0},{y0} L{440 + w0},{y0} L{440 + w1},{y1} L{440 - w1},{y1} Z" fill="none" stroke="{c}" stroke-width="11" stroke-linejoin="round"/><path d="M{440 - w0},{y0} L{440 + w1},{y1} M{440 + w0},{y0} L{440 - w1},{y1}" stroke="{c}" stroke-width="7"/>'
    g += '<path d="M440,60 L440,14" stroke="#D8392F" stroke-width="7" stroke-linecap="round"/><rect x="396" y="196" width="88" height="20" rx="5" fill="#F3EBD8"/><rect x="378" y="284" width="124" height="24" rx="5" fill="#F3EBD8"/>'
    return svg(g + '<rect y="436" width="640" height="44" fill="#7FA85A"/>' + "".join(leafy_tree(x, 474, 0.4, "#D98AA0", "#F0B6C6") for x in (40, 130, 230, 330, 560, 620)))


def cairo():
    """A domed mosque with pencil minarets above the Nile."""
    st, sh, dm = "#E8D3A4", "#CDB47E", "#B9C2C8"

    def dome(x, y, r):
        return f'<path d="M{x - r},{y} A{r},{r * .9:.0f} 0 0 1 {x + r},{y} Z" fill="{dm}"/><path d="M{x + r * .3:.0f},{y - r * .85:.0f} A{r},{r * .9:.0f} 0 0 1 {x + r},{y} L{x + r * .5:.0f},{y} Q{x + r * .6:.0f},{y - r * .5:.0f} {x + r * .3:.0f},{y - r * .85:.0f} Z" fill="#96A2AA"/><path d="M{x},{y - r * .9:.0f} l0,-20" stroke="{GOLD}" stroke-width="5"/>'
    mn = lambda x: f'<rect x="{x - 9}" y="90" width="18" height="260" fill="{st}"/><rect x="{x + 1}" y="90" width="8" height="260" fill="{sh}"/><rect x="{x - 15}" y="150" width="30" height="9" fill="{sh}"/><rect x="{x - 15}" y="220" width="30" height="9" fill="{sh}"/><path d="M{x - 10},92 L{x},28 L{x + 10},92 Z" fill="{dm}"/>'
    g = sky("#8EC3EA", "#F8EBCF") + sun(80, 80, 36, False) + '<path d="M0,352 Q320,300 640,352 L640,400 L0,400 Z" fill="#D9BD84"/>' + mn(190) + mn(450)
    g += f'<rect x="150" y="256" width="340" height="104" fill="{st}"/><rect x="224" y="206" width="192" height="60" fill="{st}"/>' + dome(320, 208, 84) + dome(200, 258, 40) + dome(440, 258, 40)
    g += "".join(f'<path d="M{x},360 L{x},306 Q{x + 15},284 {x + 30},306 L{x + 30},360 Z" fill="#8E7442"/>' for x in range(166, 470, 46)) + "".join(f'<rect x="{x}" y="226" width="12" height="22" rx="6" fill="#8E7442"/>' for x in range(244, 400, 28))
    g += '<rect y="392" width="640" height="88" fill="#3E8DB5"/><path d="M40,420 q20,-10 40,0 t40,0 M480,450 q20,-10 40,0 t40,0" stroke="#A9D6EC" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return svg(g + '<path d="M236,440 L360,440 L342,462 L254,462 Z" fill="#8E5A32"/><path d="M296,440 L296,330 Q352,386 366,430 Z" fill="#FFFFFF"/><path d="M296,440 L296,328" stroke="#6B4226" stroke-width="5"/>' + palm(60, 404, 0.8) + palm(584, 404, 0.9))


def newyork():
    """Skyscrapers behind a stone suspension bridge."""
    g = sky("#9CCBEA", "#EAF4FA") + cloud(120, 80, 0.8)
    for x, w, h, c, d in ((290, 54, 210, "#C8BFAF", "#A89E8C"), (348, 60, 280, "#9FB2C4", "#7E93A6"), (412, 50, 190, "#D9CDB6", "#B8AB92"), (466, 70, 300, "#B8C6D2", "#94A6B6"), (540, 54, 230, "#C8BFAF", "#A89E8C"), (596, 50, 180, "#9FB2C4", "#7E93A6")):
        g += tower(x, 380, w, h, c, d)
    g += '<path d="M362,102 L378,40 L394,102 Z" fill="#94A6B6"/><rect y="378" width="640" height="102" fill="#3E7FA6"/><path d="M60,440 q20,-10 40,0 t40,0 M420,450 q20,-10 40,0 t40,0" stroke="#A9D6EC" stroke-width="5" fill="none" stroke-linecap="round"/>'
    cable = lambda x: 116 + (x - 176) ** 2 / 640 if x > 176 else 116 + (176 - x) * 1.1
    g += "".join(f'<path d="M{x},{cable(x):.0f} L{x},332" stroke="#6E7A84" stroke-width="3"/>' for x in range(16, 540, 20) if cable(x) < 330)
    g += '<path d="M0,308 L176,116 Q300,300 560,336" stroke="#4A555E" stroke-width="8" fill="none"/><rect y="328" width="640" height="18" fill="#5D4A3A"/>'
    g += '<path d="M120,430 L120,104 L232,104 L232,430 Z" fill="#B58E63"/><rect x="112" y="92" width="128" height="18" fill="#94714A"/><path d="M136,326 L136,196 Q152,150 168,196 L168,326 Z M184,326 L184,196 Q200,150 216,196 L216,326 Z" fill="#BFDDEB"/><path d="M136,430 L136,350 L168,350 L168,430 Z M184,430 L184,350 L216,350 L216,430 Z" fill="#94714A"/>'
    return svg(g)


M = {
    'u4_d1': couple(), 'u4_village': village(), 'u4_city': avenue(), 'u4_crash': crash(), 'u4_smoke': pollution(), 'u4_jam': traffic(), 'u4_listen': friends(), 'u4_road': road(), 'u4_crowd': crowd(),
    'u4_d2': police(), 'u4_map': map1(), 'u4_light': signal(), 'u4_trip': trip(), 'u4_map2': map2(), 'u4_tokyo': tokyo(), 'u4_cairo': cairo(), 'u4_newyork': newyork(),
}
