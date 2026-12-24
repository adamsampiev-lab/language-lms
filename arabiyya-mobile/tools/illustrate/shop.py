"""Shopping scenes for Unit 9: money notes, colour swatches, clothes, stationery, groceries, shop counters, market."""
import sys; sys.path.insert(0, '.')
from work import *  # noqa
from work import t as T_
from art import CAST, person, svg, bubble, GOLD, GOLD2
from home import WALL, PAVE
from kit import card, floor
from food import tomato as _tomato, plate, fish, chicken, meat, rice, bread, salad, fruit_basket, tea, coffee, glass

CAST.update({
    "seller": dict(g="m", skin="t", top="polo", cloth="#2E5E8C", hair="black", beard="short"),
    "grocer": dict(g="m", skin="m", top="coat", cloth="#F3EBD8", hair="black", beard="full"),
    "tailor": dict(g="m", skin="l", top="jacket", cloth="#3A3F4A", inner="#FFFFFF", hair="grey", beard="short"),
    "malik": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
    "rashid": dict(g="m", skin="t", top="shirt", cloth="#8DA67A", hair="black", beard="none"),
    "shopper_f": dict(g="f", skin="m", top="abaya", cloth="#2A2620", hijab="#7B2D3B"),
})

COL = {"black": "#1E1A17", "white": "#FFFFFF", "red": "#C8323C", "green": "#2E8B57", "blue": "#2E5E8C", "yellow": "#E8B92E"}
AR_DIG = "٠١٢٣٤٥٦٧٨٩"


def ad(n):
    return "".join(AR_DIG[int(c)] for c in str(n))


def _edge(c):
    return "#B9B2A4" if c == "#FFFFFF" else "#00000040"


# ---------------------------------------------------------------- money
NOTE_C = {10: "#C98B4A", 20: "#4F8F5E", 50: "#7B5EA7", 1: "#5A8FB8"}


def note(v, x, y, s=1.0, r=0, cur="رِيال"):
    c = NOTE_C.get(v, "#5A8FB8")
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})">'
            f'<rect x="-150" y="-72" width="300" height="144" rx="10" fill="{c}" stroke="#00000030" stroke-width="3"/>'
            f'<rect x="-136" y="-58" width="272" height="116" rx="6" fill="none" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="3"/>'
            f'<circle cx="-70" cy="0" r="40" fill="#FFFFFF" opacity=".25"/><path d="M-96,18 L-96,-6 Q-70,-40 -44,-6 L-44,18 Z" fill="#FFFFFF" opacity=".5"/>'
            + T_(70, 8, ad(v), 56, "#FFFFFF") + T_(70, 48, cur, 22, "#FFFFFF")
            + T_(-120, -36, ad(v), 22, "#FFFFFF") + '</g>')


def money(total):
    parts = {30: [20, 10], 40: [20, 20], 50: [50], 60: [50, 10], 70: [50, 20], 80: [50, 20, 10]}[total]
    out = [card("#EFE6D4")]
    n = len(parts)
    for i, v in enumerate(parts):
        out.append(note(v, 320 + (i - (n - 1) / 2) * 70, 230 + (i - (n - 1) / 2) * 34, 1.05, -8 + i * 8))
    out.append(f'<rect x="200" y="390" width="240" height="60" rx="30" fill="#1E1A17"/>' + T_(320, 432, ad(total) + " رِيالًا", 32, GOLD2))
    return svg("".join(out))


def coin(x, y, r=46, txt="١"):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#C9A15B" stroke="#8C6A2E" stroke-width="5"/><circle cx="{x}" cy="{y}" r="{r-12}" fill="none" stroke="#F3D27A" stroke-width="3"/>'
            + T_(x, y + 12, txt, r * 0.7, "#5A4318"))


def riyal():
    return svg(card() + note(1, 300, 220, 1.2, -6) + coin(490, 340) + coin(430, 380, 36))


def dinar():
    return svg(card("#E6EEF0") + note(10, 300, 220, 1.2, 6, "دينار") + coin(150, 360, 44, "د"))


def tens_card(n):
    """Big number with n/10 rows of ten dots."""
    rows = n // 10
    out = [card("#F3EBD8"), T_(320, 170, ad(n), 110, "#1E1A17")]
    top = 230 + (5 - min(rows, 8)) * 14
    for r in range(rows):
        y = top + r * 30
        for k in range(10):
            out.append(f'<circle cx="{185 + k * 30}" cy="{y}" r="11" fill="{GOLD if r % 2 == 0 else "#2E5E8C"}"/>')
    return svg("".join(out))


# ---------------------------------------------------------------- colours and things
def swatch(name):
    c = COL[name]
    g = card("#EFE6D4")
    g += f'<rect x="170" y="90" width="300" height="300" rx="40" fill="{c}" stroke="{_edge(c)}" stroke-width="4"/>'
    g += f'<path d="M190,130 Q200,105 230,104 L300,104" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="10" fill="none" stroke-linecap="round"/>'
    # brush leaving a stroke of the same colour
    g += (f'<g transform="translate(470,360) rotate(-35)"><rect x="-12" y="-150" width="24" height="110" rx="10" fill="#8E5A32"/>'
          f'<rect x="-18" y="-44" width="36" height="26" fill="#B9C2CA"/><path d="M-20,-18 L20,-18 L14,30 Q0,40 -14,30 Z" fill="{c}" stroke="{_edge(c)}" stroke-width="3"/></g>')
    return svg(g)


def shirt(x=320, y=250, s=1.0, c="#FFFFFF", short=False):
    sl = ('M-110,-120 L-170,-40 L-130,-10 L-100,-50' if short else 'M-110,-120 L-190,120 L-140,140 L-100,-40')
    sr = ('M110,-120 L170,-40 L130,-10 L100,-50' if short else 'M110,-120 L190,120 L140,140 L100,-40')
    e = _edge(c)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="{sl} Z" fill="{c}" stroke="{e}" stroke-width="4"/><path d="{sr} Z" fill="{c}" stroke="{e}" stroke-width="4"/>'
            f'<path d="M-110,-120 L-40,-140 L40,-140 L110,-120 L100,170 L-100,170 Z" fill="{c}" stroke="{e}" stroke-width="4"/>'
            f'<path d="M-40,-140 L0,-100 L40,-140 L30,-150 L0,-120 L-30,-150 Z" fill="{c}" stroke="{e}" stroke-width="4"/>'
            '<line x1="0" y1="-100" x2="0" y2="170" stroke="#00000030" stroke-width="3"/>'
            + "".join(f'<circle cx="10" cy="{yy}" r="6" fill="#00000040"/>' for yy in (-70, -20, 30, 80, 130))
            + f'<rect x="-80" y="-80" width="50" height="40" rx="4" fill="none" stroke="#00000030" stroke-width="3"/></g>')


def thobe(x=320, y=250, s=1.0, c="#FFFFFF"):
    e = _edge(c)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-80,-180 L-170,-20 L-130,0 L-70,-90 Z M80,-180 L170,-20 L130,0 L70,-90 Z" fill="{c}" stroke="{e}" stroke-width="4"/>'
            f'<path d="M-80,-180 L-30,-196 L30,-196 L80,-180 L96,200 L-96,200 Z" fill="{c}" stroke="{e}" stroke-width="4"/>'
            f'<path d="M-30,-196 Q0,-170 30,-196" fill="none" stroke="{e}" stroke-width="4"/>'
            '<line x1="0" y1="-182" x2="0" y2="-90" stroke="#00000030" stroke-width="3"/>'
            + "".join(f'<circle cx="0" cy="{yy}" r="5" fill="#00000040"/>' for yy in (-160, -130, -100)) + '</g>')


def hanger_row(items, y=110, x0=120, step=100, s=0.42):
    out = [f'<line x1="{x0-60}" y1="{y-30}" x2="{x0 + step*(len(items)-1) + 60}" y2="{y-30}" stroke="#6B6B6B" stroke-width="8"/>']
    for i, (kind, c) in enumerate(items):
        x = x0 + i * step
        out.append(f'<path d="M{x},{y-30} l0,10 M{x-26},{y-2} L{x},{y-20} L{x+26},{y-2}" stroke="#3A3F4A" stroke-width="4" fill="none"/>')
        out.append(thobe(x, y + 80 * s / 0.42, s, c) if kind == "thobe" else shirt(x, y + 60 * s / 0.42, s, c))
    return "".join(out)


def clothes_shop(kind="shirt", sign="قِسْمُ القُمْصانِ", cols=("#FFFFFF", "#E8B92E", "#2E5E8C", "#C8323C", "#1E1A17")):
    out = [WALL, floor("#BFA67E"), '<rect x="0" y="30" width="640" height="50" fill="#1E1A17"/>', T_(320, 66, sign, 28, GOLD2)]
    out.append(hanger_row([(kind, c) for c in cols], y=140, x0=120, step=100, s=0.36 if kind == "thobe" else 0.4))
    return "".join(out)


def coat_c(c, long=True):
    h = 430 if long else 330
    d = "#00000030"
    return svg(card() + f'<path d="M250,110 L390,110 L470,170 L470,{h} L170,{h} L170,170 Z" fill="{c}" stroke="{d}" stroke-width="4"/>'
               + f'<path d="M170,170 L120,380 L160,390 L200,230 Z M470,170 L520,380 L480,390 L440,230 Z" fill="{c}" stroke="{d}" stroke-width="4"/>'
               + f'<path d="M250,110 L320,220 L390,110 L360,100 L320,170 L280,100 Z" fill="#00000025"/>'
               + f'<line x1="320" y1="220" x2="320" y2="{h}" stroke="{d}" stroke-width="4"/>'
               + "".join(f'<circle cx="340" cy="{y}" r="7" fill="#3A2E26"/>' for y in range(250, h - 20, 50)))


def glasses_c(c):
    return svg(card() + (f'<g fill="none" stroke="{c}" stroke-width="16" stroke-linejoin="round">'
                         '<rect x="150" y="210" width="140" height="100" rx="40"/><rect x="350" y="210" width="140" height="100" rx="40"/>'
                         '<path d="M290,240 Q320,220 350,240"/><path d="M150,230 L90,215"/><path d="M490,230 L550,215"/></g>'
                         '<rect x="160" y="220" width="120" height="80" rx="34" fill="#BFDDEB" opacity=".5"/><rect x="360" y="220" width="120" height="80" rx="34" fill="#BFDDEB" opacity=".5"/>'))


def alarm(c="#1E1A17"):
    from daily import clock
    return svg(card() + f'<circle cx="230" cy="110" r="46" fill="{c}"/><circle cx="410" cy="110" r="46" fill="{c}"/>'
               + f'<path d="M230,420 L260,380 M410,420 L380,380" stroke="{c}" stroke-width="16" stroke-linecap="round"/>'
               + f'<circle cx="320" cy="260" r="160" fill="{c}"/>' + clock(320, 260, 136, 7, 0))


def pen(x=320, y=240, s=1.0, c="#2E5E8C", r=-30):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-200" y="-22" width="330" height="44" rx="20" fill="{c}"/>'
            f'<rect x="-170" y="-30" width="120" height="12" rx="6" fill="{GOLD}"/><path d="M130,-22 L200,0 L130,22 Z" fill="#E8E2D2"/><path d="M180,-6 L200,0 L180,6 Z" fill="#1E1A17"/></g>')


def notebook(x=320, y=250, s=1.0, c="#2E8B57", r=-6):
    rings = "".join(f'<circle cx="-118" cy="{yy}" r="9" fill="none" stroke="#6B6B6B" stroke-width="5"/>' for yy in range(-120, 140, 34))
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-120" y="-150" width="250" height="300" rx="12" fill="{c}" stroke="#00000030" stroke-width="3"/>'
            f'<rect x="-60" y="-100" width="150" height="56" rx="6" fill="#FFFFFF" opacity=".9"/>'
            + "".join(f'<line x1="-46" y1="{yy}" x2="76" y2="{yy}" stroke="#C9C2B4" stroke-width="3"/>' for yy in (-84, -66)) + rings + '</g>')


def dictionary(ar=True):
    title = "المُعْجَمُ العَرَبِيُّ" if ar else "مُعْجَم"
    sym = T_(0, 20, "أ – ي", 46, "#FFFFFF") if ar else T_(0, 20, "A – Z", 44, "#FFFFFF")
    g = '<rect width="640" height="480" fill="#F3EBD8"/>' + textbook(320, 250, title, "#7B2D3B" if ar else "#2E5E8C", sym, 1.15)
    return svg(g)


# ---------------------------------------------------------------- groceries
def tomato(x, y, s=1.0):
    """Tomato about 100px across at s=1 (food.tomato is tiny)."""
    return _tomato(x, y, s * 3.2)


def cucumber(x, y, s=1.0, r=-20):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-130" y="-30" width="260" height="60" rx="30" fill="#3E7D3A"/>'
            + "".join(f'<circle cx="{xx}" cy="{(xx % 3 - 1) * 10}" r="3.5" fill="#9CCB7A"/>' for xx in range(-100, 110, 24))
            + '<rect x="-124" y="-18" width="240" height="8" rx="4" fill="#5FA05A" opacity=".7"/></g>')


def onion(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-110 Q-10,-80 -20,-70 Q-100,-40 -90,30 Q-80,90 0,96 Q80,90 90,30 Q100,-40 20,-70 Q10,-80 0,-110 Z" fill="#B86A3C"/>'
            '<path d="M0,-70 Q-50,0 0,92 M0,-70 Q50,0 0,92 M0,-70 Q-90,10 -40,86 M0,-70 Q90,10 40,86" stroke="#8E4A26" stroke-width="3" fill="none"/>'
            '<path d="M-14,96 l-6,14 M0,96 l0,16 M14,96 l6,14" stroke="#E8D9B0" stroke-width="3"/></g>')


def eggs_tray(x=320, y=280, s=1.0):
    out = [f'<g transform="translate({x},{y}) scale({s})"><path d="M-220,-80 L220,-80 L200,100 L-200,100 Z" fill="#CDB48A"/>']
    for r in range(3):
        for k in range(5):
            ex, ey = -160 + k * 80, -40 + r * 56
            out.append(f'<ellipse cx="{ex}" cy="{ey}" rx="32" ry="26" fill="#F7EBD4" stroke="#D7C3A0" stroke-width="2"/><ellipse cx="{ex-10}" cy="{ey-8}" rx="8" ry="5" fill="#FFFFFF"/>')
    out.append('</g>')
    return "".join(out)


def jar(x, y, s, body, lid, text, fill="#FFFFFF"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-150" width="180" height="260" rx="26" fill="{body}"/>'
            f'<rect x="-80" y="-180" width="160" height="44" rx="10" fill="{lid}"/><rect x="-74" y="-60" width="148" height="90" rx="10" fill="{fill}"/>'
            + T_(0, -2, text, 34 if len(text) < 6 else 26, "#1E1A17") + '</g>')


def salt_box():
    return svg(card() + jar(320, 270, 1.15, "#2E5E8C", "#E8E2D2", "مِلْح") + '<g fill="#FFFFFF">' + "".join(f'<circle cx="{x}" cy="{y}" r="5"/>' for x, y in ((470, 380), (490, 395), (455, 400), (510, 380))) + '</g>')


def sugar_bag(x=320, y=270, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-110,-150 L110,-150 L130,150 L-130,150 Z" fill="#FFFFFF" stroke="#C9C2B4" stroke-width="4"/>'
            '<path d="M-110,-150 L-90,-180 L90,-180 L110,-150 Z" fill="#E8E2D2"/><rect x="-90" y="-60" width="180" height="90" rx="10" fill="#2E8BC0"/>'
            + T_(0, 0, "سُكَّر", 40, "#FFFFFF") + '<g fill="#FFFFFF" stroke="#C9C2B4" stroke-width="2">'
            + "".join(f'<rect x="{xx}" y="{yy}" width="22" height="22" rx="3"/>' for xx, yy in ((150, 120), (176, 132), (160, 96))) + '</g></g>')


def coffee_beans(x=320, y=270, s=1.0):
    beans = "".join(f'<g transform="translate({bx},{by}) rotate({rr})"><ellipse rx="18" ry="12" fill="#5A3A22"/><path d="M-14,0 Q0,-6 14,0" stroke="#2E1B0E" stroke-width="3" fill="none"/></g>'
                    for bx, by, rr in ((-150, 150, 20), (-120, 168, -30), (150, 158, 40), (180, 140, -10), (-170, 120, 70), (120, 170, 0)))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-100,-150 L100,-150 L120,150 L-120,150 Z" fill="#8E5A32"/>'
            '<path d="M-100,-150 L-80,-182 L80,-182 L100,-150 Z" fill="#6B4226"/><rect x="-80" y="-60" width="160" height="90" rx="10" fill="#F3EBD8"/>'
            + T_(0, 0, "بُنّ", 44, "#5A3A22") + beans + '</g>')


def crate(x, y, w, fill):
    return (f'<g transform="translate({x},{y})"><rect x="{-w/2}" y="-50" width="{w}" height="70" rx="4" fill="#B8873A"/>'
            f'<rect x="{-w/2}" y="-30" width="{w}" height="6" fill="#8E5A32"/><rect x="{-w/2}" y="-6" width="{w}" height="6" fill="#8E5A32"/>{fill}</g>')


def produce_row(y=330):
    tom = "".join(tomato(xx, -62, 0.32) for xx in (-50, -18, 14, 46))
    cuc = cucumber(0, -60, 0.4, -8) + cucumber(10, -74, 0.4, 6)
    oni = "".join(onion(xx, -70, 0.28) for xx in (-40, 0, 40))
    return crate(130, y, 150, tom) + crate(320, y, 150, cuc) + crate(510, y, 150, oni)


def grocery_bg():
    out = ['<rect width="640" height="480" fill="#F1E6CF"/>', floor("#C9B18A", 420),
           '<path d="M0,0 L640,0 L640,60 Q600,90 560,60 Q520,90 480,60 Q440,90 400,60 Q360,90 320,60 Q280,90 240,60 Q200,90 160,60 Q120,90 80,60 Q40,90 0,60 Z" fill="#2E8B57"/>',
           '<path d="M40,0 L80,0 L80,60 Q60,76 40,66 Z M200,0 L240,0 L240,60 Q220,76 200,66 Z M360,0 L400,0 L400,60 Q380,76 360,66 Z M520,0 L560,0 L560,60 Q540,76 520,66 Z" fill="#FFFFFF" opacity=".85"/>']
    return "".join(out)


# ---------------------------------------------------------------- scenes
def counter_front(y=380, c="#8E5A32"):
    return f'<rect x="0" y="{y}" width="640" height="{480-y}" fill="{c}"/><rect x="0" y="{y}" width="640" height="14" fill="#6B4226"/>'


def bookshop(buyer='student_m'):
    return svg(shelves() + P('seller', 440, 520, 1.0, 'stand', -1, turn=-1) + P(buyer, 170, 520, 1.0, 'talk', 1, turn=1) + counter_front(400)
               + textbook(330, 430, "مُعْجَم", "#7B2D3B", "", 0.28, -4))


def grocery(buyer='shopper_f'):
    return svg(grocery_bg() + P('grocer', 440, 470, 0.95, 'stand', -1, turn=-1) + P(buyer, 170, 520, 1.0, 'talk', 1, turn=1)
               + produce_row(440) )


def shirt_shop(buyer='friend', seller_pose='point'):
    return svg(clothes_shop() + P('tailor', 440, 520, 0.95, seller_pose, -1, turn=-1) + P(buyer, 170, 520, 0.95, 'talk', 1, turn=1))


def market():
    out = [grocery_bg(), '<rect x="20" y="230" width="600" height="20" fill="#8E5A32"/>',
           sugar_bag(80, 190, 0.26), coffee_beans(150, 190, 0.26), jar(220, 196, 0.24, "#2E5E8C", "#E8E2D2", "مِلْح"),
           eggs_tray(320, 200, 0.22), '<path d="M390,214 Q440,150 490,214 Z" fill="#F7F4EC"/>' + T_(440, 210, "أَرُزّ", 22, "#1E1A17"),
           fruit_basket(560, 230, 0.32),
           P('grocer', 470, 470, 0.85, 'stand', -1, turn=-1), P('shopper_f', 170, 500, 0.95, 'talk', 1, turn=1),
           produce_row(460)]
    return svg("".join(out))


def meal(items):
    return svg('<rect width="640" height="480" fill="#EFE6D4"/><rect y="200" width="640" height="280" fill="#FBF8EE"/><rect y="200" width="640" height="10" fill="#E3DCCD"/>' + items)


# ---------------------------------------------------------------- people actions
def says():
    return svg(room('living') + P('rashid', 260, 520, 1.15, 'talk', 1, turn=1) + bubble(340, 120, "السَّلامُ عَلَيْكُمْ", 230, -1))


def take():
    bag = '<path d="M296,402 L372,402 L380,496 L288,496 Z" fill="#E8C266"/><path d="M310,404 Q334,384 358,404" stroke="#8E5A32" stroke-width="6" fill="none"/>'
    return svg(shelves() + P('seller', 510, 520, 1.0, 'stand', -1, turn=-1) + P('student_m', 150, 520, 1.0, 'shake', 1, turn=1) + bag)


def here():
    arrow = f'<path d="M520,300 L520,380" stroke="{GOLD}" stroke-width="14" stroke-linecap="round"/><path d="M490,360 L520,400 L550,360" stroke="{GOLD}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    spot = '<ellipse cx="520" cy="440" rx="70" ry="18" fill="#C8323C" opacity=".35"/>'
    return svg(WALL + floor("#BFA67E") + spot + P('tailor', 280, 520, 1.1, 'point', 1, turn=1) + arrow)


def buys():
    return svg(shelves() + counter_front(400) + P('seller', 450, 520, 1.0, 'stand', -1, turn=-1) + P('rashid', 160, 520, 1.0, 'shake', 1, turn=1)
               + note(20, 352, 376, 0.35, -10))


def buyer():
    bag = '<path d="M330,380 L420,380 L430,470 L320,470 Z" fill="#E8C266"/><path d="M350,380 Q375,340 400,380" stroke="#8E5A32" stroke-width="6" fill="none"/>'
    return svg(grocery_bg() + floor("#C9B18A", 420) + P('rashid', 300, 560, 1.2, 'stand', 1, turn=1) + bag)


def section():
    return svg(clothes_shop() + '<rect y="400" width="640" height="80" fill="#BFA67E"/>')
