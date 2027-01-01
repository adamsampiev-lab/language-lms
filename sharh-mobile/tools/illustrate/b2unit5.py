"""Level 2, Unit 5 (Knowledge and learning): one illustration for every picture id u5_* in public/content/b2/b2u05.json."""
import math
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, person, room, sky, svg
from home import palm
from study import college, laptop
from weather import cloud, sun
from b2unit1 import LONG
from b2unit2 import open_book

CAST.update({
    "mubarak5": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="full"),
    "salim5": dict(g="m", skin="m", top="shirt", cloth="#2E7D6B", hair="black", beard="short"),
    "ahmad5": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="none"),
    "dean5": dict(g="m", skin="m", top="shirt", cloth="#5A4632", hair="gray", beard="full"),
    "bashir5": dict(g="m", skin="m", top="shirt", cloth="#C98A2E", hair="black", beard="none"),
    "father5": dict(g="m", skin="t", top="thobe", cloth="#E8DCC4", head="cap", beard="full"),
    "mother5": dict(g="f", skin="m", top="dress", cloth="#3F6E5B", hijab="#EFE3CB"),
    "fatima5": dict(g="f", skin="m", top="dress", cloth="#8C3B4E", hijab="#F0DFC2", book="#2E7D6B"),
    "aisha5": dict(g="f", skin="l", top="dress", cloth="#5B4E7A", hijab="#E9D5EE", book="#B8372E"),
    "sheikh5": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", beard="full"),
    "pupil5": dict(g="m", skin="m", top="thobe", cloth="#F0E2C4", head="cap", beard="none", book="#A0723C"),
    "pupil5b": dict(g="m", skin="t", top="thobe", cloth="#DDE6EA", head="cap", beard="none", book="#A0723C"),
    "small5": dict(g="m", skin="m", top="shirt", cloth="#C8323C", hair="black", beard="none"),
    "grad5": dict(g="m", skin="m", top="thobe", cloth="#23272D", hair="black", beard="short"),
})


def words(x, y, w, n=4, c="#C9BFA8", gap=20):
    """Grey lines standing for text on a sheet of paper."""
    return "".join(f'<rect x="{x + (0 if i % 3 else w * .14):.0f}" y="{y + i * gap}" width="{w * (1 if i % 3 else .86):.0f}" height="7" rx="3" fill="{c}"/>' for i in range(n))


def d1():
    return svg(college("كُلِّيَّةُ الهَنْدَسَةِ") + person("mubarak5", 150, 500, 1.0, "talk", 1, turn=1) + person("salim5", 490, 500, 1.0, "stand", -1, turn=-1))


def papers():
    """A folder of documents: a photo, a form, a stamp."""
    g = '<rect width="640" height="480" fill="#E9DCC3"/><rect y="350" width="640" height="130" fill="#B8873A"/><rect y="350" width="640" height="12" fill="#9A6E2C"/>'
    g += '<g transform="rotate(-7 320 250)"><rect x="150" y="70" width="330" height="330" rx="14" fill="#2E5E8C"/><path d="M150,96 L150,62 Q150,50 162,50 L270,50 L296,84 L480,84 L480,120 L150,120 Z" fill="#24496E"/></g>'
    g += '<g transform="rotate(5 330 240)"><rect x="196" y="62" width="266" height="330" rx="6" fill="#FFFFFF"/><rect x="376" y="84" width="64" height="78" rx="4" fill="#BFDDEB"/><circle cx="408" cy="112" r="15" fill="#E3B58C"/><path d="M384,162 Q384,132 408,132 Q432,132 432,162 Z" fill="#2F5D8A"/><path d="M393,110 Q393,92 408,92 Q423,92 423,110 Q416,102 408,102 Q400,102 393,110 Z" fill="#2A2320"/>'
    g += words(220, 92, 136, 4) + words(220, 190, 218, 7) + f'<circle cx="262" cy="346" r="30" fill="none" stroke="{RED}" stroke-width="5"/><circle cx="262" cy="346" r="20" fill="none" stroke="{RED}" stroke-width="3"/><path d="M360,350 q14,-24 24,0 t24,-4 t26,2" stroke="#2F4F8A" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
    return svg(g)


def cert(word, stamp=True):
    """A framed certificate with one word on it."""
    g = '<rect width="640" height="480" fill="#EFE6D4"/><rect x="76" y="66" width="488" height="348" rx="10" fill="#8E5A32"/><rect x="92" y="82" width="456" height="316" fill="#FFFDF6"/>' + f'<rect x="106" y="96" width="428" height="288" fill="none" stroke="{GOLD}" stroke-width="5"/><rect x="116" y="106" width="408" height="268" fill="none" stroke="{GOLD}" stroke-width="2"/>'
    g += T_(320, 206, word, 62, "#1E1A17") + words(210, 244, 220, 3, gap=24)
    if stamp:
        g += f'<path d="M424,330 L408,396 L434,380 L452,402 L456,334 Z" fill="#A8262F"/><circle cx="440" cy="318" r="38" fill="{GOLD}"/><circle cx="440" cy="318" r="27" fill="#E8C266"/>' + star(440, 318, 18, "#FFFDF6")
    return svg(g)


def star(x, y, r, c):
    p = " ".join(f"{x + (r if i % 2 == 0 else r * .42) * math.sin(math.pi * i / 5):.1f},{y - (r if i % 2 == 0 else r * .42) * math.cos(math.pi * i / 5):.1f}" for i in range(10))
    return f'<polygon points="{p}" fill="{c}"/>'


def listen():
    """The son shows his certificate to his parents."""
    g = room("living") + person("father5", 112, 500, 0.96, "stand", 1, turn=1) + person("mother5", 300, 500, 0.92, "stand", 1, turn=1) + person("bashir5", 506, 500, 0.96, "carry", -1, turn=-1)
    return svg(g + sheet(506, 385))


def sheet(x, y):
    """The certificate a person holds in front of the chest."""
    return f'<g transform="translate({x},{y})"><rect x="-44" y="-32" width="88" height="62" rx="4" fill="#FFFDF6" stroke="{GOLD}" stroke-width="4"/>' + words(-28, -18, 56, 3, gap=13) + f'<circle cx="24" cy="18" r="8" fill="{RED}"/></g>'


def past():
    """An open-air class: a teacher and pupils with writing boards beside a tent."""
    g = sky("#BFE0F2", "#F8EBCF") + sun(560, 74, 34, False) + '<path d="M0,300 Q180,262 360,292 T640,280 L640,480 L0,480 Z" fill="#E2C48C"/>' + palm(590, 316, 0.62) + palm(520, 304, 0.46)
    g += '<path d="M-20,316 L70,130 L250,130 L330,316 Z" fill="#3A3230"/>' + "".join(f'<path d="M{a},316 L{b},130 L{b + 12},130 L{a + 20},316 Z" fill="#EFE3CB"/>' for a, b in ((50, 104), (150, 156), (244, 208))) + '<path d="M70,130 L70,96 M250,130 L250,96" stroke="#7A5534" stroke-width="8" stroke-linecap="round"/>'
    g += '<path d="M40,392 L600,392 L640,480 L0,480 Z" fill="#A8413A"/><path d="M34,408 L606,408 M24,440 L616,440" stroke="#E8C266" stroke-width="5" stroke-dasharray="14 10"/>'
    g += person(LONG("sheikh5"), 110, 470, 0.72, "talk", 1, turn=1)
    for who, x, y, s in (("pupil5b", 290, 440, .46), ("pupil5", 390, 440, .46), ("pupil5b", 490, 440, .46), ("pupil5", 340, 482, .5), ("pupil5b", 450, 482, .5), ("pupil5", 560, 482, .5)):
        g += person(LONG(who), x, y, s, "hold", -1)
    return svg(g)


def now():
    """A modern computer class."""
    g = '<rect width="640" height="480" fill="#E6EEF0"/><rect y="330" width="640" height="150" fill="#BFCBCF"/><rect x="180" y="40" width="280" height="128" rx="6" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="6"/>' + T_(320, 122, "الحاسوبُ", 50, "#2E5E8C")
    g += "".join(f'<rect x="{x}" y="50" width="90" height="120" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="6"/>' for x in (40, 510))
    for y, s, xs in ((300, .62, (110, 320, 530)), (440, 1.0, (150, 490))):
        g += f'<rect x="0" y="{y}" width="640" height="{18 * s:.0f}" fill="#C98A3B"/><rect x="0" y="{y + 18 * s:.0f}" width="640" height="{26 * s:.0f}" fill="#A8702C"/>'
        for x in xs:
            g += f'<g transform="translate({x},{y}) scale({s})"><path d="M-22,0 L-12,-34 L12,-34 L22,0 Z" fill="#6B6B6B"/><rect x="-92" y="-146" width="184" height="116" rx="8" fill="#23272D"/><rect x="-82" y="-136" width="164" height="96" rx="3" fill="#4E9AC7"/><rect x="-70" y="-124" width="64" height="50" rx="3" fill="#FFFFFF" opacity=".85"/><rect x="4" y="-124" width="66" height="9" rx="4" fill="#FFFFFF" opacity=".85"/><rect x="4" y="-106" width="48" height="9" rx="4" fill="#FFFFFF" opacity=".85"/><rect x="4" y="-88" width="60" height="9" rx="4" fill="#FFFFFF" opacity=".85"/><rect x="-64" y="-6" width="128" height="12" rx="4" fill="#E9EDEF"/></g>'
    return svg(g)


def camel_at(x, y, s=1.0, f="#C99A5B", d="#A87A40"):
    """A dromedary walking to the left, with a saddle blanket; (x, y) is the ground under the middle of it."""
    leg = lambda a, b, c: f'<path d="M{a},-150 Q{a + 6},-90 {b},-72 L{b},-8" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/><ellipse cx="{b - 5}" cy="-5" rx="19" ry="9" fill="#7E5A2E"/>'
    g = leg(-72, -92, d) + leg(92, 112, d) + leg(-50, -44, f) + leg(70, 66, f)
    g += f'<path d="M120,-196 Q140,-168 132,-122" stroke="{d}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-104,-196 Q-96,-244 -50,-240 Q-30,-300 10,-304 Q52,-300 66,-240 Q122,-236 124,-186 Q122,-132 66,-124 L-46,-124 Q-100,-132 -104,-196 Z" fill="{f}"/>'
    g += f'<path d="M-66,-222 Q-104,-160 -142,-178 Q-168,-196 -166,-262 L-164,-300 L-130,-300 L-132,-246 Q-130,-214 -116,-222 Q-96,-236 -80,-240 Z" fill="{f}"/>'
    g += f'<path d="M-136,-326 Q-122,-334 -120,-316 L-128,-300 Z" fill="{d}"/><path d="M-126,-292 Q-124,-326 -158,-328 Q-186,-326 -206,-306 Q-222,-300 -218,-284 Q-210,-272 -184,-276 Q-160,-272 -146,-280 Z" fill="{f}"/><circle cx="-166" cy="-309" r="5" fill="#2A2320"/><path d="M-216,-288 Q-202,-284 -190,-288" stroke="{d}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-46,-244 Q-26,-304 10,-306 Q50,-302 64,-244 L78,-168 Q10,-146 -58,-168 Z" fill="#B8372E"/><path d="M-56,-184 Q10,-162 76,-184" stroke="{GOLD}" stroke-width="9" fill="none"/>'
    g += "".join(f'<path d="M{a},-166 l0,20" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>' for a in range(-44, 78, 18))
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def camel():
    g = sky("#F2C98A", "#FBEBD0") + sun(120, 100, 44, False) + '<path d="M0,320 Q140,220 300,290 T640,250 L640,480 L0,480 Z" fill="#E2B56E"/><path d="M0,400 Q200,340 420,384 T640,370 L640,480 L0,480 Z" fill="#D9A458"/>' + camel_at(500, 296, 0.3, "#B98A4C", "#98702F")
    return svg(g + '<ellipse cx="330" cy="446" rx="170" ry="13" fill="#B98440"/>' + camel_at(340, 446, 1.12))


def net():
    """A student learns at home through the internet."""
    g = room("living") + person("ahmad5", 178, 480, 0.94, "stand", 1, turn=1) + '<rect x="0" y="394" width="640" height="24" rx="4" fill="#C98A3B"/><rect x="0" y="418" width="640" height="62" fill="#A8702C"/>'
    g += laptop(440, 356, 0.94)
    return svg(g + '<g transform="translate(440,276)"><circle r="46" fill="#2E7FB8"/><path d="M-46,0 L46,0 M0,-46 L0,46 M-40,-23 L40,-23 M-40,23 L40,23" stroke="#FFFFFF" stroke-width="4"/><ellipse rx="22" ry="46" fill="none" stroke="#FFFFFF" stroke-width="4"/><circle r="46" fill="none" stroke="#FFFFFF" stroke-width="5"/></g>')


def d2():
    """Two women with books in a library."""
    from study import shelves
    return svg(shelves() + person("fatima5", 166, 500, 1.0, "talk", 1, turn=1) + person("aisha5", 474, 500, 1.0, "hold", -1, turn=-1))


def astrolabe():
    """A brass astrolabe hanging by its ring."""
    b, d, l = "#C9973A", "#8E6420", "#EBCB7A"
    g = f'<rect width="640" height="480" fill="#23364A"/>' + "".join(f'<circle cx="{(i * 97) % 640}" cy="{(i * 61) % 470 + 6}" r="{1.6 + i % 3}" fill="#F3EBD8" opacity=".7"/>' for i in range(44))
    g += f'<circle cx="320" cy="36" r="22" fill="none" stroke="{b}" stroke-width="8"/><path d="M284,96 Q290,58 320,56 Q350,58 356,96 Z" fill="{b}"/><circle cx="320" cy="78" r="9" fill="#23364A"/><circle cx="320" cy="274" r="188" fill="{d}"/><circle cx="320" cy="274" r="180" fill="{b}"/><circle cx="320" cy="274" r="148" fill="#E3BC62"/>'
    for i in range(72):
        a = math.radians(i * 5); r = 154 if i % 6 == 0 else 164
        g += f'<path d="M{320 + r * math.cos(a):.1f},{274 + r * math.sin(a):.1f} L{320 + 175 * math.cos(a):.1f},{274 + 175 * math.sin(a):.1f}" stroke="{d}" stroke-width="{4 if i % 6 == 0 else 2}"/>'
    g += "".join(f'<circle cx="320" cy="{274 + o}" r="{r}" fill="none" stroke="{d}" stroke-width="2.5" opacity=".65"/>' for r, o in ((50, 0), (84, 0), (118, 0), (62, -40), (40, -70)))
    g += f'<circle cx="320" cy="240" r="92" fill="none" stroke="{d}" stroke-width="13"/><circle cx="320" cy="240" r="92" fill="none" stroke="{l}" stroke-width="6"/><path d="M174,274 L466,274" stroke="{d}" stroke-width="10"/>'
    for a, r in ((20, 128), (75, 112), (130, 130), (200, 118), (250, 136), (310, 126), (345, 100)):
        x, y = 320 + r * math.cos(math.radians(a)), 274 + r * math.sin(math.radians(a))
        g += f'<path d="M{x - 18:.0f},{y + 12:.0f} Q{x - 6:.0f},{y + 8:.0f} {x + 6:.0f},{y - 22:.0f} Q{x + 10:.0f},{y + 6:.0f} {x + 18:.0f},{y + 12:.0f} Z" fill="{d}"/>'
    return svg(g + f'<g transform="rotate(-34 320 274)"><path d="M146,274 L166,264 L474,264 L494,274 L474,284 L166,284 Z" fill="{l}" stroke="{d}" stroke-width="3"/><rect x="180" y="250" width="12" height="48" rx="3" fill="{d}"/><rect x="448" y="250" width="12" height="48" rx="3" fill="{d}"/></g><circle cx="320" cy="274" r="14" fill="{d}"/><circle cx="320" cy="274" r="7" fill="{l}"/>')


def pattern():
    """A carved arch over star tiles."""
    st = "#E8D3A4"
    tile = lambda x, y: (f'<g transform="translate({x},{y})"><rect x="-23" y="-23" width="46" height="46" fill="#2E7D9A"/><rect x="-23" y="-23" width="46" height="46" fill="#2E7D9A" transform="rotate(45)"/><rect x="-14" y="-14" width="28" height="28" fill="#F3EBD8"/>'
                         f'<rect x="-14" y="-14" width="28" height="28" fill="#F3EBD8" transform="rotate(45)"/><circle r="8" fill="{GOLD}"/></g>')
    g = '<defs><clipPath id="arch5"><path d="M150,480 L150,250 Q150,120 320,50 Q490,120 490,250 L490,480 Z"/></clipPath></defs>'
    g += f'<rect width="640" height="480" fill="{st}"/>' + "".join(f'<g transform="translate({x},{y})"><path d="M0,-17 L17,0 L0,17 L-17,0 Z" fill="#CDB47E"/><circle r="5" fill="{st}"/></g>' for i, y in enumerate(range(20, 490, 37)) for x in range(20 + (i % 2) * 20, 650, 40))
    g += '<g clip-path="url(#arch5)"><rect width="640" height="480" fill="#1F5B73"/>' + "".join(tile(x, y) for x in range(156, 500, 66) for y in range(18, 500, 66)) + "".join(f'<path d="M{x},{y - 11} L{x + 11},{y} L{x},{y + 11} L{x - 11},{y} Z" fill="{GOLD}"/>' for x in range(189, 480, 66) for y in range(51, 480, 66)) + "</g>"
    return svg(g + f'<path d="M150,480 L150,250 Q150,120 320,50 Q490,120 490,250 L490,480" fill="none" stroke="#8E7442" stroke-width="34"/><path d="M150,480 L150,250 Q150,120 320,50 Q490,120 490,250 L490,480" fill="none" stroke="#F3E4BE" stroke-width="20"/><path d="M150,480 L150,250 Q150,120 320,50 Q490,120 490,250 L490,480" fill="none" stroke="{GOLD}" stroke-width="8" stroke-dasharray="4 14" stroke-linecap="round"/>')


def stages():
    """The four stages as steps: a child, a boy, a youth, a graduate."""
    g = sky("#CFE6F2", "#F7EFE0") + cloud(120, 80, 0.8)
    for i, (c, d, t, who, s) in enumerate((("#E8B92E", "#C99A1C", "اِبْتِدائِيّ", "small5", .36), ("#5F9B45", "#477A32", "مُتَوَسِّط", "bashir5", .42), ("#2E7FB8", "#215F8C", "ثانَوِيّ", "ahmad5", .48), ("#B8372E", "#8E2820", "جامِعِيّ", "grad5", .52))):
        x, y = 20 + i * 152, 400 - i * 46
        g += person(LONG(who), x + 74, y, s, "stand", 1) + f'<rect x="{x}" y="{y}" width="150" height="{480 - y}" fill="{c}"/><rect x="{x}" y="{y}" width="150" height="12" fill="{d}"/>' + T_(x + 75, y + 56, t, 31, "#FFFFFF" if i else "#1E1A17")
    return svg(g)


def grad():
    """A graduate with his degree in front of the university."""
    return svg(college("الجامِعَةُ") + person("grad5", 320, 520, 1.06, "carry", 1) + sheet(320, 404))


def arabic():
    """An open book with Arabic letters rising from it."""
    g = '<rect width="640" height="480" fill="#F6E7C8"/><circle cx="320" cy="210" r="190" fill="#FBF3E0"/>'
    for x, y, t, s, c in ((160, 190, "ع", 92, "#2E7D6B"), (250, 120, "ر", 84, "#B8372E"), (338, 196, "ض", 118, "#1E1A17"), (440, 122, "ب", 86, "#2E5E8C"), (500, 214, "ي", 90, "#C98A2E")):
        g += T_(x, y, t, s, c)
    return svg(g + open_book(320, 380, 1.5))


M = {
    'u5_d1': d1(), 'u5_papers': papers(), 'u5_college': svg(college("كُلِّيَّةُ الهَنْدَسَةِ")), 'u5_grade': cert("مُمْتازٌ"), 'u5_listen': listen(), 'u5_now': now(), 'u5_past': past(), 'u5_camel': camel(), 'u5_net': net(), 'u5_cert': cert("شَهادَةٌ"),
    'u5_d2': d2(), 'u5_pattern': pattern(), 'u5_astrolabe': astrolabe(), 'u5_stages': stages(), 'u5_grad': grad(), 'u5_arabic': arabic(),
}
