"""Travel for Unit 13: airline counter, passport control, lost bag, tickets, visas, hotel, compass points, flags, nationalities."""
import re
import sys; sys.path.insert(0, '.')
from hobby import *  # noqa
from hobby import naskh, INK
from places import flagx, AR, T_, _dk, passport, city_skyline
from art import CAST, person, svg, GOLD, GOLD2, BLACK, _star
from kit import card, floor, mosque
from home import house
from daily import car
from food import apple, orange, banana, grapes
from shop import market, shirt, COL
from pray import kaaba_scene, plane

CAST.update({
    "clerk": dict(g="m", skin="l", top="jacket", cloth="#2F3B4C", inner="#FFFFFF", hair="brown", beard="none"),
    "traveller13": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="short"),
    "kashmiri": dict(g="m", skin="m", top="kameez", cloth="#E8E2D2", hair="black", beard="full"),
    "officer": dict(g="m", skin="t", top="jacket", cloth="#1F2E4A", inner="#BFDDEB", hair="black", beard="short", head="police"),
    "bangla": dict(g="m", skin="t", top="shirt", cloth="#D9C8A0", hair="black", beard="none", bag=True),
    "anti": dict(g="f", skin="m", top="dress", cloth="#2E7D6B", hijab="#F3EBD8"),
    "huwa": dict(g="m", skin="d", top="kameez", cloth="#2E5E8C", hair="black", beard="short"),
    "hiya": dict(g="f", skin="l", top="dress", cloth="#7B2D3B", hijab="#2F3B4C"),
    "salih13": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="full"),
    "saliha13": dict(g="f", skin="m", top="abaya", cloth="#2A2A2E", hijab="#E8C266"),
    "ahmad13": dict(g="m", skin="l", top="shirt", cloth="#FFFFFF", hair="black", beard="none"),
    "jamil13": dict(g="m", skin="d", top="thobe", cloth="#FFFFFF", hair="black", beard="short"),
    "wife13": dict(g="f", skin="d", top="abaya", cloth="#3A2F4A", hijab="#7B2D3B"),
    "son13": dict(g="m", skin="m", top="shirt", cloth="#2E5E8C", hair="black", beard="none"),
    "girl13": dict(g="f", skin="m", top="dress", cloth="#C8323C", hijab="#FFFFFF"),
    "muhammad13": dict(g="m", skin="m", top="jacket", cloth="#4A3020", inner="#FFFFFF", hair="black", beard="short"),
})
P = person

# ---------------------------------------------------------------- flags
AR.update({"bangladesh": "بَنْغَلاديش", "indonesia": "إِنْدونيسْيا", "malaysia": "ماليزْيا", "mauritania": "موريتانْيا", "chad": "تَشاد",
           "nigeria": "نَيْجيرْيا", "qatar": "قَطَر", "oman": "عُمان", "tunisia": "تونِس", "sudan": "السّودان", "kashmir": "كَشْمير"})


def flag2(c, x, y, w):
    h = w * 2 / 3
    if c not in ("bangladesh", "indonesia", "malaysia", "mauritania", "chad", "nigeria", "qatar", "oman", "tunisia", "sudan"):
        return flagx(c, x, y, w)
    cid = f"f2{c}{int(x)}{int(y)}"
    g = [f'<g transform="translate({x},{y})"><clipPath id="{cid}"><rect width="{w}" height="{h}" rx="{w*0.05}"/></clipPath><g clip-path="url(#{cid})">']
    v3 = lambda cols: "".join(f'<rect x="{w*i/3}" width="{w/3+1}" height="{h}" fill="{c_}"/>' for i, c_ in enumerate(cols))
    if c == "bangladesh":
        g.append(f'<rect width="{w}" height="{h}" fill="#006A4E"/><circle cx="{w*0.45}" cy="{h/2}" r="{h*0.3}" fill="#F42A41"/>')
    elif c == "indonesia":
        g.append(f'<rect width="{w}" height="{h/2}" fill="#CE1126"/><rect y="{h/2}" width="{w}" height="{h/2}" fill="#FFFFFF"/>')
    elif c == "malaysia":
        g.append("".join(f'<rect y="{h*i/14}" width="{w}" height="{h/14+0.5}" fill="{"#CC0001" if i % 2 == 0 else "#FFFFFF"}"/>' for i in range(14)))
        g.append(f'<rect width="{w/2}" height="{h*8/14}" fill="#010066"/><circle cx="{w*0.2}" cy="{h*0.29}" r="{h*0.2}" fill="#FFCC00"/><circle cx="{w*0.24}" cy="{h*0.29}" r="{h*0.17}" fill="#010066"/>'
                 + _star(w * 0.37, h * 0.29, h * 0.12, "#FFCC00"))
    elif c == "mauritania":
        g.append(f'<rect width="{w}" height="{h}" fill="#00A95C"/><rect width="{w}" height="{h*0.15}" fill="#D01C1F"/><rect y="{h*0.85}" width="{w}" height="{h*0.15}" fill="#D01C1F"/>'
                 f'<path d="M{w*0.32},{h*0.42} A{w*0.18},{w*0.18} 0 0 0 {w*0.68},{h*0.42} A{w*0.2},{w*0.14} 0 0 1 {w*0.32},{h*0.42} Z" fill="#FFD700"/>' + _star(w / 2, h * 0.36, h * 0.1, "#FFD700"))
    elif c == "chad":
        g.append(v3(["#002664", "#FECB00", "#C60C30"]))
    elif c == "nigeria":
        g.append(v3(["#008751", "#FFFFFF", "#008751"]))
    elif c == "qatar":
        pts = " ".join(f"{w*0.3 + (w*0.08 if i % 2 else 0)},{h*i/18}" for i in range(19))
        g.append(f'<rect width="{w}" height="{h}" fill="#8A1538"/><polygon points="0,0 {pts} 0,{h}" fill="#FFFFFF"/>')
    elif c == "oman":
        g.append(f'<rect width="{w}" height="{h/3}" fill="#FFFFFF"/><rect y="{h/3}" width="{w}" height="{h/3}" fill="#DB161B"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#008000"/>'
                 f'<rect width="{w*0.27}" height="{h}" fill="#DB161B"/><circle cx="{w*0.12}" cy="{h*0.18}" r="{h*0.09}" fill="#FFFFFF"/>')
    elif c == "tunisia":
        g.append(f'<rect width="{w}" height="{h}" fill="#E70013"/><circle cx="{w/2}" cy="{h/2}" r="{h*0.3}" fill="#FFFFFF"/><circle cx="{w*0.52}" cy="{h/2}" r="{h*0.19}" fill="#E70013"/>'
                 f'<circle cx="{w*0.56}" cy="{h/2}" r="{h*0.155}" fill="#FFFFFF"/>' + _star(w * 0.56, h / 2, h * 0.1, "#E70013"))
    elif c == "sudan":
        g.append(f'<rect width="{w}" height="{h/3}" fill="#D21034"/><rect y="{h/3}" width="{w}" height="{h/3}" fill="#FFFFFF"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#000000"/>'
                 f'<polygon points="0,0 {w*0.38},{h/2} 0,{h}" fill="#007229"/>')
    g.append(f'</g><rect width="{w}" height="{h}" rx="{w*0.05}" fill="none" stroke="#1E1A17" stroke-opacity=".25" stroke-width="2"/></g>')
    return "".join(g)


def country2(c):
    """Flag on a pole in a landscape (like places.country_card), for the new countries too."""
    if c == "kashmir":
        g = sky("#BFE0F2", "#EAF4FA") + '<path d="M0,300 L120,140 L200,230 L300,90 L420,250 L500,160 L640,300 L640,480 L0,480 Z" fill="#8C9AA8"/>'
        g += '<path d="M260,140 L300,90 L340,140 L320,130 L300,145 L280,132 Z M470,200 L500,160 L530,200 L510,192 Z" fill="#FFFFFF"/>'
        g += '<rect y="300" width="640" height="180" fill="#7FA85A"/><ellipse cx="320" cy="380" rx="230" ry="44" fill="#6FB2D9"/>'
        g += '<path d="M200,372 L260,372 L250,388 L210,388 Z" fill="#8C5A3C"/><path d="M228,372 L228,330 L250,364 Z" fill="#F3EBD8"/>'
        g += pine(80, 330, 0.7) + pine(570, 330, 0.6)
        return svg(g + label(AR[c], 320, 450))
    land = {"bangladesh": "#9FC97A", "indonesia": "#8FC27A", "malaysia": "#8FC27A", "nigeria": "#A9C97A", "chad": "#E3C48B", "mauritania": "#EBCB90",
            "qatar": "#E9D3A0", "oman": "#DFC49A", "tunisia": "#D9C8A0", "sudan": "#E3C48B", "saudi": "#E9D3A0", "libya": "#E3C48B", "iraq": "#D9C8A0"}.get(c, "#D9C8A0")
    g = sky("#BFE0F2", "#EAF4FA") + f'<path d="M0,330 Q160,300 320,330 T640,320 L640,480 L0,480 Z" fill="{land}"/>'
    if c in ("bangladesh", "indonesia", "malaysia", "nigeria"):
        g += leafy_tree(90, 360, 0.6, "#5F8C40", "#7FA85A") + palm(560, 350, 0.6)
    else:
        g += palm(90, 360, 0.7) + palm(560, 350, 0.6)
    g += '<rect x="226" y="70" width="10" height="300" rx="5" fill="#6E6258"/><circle cx="231" cy="66" r="10" fill="' + GOLD + '"/>'
    g += flag2(c, 236, 80, 210)
    return svg(g + label(AR[c], 320, 440))


# ---------------------------------------------------------------- objects
def bag(x, y, s=1.0, col="#C8323C", open_=False, inside=""):
    """Upright hard suitcase, bottom centre (x, y)."""
    d = _dk(col)
    if open_:
        return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-170,-40 L170,-40 L150,-230 L-150,-230 Z" fill="{d}"/><path d="M-150,-222 L150,-222 L162,-50 L-162,-50 Z" fill="#E8E2D2"/>'
                f'<rect x="-180" y="-50" width="360" height="60" rx="16" fill="{col}"/><rect x="-170" y="-46" width="340" height="12" fill="{d}"/>{inside}</g>')
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-250 L-30,-290 L30,-290 L30,-250" stroke="#2A2620" stroke-width="10" fill="none" stroke-linejoin="round"/>'
            f'<rect x="-100" y="-255" width="200" height="245" rx="26" fill="{col}"/>'
            + "".join(f'<line x1="{xx}" y1="-240" x2="{xx}" y2="-24" stroke="{d}" stroke-width="7" stroke-linecap="round"/>' for xx in (-50, 0, 50))
            + f'<rect x="-100" y="-160" width="200" height="10" fill="{d}" opacity=".5"/><circle cx="-60" cy="2" r="12" fill="#2A2620"/><circle cx="60" cy="2" r="12" fill="#2A2620"/></g>')


def ticket(x, y, s=1.0, r=0, col="#2E7D6B", n="٧٧٧"):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-200" y="-90" width="400" height="180" rx="16" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="3"/>'
            f'<rect x="-200" y="-90" width="400" height="48" rx="16" fill="{col}"/><rect x="-200" y="-60" width="400" height="18" fill="{col}"/>'
            f'<line x1="90" y1="-40" x2="90" y2="90" stroke="#C9BFA8" stroke-width="3" stroke-dasharray="8 8"/>'
            + T_(-50, -52, "تَذْكِرَةُ سَفَرٍ", 28, "#FFFFFF")
            + f'<g transform="translate(-60,20) scale(.18)">{_plane_icon("#9AA3AD")}</g>'
            + T_(-120, 60, n, 30, INK) + T_(20, 60, "جُدَّة", 26, INK)
            + "".join(f'<rect x="{110 + i*9}" y="-24" width="{3 if i % 3 else 6}" height="90" fill="#2A2620"/>' for i in range(9)) + '</g>')


def _plane_icon(c=INK):
    return f'<path d="M-200,0 L200,-20 Q240,0 200,20 Z M-20,-10 L60,-160 L100,-160 L60,-10 Z M-20,10 L60,160 L100,160 L60,10 Z M-180,-6 L-220,-80 L-180,-80 L-140,-6 Z" fill="{c}"/>'


def tail(x, y, s, c):
    """Aircraft tail fin painted with a country's colours (not a real airline livery)."""
    cid = f"tl{c}{int(x)}"
    return (f'<g transform="translate({x},{y}) scale({s})"><clipPath id="{cid}"><path d="M-160,120 L60,-180 L170,-180 L80,120 Z"/></clipPath>'
            f'<g clip-path="url(#{cid})">{flag2(c, -170, -190, 470)}</g><path d="M-160,120 L60,-180 L170,-180 L80,120 Z" fill="none" stroke="#9AA3AD" stroke-width="5"/>'
            f'<path d="M-260,120 L300,120 Q340,150 300,180 L-260,180 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="5"/></g>')


def stamp(x, y, kind, s=1.0, r=-8):
    if kind == "exit":
        return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-130" y="-70" width="260" height="140" rx="10" fill="none" stroke="#B8323C" stroke-width="8"/>'
                + T_(0, -12, "خُروجٌ", 46, "#B8323C") + f'<path d="M-60,30 L50,30 M30,12 L54,30 L30,48" stroke="#B8323C" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><circle r="92" fill="none" stroke="#2E7D3E" stroke-width="8"/><circle r="74" fill="none" stroke="#2E7D3E" stroke-width="3"/>'
            + T_(0, -10, "دُخولٌ", 42, "#2E7D3E") + '<path d="M50,32 L-40,32 M-20,14 L-44,32 L-20,50" stroke="#2E7D3E" stroke-width="8" fill="none" stroke-linecap="round"/></g>')


def visa_page(kind):
    g = card("#EFE6D4") + '<g transform="translate(320,240) rotate(-3)"><rect x="-250" y="-170" width="500" height="340" rx="14" fill="#F7F1E3" stroke="#D8CFB8" stroke-width="4"/>'
    g += "".join(f'<path d="M-230,{yy} Q0,{yy-14} 230,{yy}" stroke="#E3D8C0" stroke-width="3" fill="none"/>' for yy in range(-140, 170, 30)) + '</g>'
    g += stamp(330, 230, kind, 1.25)
    g += stamp(160, 120, "entry" if kind == "exit" else "exit", 0.55, 10).replace('stroke="#B8323C"', 'stroke="#B8323C" opacity=".35"').replace('stroke="#2E7D3E"', 'stroke="#2E7D3E" opacity=".35"')
    return svg(g)


def counter(x0=0, x1=640, y=330, col="#8C5A3C"):
    return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{480-y}" fill="{col}"/><rect x="{x0}" y="{y-14}" width="{x1-x0}" height="20" rx="4" fill="{_dk(col)}"/>'


def terminal(board=True):
    g = '<rect width="640" height="480" fill="#E9EEF2"/><rect y="360" width="640" height="120" fill="#D6DDE3"/>'
    g += "".join(f'<rect x="{x}" y="40" width="110" height="170" fill="#BFDDEB" stroke="#9AB2C2" stroke-width="4"/>' for x in (20, 150, 380, 510))
    g += f'<g transform="translate(470,110) scale(.12)">{_plane_icon("#FFFFFF")}</g>'
    if board:
        g += '<rect x="255" y="40" width="130" height="90" rx="6" fill="#1E1A17"/>' + "".join(
            f'<rect x="265" y="{52 + i*18}" width="{60 + (i*23) % 50}" height="8" fill="{GOLD}"/>' for i in range(4))
    return g


def headset(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-44,-60 Q0,-118 44,-60" stroke="#1E1A17" stroke-width="8" fill="none"/>'
            '<rect x="-52" y="-66" width="16" height="30" rx="6" fill="#1E1A17"/><rect x="36" y="-66" width="16" height="30" rx="6" fill="#1E1A17"/>'
            '<path d="M-44,-40 Q-40,0 -10,8" stroke="#1E1A17" stroke-width="5" fill="none"/><circle cx="-8" cy="8" r="7" fill="#1E1A17"/></g>')


# ---------------------------------------------------------------- dialogues
def d1():
    g = terminal() + counter(0, 330, 330) + '<rect x="40" y="250" width="200" height="60" rx="8" fill="#2E7D6B"/>' + T_(140, 292, "الحَجْزُ", 30, "#FFFFFF")
    g += P('clerk', 150, 470, 0.9, 'talk', 1, turn=1) + counter(0, 330, 360)
    g += P('traveller13', 460, 520, 1.0, 'shake', -1, turn=-1) + bag(570, 470, 0.5, "#2E5E8C") + ticket(284, 378, 0.3, -10)
    return svg(g)


def d2():
    g = terminal(False) + '<rect x="40" y="150" width="280" height="200" fill="#C9D3DB"/><rect x="60" y="170" width="240" height="130" fill="#E9F2F7"/>'
    g += T_(180, 140, "الجَوازاتُ", 30, "#2E5E8C")
    g += P('officer', 180, 420, 0.75, 'talk', 1, turn=1) + counter(30, 330, 340, "#6E7F8E")
    g += P('kashmiri', 480, 520, 1.0, 'shake', -1, turn=-1) + passport("generic", 300, 362, 0.28, -12)
    return svg(g)


def d3():
    g = terminal() + counter(0, 640, 380, "#8C5A3C")
    g += P('officer', 180, 380, 0.75, 'point', 1, turn=1) + counter(0, 330, 380, "#6E7F8E")
    g += bag(250, 372, 0.38, "#1E1A17")
    g += P('bangla', 470, 520, 1.0, 'talk', -1, turn=-1)
    return svg(g)


# ---------------------------------------------------------------- vocabulary
def w_ticket():
    return svg(card("#EFE6D4") + ticket(320, 240, 1.2, -6))


def w_tickets():
    g = card("#EFE6D4") + passport("generic", 470, 260, 0.75, 10)
    for i, (dx, r) in enumerate(((-60, -16), (-30, -8), (0, 0), (30, 8))):
        g += ticket(260 + dx, 250 + i * 18, 0.8, r, n="٧٧٧")
    return svg(g)


def w_booking():
    g = card("#EFE6D4") + '<g transform="translate(320,240) rotate(-4)"><rect x="-170" y="-200" width="340" height="400" rx="10" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/>'
    g += '<rect x="-170" y="-200" width="340" height="70" rx="10" fill="#2E5E8C"/>' + T_(0, -150, "حَجْزٌ", 40, "#FFFFFF")
    g += "".join(f'<rect x="-140" y="{-100 + i*42}" width="{200 + (i*37) % 80}" height="14" rx="7" fill="#D8CFB8"/>' for i in range(6))
    g += '<circle cx="110" cy="140" r="44" fill="#2E7D3E"/><path d="M88,140 L104,158 L134,122" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return svg(g)


def w_leaves():
    g = sky("#9FD2F0", "#EAF4FA") + '<rect y="380" width="640" height="100" fill="#8C9AA8"/><rect y="425" width="640" height="10" fill="#FFFFFF" opacity=".7"/>'
    g += '<rect x="20" y="300" width="160" height="80" fill="#D6DDE3"/><rect x="60" y="240" width="40" height="60" fill="#C9D3DB"/><rect x="50" y="225" width="60" height="22" fill="#2A3550"/>'
    g += f'<g transform="rotate(-18 400 220)">{plane(400, 220, 0.7)}</g>'
    return svg(g)


def w_air(c):
    g = sky("#9FD2F0", "#EAF4FA") + tail(330, 260, 1.0, c)
    return svg(g + label("الخُطوطُ " + {"saudi": "السُّعودِيَّةُ", "indonesia": "الإِنْدونيسِيَّةُ"}[c], 320, 450))


def employee():
    return svg(terminal() + P('clerk', 320, 640, 1.55, 'stand', 1) + headset(320, 640 - 270 * 1.55 + 51 * 1.55, 1.55))


def arriving():
    g = terminal() + P('traveller13', 300, 520, 1.0, 'stand', 1, turn=1) + bag(400, 470, 0.55, "#2E5E8C")
    g += '<path d="M120,430 L60,430 M100,410 L60,430 L100,450" stroke="' + GOLD + '" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def hotel(sign=True):
    g = sky("#BFE0F2", "#EAF4FA") + '<rect y="400" width="640" height="80" fill="#C9C1B0"/>'
    g += '<rect x="170" y="60" width="300" height="340" fill="#E8DCC4"/>' + "".join(
        f'<rect x="{x}" y="{y}" width="40" height="44" fill="#6FA3C2"/>' for x in (195, 255, 315, 375, 425) for y in (130, 200, 270) if x < 440)
    g += '<rect x="280" y="330" width="80" height="70" fill="#8C5A3C"/><rect x="255" y="315" width="130" height="16" fill="' + GOLD + '"/>'
    if sign:
        g += '<rect x="230" y="76" width="180" height="44" rx="6" fill="#1E1A17"/>' + T_(320, 108, "فُنْدُقٌ", 30, GOLD2)
    g += palm(110, 400, 0.6) + palm(540, 400, 0.6)
    return svg(g)


def stays():
    g = '<rect width="640" height="480" fill="#EFE6D4"/><rect y="390" width="640" height="90" fill="#C9B18A"/><rect x="420" y="60" width="160" height="140" fill="#BFDDEB" stroke="#8C5A3C" stroke-width="8"/>'
    g += sofa(320, 430, 1.1)
    g += P('traveller13', 320, 470, 0.9, 'stand', 1) + bag(150, 440, 0.4, "#2E5E8C")
    return svg(g)


def officer_bust():
    return svg(terminal(False) + P('officer', 320, 640, 1.55, 'stand', 1))


def w_opens():
    inside = "".join(f'<rect x="{-130 + i*90}" y="-110" width="80" height="60" rx="8" fill="{c}"/>' for i, c in enumerate(("#2E5E8C", "#FFFFFF", "#C8323C")))
    g = card("#EFE6D4") + bag(320, 380, 1.0, "#1E1A17", True, inside)
    g += '<path d="M140,160 Q150,120 190,130" stroke="#D9A47A" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M500,160 Q490,120 450,130" stroke="#D9A47A" stroke-width="26" fill="none" stroke-linecap="round"/>'
    return svg(g)


def w_bag(col="#C8323C"):
    return svg(card("#EFE6D4") + '<ellipse cx="320" cy="420" rx="140" ry="14" fill="#000" opacity=".12"/>' + bag(320, 410, 1.2, col))


def loses():
    g = terminal() + P('bangla', 320, 520, 1.0, 'head', 1)
    g += T_(170, 180, "؟", 90, "#C8323C") + T_(470, 150, "؟", 70, "#C8323C") + T_(520, 260, "؟", 50, "#C8323C")
    g += '<rect x="400" y="420" width="140" height="40" rx="8" fill="none" stroke="#9AA3AD" stroke-width="5" stroke-dasharray="14 10"/>'
    return svg(g)


def colours():
    g = card("#EFE6D4")
    cols = ["#1E1A17", "#FFFFFF", "#C8323C", "#2E5E8C", "#2E7D3E", "#E8C230"]
    for i, c in enumerate(cols):
        x, y = 150 + (i % 3) * 170, 130 + (i // 3) * 170
        g += f'<rect x="{x-60}" y="{y-60}" width="120" height="120" rx="24" fill="{c}" stroke="#C9BFA8" stroke-width="4"/>'
    return svg(g)


def compass(hi=None):
    g = card("#EFE6D4") + '<circle cx="320" cy="240" r="120" fill="#5FA8D3"/><path d="M280,160 Q328,152 344,192 Q336,240 304,264 Q288,320 320,344 Q272,328 264,280 Q248,216 280,160 Z" fill="#7FA85A"/>'
    pos = {"north": (320, 62, "شَمالٌ"), "south": (320, 452, "جَنوبٌ"), "east": (560, 252, "شَرْقٌ"), "west": (80, 252, "غَرْبٌ")}
    arr = {"north": "M320,112 L320,84", "south": "M320,368 L320,400", "east": "M446,240 L490,240", "west": "M194,240 L150,240"}
    for k, (x, y, t) in pos.items():
        on = (hi is None) or k == hi
        g += T_(x, y, t, 40 if on else 30, INK if on else "#9A948C")
    if hi:
        g += f'<path d="{arr[hi]}" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/>'
    return svg(g)


# ---------------------------------------------------------------- maps
def nested(body, x, y, w):
    if body.startswith("<svg"):
        body = re.sub(r"^<svg[^>]*>", "", body)[:-6]
    return f'<svg x="{x}" y="{y}" width="{w}" height="{w*0.75}" viewBox="0 0 640 480">{body}</svg>'


def tile(body, cx, cy, w, name):
    h = w * 0.75
    return (f'<rect x="{cx-w/2-6}" y="{cy-h/2-6}" width="{w+12}" height="{h+12}" rx="12" fill="#FFFFFF" stroke="{GOLD}" stroke-width="4"/>'
            + nested(body, cx - w / 2, cy - h / 2, w) + T_(cx, cy + h / 2 + 34, name, 26, INK))


def arrows(cx, cy, d):
    out = ""
    for (x0, y0, x1, y1) in ((cx, cy - d[0], cx, cy - d[1]), (cx, cy + d[0], cx, cy + d[1]), (cx + d[2], cy, cx + d[3], cy), (cx - d[2], cy, cx - d[3], cy)):
        out += f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>'
        dx, dy = (x1 - x0), (y1 - y0)
        n = max(abs(dx), abs(dy)) or 1
        ux, uy = dx / n, dy / n
        out += f'<path d="M{x1+uy*14-ux*18},{y1-ux*14-uy*18} L{x1},{y1} L{x1-uy*14-ux*18},{y1+ux*14-uy*18}" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return out


def school_map():
    g = '<rect width="640" height="480" fill="#F3EBD8"/>' + arrows(320, 240, (60, 120, 110, 190))
    sch = '<rect width="640" height="480" fill="#CFE6F2"/><rect y="380" width="640" height="100" fill="#C9C1B0"/><rect x="120" y="150" width="400" height="230" fill="#D9B98A"/><path d="M100,150 L320,60 L540,150 Z" fill="#8C3B2E"/>' + "".join(
        f'<rect x="{x}" y="{y}" width="50" height="50" fill="#6FA3C2"/>' for x in (150, 230, 360, 440) for y in (180, 270)) + '<rect x="290" y="290" width="60" height="90" fill="#6E4A2E"/>' + T_(320, 140, "مَدْرَسَةٌ", 50, "#FFFFFF")
    g += tile(sch, 320, 240, 150, "")
    g += tile(house(), 320, 62, 110, "") + T_(420, 70, "البَيْتُ", 24, INK)
    g += tile(mosque(), 560, 240, 110, "المَسْجِدُ")
    g += tile(market(), 80, 240, 110, "السّوقُ")
    ap = sky("#9FD2F0") + '<rect y="330" width="640" height="150" fill="#8C9AA8"/>' + plane(320, 300, 0.9)
    g += tile(ap, 320, 410, 110, "") + T_(430, 418, "المَطارُ", 24, INK)
    return svg(g)


def makkah_map(names):
    g = '<rect width="640" height="480" fill="#F3EBD8"/>' + arrows(320, 240, (70, 150, 120, 200))
    g += tile(kaaba_scene(), 320, 240, 170, "")
    n, e, s, w = names
    fs = 26 if len(e) > 10 else 32
    g += T_(320, 70, n, fs, "#8C3B2E") + T_(530, 215, e, fs, "#8C3B2E") + T_(320, 440, s, fs, "#8C3B2E") + T_(110, 215, w, fs, "#8C3B2E")
    return svg(g)


# ---------------------------------------------------------------- grammar pictures
def in_fridge():
    g = card("#EFE6D4") + '<rect x="200" y="40" width="240" height="400" rx="20" fill="#F7F7F7" stroke="#C9C9C9" stroke-width="5"/>'
    g += '<rect x="220" y="60" width="200" height="360" rx="8" fill="#EAF4FA"/>' + "".join(f'<rect x="220" y="{y}" width="200" height="6" fill="#C9D3DB"/>' for y in (170, 280))
    g += '<path d="M440,40 L560,80 L560,440 L440,440" fill="#EDEDED" stroke="#C9C9C9" stroke-width="5"/>'
    g += apple(260, 150, 0.5) + apple(300, 150, 0.5) + orange(350, 150, 0.5) + banana(320, 260, 0.55) + grapes(280, 380, 0.5) + orange(370, 390, 0.5)
    return svg(g)


def in_bag(kind):
    if kind == "tickets":
        inside = "".join(ticket(-40 + i * 30, -110 + i * 6, 0.45, -10 + i * 8) for i in range(3))
    else:
        inside = "".join(f'<rect x="{-150 + i*100}" y="{-140 + (i%2)*10}" width="90" height="80" rx="10" fill="{c}"/><path d="M{-120 + i*100},{-140 + (i%2)*10} L{-105+i*100},{-120 + (i%2)*10} L{-90 + i*100},{-140 + (i%2)*10}" stroke="#FFFFFF" stroke-width="4" fill="none"/>'
                         for i, c in enumerate(("#2E5E8C", "#E8E2D2", "#C8323C")))
    return svg(card("#EFE6D4") + bag(320, 400, 1.0, "#C8323C", True, inside))


def in_car():
    g = sky("#CFE6F2") + '<rect y="380" width="640" height="100" fill="#8C9AA8"/>' + car(320, 420, 1.1, "#2E5E8C")
    g += '<rect x="170" y="70" width="300" height="150" rx="20" fill="#FFFFFF" stroke="' + GOLD + '" stroke-width="5"/><path d="M300,220 L320,260 L340,220" fill="#FFFFFF" stroke="' + GOLD + '" stroke-width="5"/>'
    g += "".join(f'<rect x="{200 + i*85}" y="{100 + (i%2)*8}" width="75" height="90" rx="10" fill="{c}"/><path d="M{222 + i*85},{100 + (i%2)*8} L{237 + i*85},{122 + (i%2)*8} L{252 + i*85},{100 + (i%2)*8}" stroke="#FFFFFF" stroke-width="4" fill="none"/>'
                 for i, c in enumerate(("#FFFFFF", "#2E5E8C", "#C8323C")))
    return svg(g)


def air_pair(a, b):
    g = sky("#9FD2F0", "#EAF4FA") + tail(250, 190, 0.6, b)
    g += flag2(a, 400, 260, 150) + '<path d="M410,270 L540,350 M540,270 L410,350" stroke="#C8323C" stroke-width="12" stroke-linecap="round"/>'
    g += flag2(b, 400, 80, 150) + '<circle cx="540" cy="90" r="26" fill="#2E7D3E"/><path d="M528,90 L537,100 L553,80" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return svg(g)


def person_card(p, pose='stand'):
    return svg(terminal(False) + P(p, 320, 640, 1.55, pose, 1))


# ---------------------------------------------------------------- listening & reading
def board_445():
    g = card("#EFE6D4") + '<rect x="90" y="120" width="460" height="220" rx="16" fill="#1E1A17"/><rect x="110" y="140" width="420" height="40" fill="#2A2620"/>'
    g += T_(320, 172, "رَقْمُ الرِّحْلَةِ", 28, "#9A948C") + T_(320, 300, "٤٤٥", 110, GOLD2)
    return svg(g)


def three_days():
    g = card("#EFE6D4") + '<rect x="130" y="80" width="380" height="320" rx="16" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/><rect x="130" y="80" width="380" height="60" rx="16" fill="#C8323C"/>'
    for i in range(7):
        x = 160 + (i % 4) * 90
        y = 170 + (i // 4) * 100
        on = i < 3
        g += f'<rect x="{x}" y="{y}" width="70" height="80" rx="10" fill="{GOLD if on else "#F3EBD8"}"/>'
    g += T_(320, 440, "٣ أَيّامٍ", 40, INK)
    return svg(g)


def id_cards():
    g = card("#EFE6D4")
    for x, p, c, n in ((170, 'clerk', 'chad', "شَريفٌ"), (470, 'hiya', 'sudan', "هِبَةُ")):
        g += f'<g transform="translate({x},240) rotate({-4 if x < 300 else 4})"><rect x="-140" y="-180" width="280" height="360" rx="18" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/>'
        g += f'<rect x="-140" y="-180" width="280" height="60" rx="18" fill="#2E5E8C"/>' + T_(0, -138, n, 32, "#FFFFFF")
        g += f'<rect x="-80" y="-100" width="160" height="150" fill="#EAF4FA"/><g transform="translate(0,0)">{P(p, 0, 50, 0.55, "stand", 1)}</g>'
        g += flag2(c, -50, 80, 100) + '</g>'
    return svg(g)


def jamil_family():
    g = terminal() + P('jamil13', 200, 520, 0.95, 'talk', 1, turn=1) + P('wife13', 330, 520, 0.85, 'stand', 1, turn=-1) + P('son13', 430, 520, 0.6, 'stand', -1)
    g += bag(530, 470, 0.6, "#2E5E8C") + bag(590, 470, 0.35, "#C8323C")
    return svg(g)


def muhammad_family():
    g = sky("#9FD2F0", "#EAF4FA") + '<rect y="360" width="640" height="120" fill="#8C9AA8"/>' + plane(430, 220, 0.6)
    g += P('muhammad13', 140, 520, 0.85, 'carry', 1, turn=1) + P('wife13', 250, 520, 0.8, 'stand', 1) + P('son13', 340, 520, 0.6, 'stand', -1) + P('girl13', 420, 520, 0.55, 'stand', -1)
    g += ticket(140, 446, 0.26, -6)
    return svg(g)
