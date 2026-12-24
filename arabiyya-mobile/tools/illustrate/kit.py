"""Extra cast and objects for Units 2+ (family, home, mosque, everyday things).

Objects are drawn on a soft card background so a single word reads clearly at small size.
"""
import art
from art import *  # noqa: F401,F403
from art import CAST, person, svg, room, GOLD, GOLD2, CREAM, BLACK, W, H, _shade

CAST.update({
    # family of Unit 2 (Ali's family) and other recurring people
    "grandpa": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", hair="grey", beard="full"),
    "grandma": dict(g="f", skin="m", top="abaya", cloth="#2A2A2E", hijab="#3B3B40", glasses=True),
    "father": dict(g="m", skin="m", top="shirt", cloth="#2F3B4C", hair="grey", beard="short"),
    "mother": dict(g="f", skin="l", top="dress", cloth="#6E5A8A", hijab="#D9C8A6"),
    "uncle": dict(g="m", skin="l", top="jacket", cloth="#5A4632", inner="#E8E2D2", hair="black", beard="short"),
    "aunt": dict(g="f", skin="m", top="abaya", cloth="#1F2A3D", hijab="#8C2F39"),
    "boy": dict(g="m", skin="l", top="polo", cloth="#E2B85A", hair="black", beard="none"),
    "girl": dict(g="f", skin="l", top="dress", cloth="#C96A5A", long_hair=True, hair="brown"),
    "teen": dict(g="m", skin="m", top="hoodie", cloth="#3E6E9E", hair="black", beard="none", bag=True),
    "imam": dict(g="m", skin="t", top="thobe", cloth="#F3EBD8", head="cap", beard="full"),
    "worshipper": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", beard="short"),
    "woman_white": dict(g="f", skin="m", top="abaya", cloth="#F7F4EC", hijab="#F7F4EC"),
})


def card(bg: str = "#F3EBD8") -> str:
    return f'<rect width="{W}" height="{H}" fill="{bg}"/><circle cx="320" cy="250" r="190" fill="#FFFFFF" opacity=".55"/>'


def floor(c: str = "#C9B18A", y: int = 400) -> str:
    return f'<rect y="{y}" width="{W}" height="{H-y}" fill="{c}"/>'


# ---------------------------------------------------------------- objects
def tree(x=320, y=420, s=1.0, bg=True) -> str:
    g = f'<g transform="translate({x},{y}) scale({s})"><rect x="-16" y="-150" width="32" height="150" rx="8" fill="#7A5534"/>' \
        '<circle cx="0" cy="-220" r="110" fill="#6E9B4A"/><circle cx="-80" cy="-170" r="70" fill="#7FAE57"/><circle cx="80" cy="-170" r="70" fill="#5F8C40"/>' \
        '<circle cx="-30" cy="-260" r="60" fill="#8DBE62"/></g>'
    return (f'<rect width="{W}" height="{H}" fill="#CFE6F2"/><rect y="400" width="{W}" height="80" fill="#8DBE62"/>' if bg else "") + g


def frame_landscape(x, y, w, h) -> str:
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{GOLD}"/><rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" fill="#BFDDEB"/>'
            f'<path d="M{x+12},{y+h-12} L{x+12},{y+h*0.62} L{x+w*0.3},{y+h*0.36} L{x+w*0.48},{y+h*0.55} L{x+w*0.7},{y+h*0.3} L{x+w-12},{y+h*0.6} L{x+w-12},{y+h-12} Z" fill="#7FA36B"/>'
            f'<circle cx="{x+w*0.78}" cy="{y+h*0.28}" r="{h*0.08}" fill="{GOLD2}"/>')


def frame_family(x, y, w, h) -> str:
    """A framed family photo: small heads of parents and children."""
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{GOLD}"/><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" fill="#F3EBD8"/>']
    heads = [(0.2, 0.42, 0.11, "#2F3B4C"), (0.4, 0.42, 0.11, "#6E5A8A"), (0.6, 0.55, 0.08, "#E2B85A"), (0.78, 0.55, 0.08, "#C96A5A")]
    for fx, fy, r, c in heads:
        cx, cy, rr = x + w * fx, y + h * fy, h * r
        g.append(f'<rect x="{cx-rr*1.4}" y="{cy+rr*0.9}" width="{rr*2.8}" height="{y+h-10-(cy+rr*0.9)}" rx="{rr}" fill="{c}"/><circle cx="{cx}" cy="{cy}" r="{rr}" fill="#D9A47A"/>')
    return "".join(g)


def mosque(bg=True) -> str:
    b = (f'<rect width="{W}" height="{H}" fill="#CFE6F2"/><rect y="400" width="{W}" height="80" fill="#E3D2B0"/>' if bg else "")
    return b + (
        '<rect x="180" y="260" width="280" height="140" fill="#F3EBD8"/><path d="M200,262 Q320,100 440,262 Z" fill="#D4A437"/>'
        '<rect x="316" y="118" width="8" height="30" fill="#B8873A"/><path d="M320,100 a10,10 0 1,0 8,16 a8,8 0 1,1 -8,-16" fill="#B8873A"/>'
        '<path d="M290,400 L290,330 Q320,290 350,330 L350,400 Z" fill="#7A5534"/>'
        + "".join(f'<path d="M{x},360 L{x},330 Q{x+14},312 {x+28},330 L{x+28},360 Z" fill="#9FB7C4"/>' for x in (215, 395))
        + "".join(f'<rect x="{x}" y="150" width="34" height="250" fill="#F3EBD8"/><rect x="{x-6}" y="210" width="46" height="12" fill="#D4A437"/>'
                  f'<path d="M{x},150 L{x+17},100 L{x+34},150 Z" fill="#D4A437"/>' for x in (110, 496))
    )


def musalla() -> str:
    return (
        '<rect width="640" height="480" fill="#EFE6D4"/><rect y="380" width="640" height="100" fill="#B23A3A"/>'
        + "".join(f'<path d="M{x},380 L{x},300 Q{x+40},250 {x+80},300 L{x+80},380" fill="none" stroke="#D4A437" stroke-width="5"/>' for x in (20, 130, 450, 540))
        + '<path d="M230,380 L230,170 Q320,60 410,170 L410,380 Z" fill="#D9C8A6"/><path d="M250,380 L250,180 Q320,95 390,180 L390,380 Z" fill="#C9B18A"/>'
        + "".join(f'<line x1="0" y1="{y}" x2="640" y2="{y}" stroke="#9A2E2E" stroke-width="4"/>' for y in (410, 445))
    )


def quran(x=320, y=260, s=1.0) -> str:
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-150,80 L0,20 L150,80 L150,100 L0,40 L-150,100 Z" fill="#7A5534"/>'  # stand (rehal)
            '<path d="M-150,80 L-150,-90 Q-80,-110 0,-80 L0,40 Q-80,10 -150,80 Z" fill="#FFFDF6" stroke="#B8873A" stroke-width="4"/>'
            '<path d="M150,80 L150,-90 Q80,-110 0,-80 L0,40 Q80,10 150,80 Z" fill="#FFFDF6" stroke="#B8873A" stroke-width="4"/>'
            + "".join(f'<line x1="-130" y1="{yy}" x2="-20" y2="{yy+8}" stroke="#2A2620" stroke-width="3" opacity=".55"/><line x1="20" y1="{yy+8}" x2="130" y2="{yy}" stroke="#2A2620" stroke-width="3" opacity=".55"/>' for yy in range(-60, 20, 16))
            + '<rect x="-138" y="-88" width="122" height="14" fill="#D4A437" opacity=".7"/><rect x="16" y="-88" width="122" height="14" fill="#D4A437" opacity=".7"/></g>')


def glasses() -> str:
    return card() + ('<g fill="none" stroke="#1E1A17" stroke-width="14" stroke-linejoin="round">'
                     '<rect x="150" y="210" width="140" height="100" rx="40"/><rect x="350" y="210" width="140" height="100" rx="40"/>'
                     '<path d="M290,240 Q320,220 350,240"/><path d="M150,230 L90,215"/><path d="M490,230 L550,215"/></g>'
                     '<rect x="160" y="220" width="120" height="80" rx="34" fill="#BFDDEB" opacity=".5"/><rect x="360" y="220" width="120" height="80" rx="34" fill="#BFDDEB" opacity=".5"/>')


def coat() -> str:
    return card() + ('<path d="M250,110 L390,110 L470,170 L470,430 L170,430 L170,170 Z" fill="#3A2E26"/>'
                     '<path d="M170,170 L120,380 L160,390 L200,230 Z M470,170 L520,380 L480,390 L440,230 Z" fill="#2E241E"/>'
                     '<path d="M250,110 L320,220 L390,110 L360,100 L320,170 L280,100 Z" fill="#4A3B30"/>'
                     '<line x1="320" y1="220" x2="320" y2="430" stroke="#1E1812" stroke-width="4"/><rect x="170" y="320" width="300" height="18" fill="#2A211B"/>'
                     + "".join(f'<circle cx="340" cy="{y}" r="7" fill="#B8873A"/>' for y in (250, 290, 370)))


def bathroom(sink: bool = True) -> str:
    return ('<rect width="640" height="480" fill="#E6EEF0"/>'
            + "".join(f'<line x1="0" y1="{y}" x2="640" y2="{y}" stroke="#D2DEE2" stroke-width="2"/>' for y in range(40, 400, 40))
            + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="400" stroke="#D2DEE2" stroke-width="2"/>' for x in range(40, 640, 40))
            + '<rect y="400" width="640" height="80" fill="#BFCBCF"/>'
            '<rect x="220" y="70" width="200" height="140" rx="12" fill="#CFE3EE" stroke="#FFFFFF" stroke-width="8"/>'
            + ('<path d="M190,260 L450,260 L430,320 Q320,350 210,320 Z" fill="#FFFFFF" stroke="#C9D3D6" stroke-width="4"/>'
               '<rect x="300" y="320" width="40" height="80" fill="#FFFFFF"/><path d="M320,262 L320,228 Q320,214 340,214 L352,214" fill="none" stroke="#9AA3AD" stroke-width="9"/>' if sink else
               '<path d="M330,330 L330,290 Q330,276 350,276 L362,276" fill="none" stroke="#9AA3AD" stroke-width="9"/>') +
            '<rect x="490" y="120" width="70" height="140" rx="6" fill="#D4A437"/><rect x="480" y="110" width="90" height="12" rx="6" fill="#9AA3AD"/>')


def sink_scene(p: str, flip: int = 1) -> str:
    """A person at a sink doing wudu (water drops)."""
    if art.LOOK == 3:      # the hand under the tap, over the basin
        return (bathroom(False) + '<path d="M190,372 L470,372 L450,430 Q330,456 210,430 Z" fill="#FFFFFF" stroke="#C9D3D6" stroke-width="4"/>'
                + person(p, 350 - 192 * flip, 490, 1.08, "shake", flip, turn=flip)
                + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="8" fill="#7FB3D5"/>' for x, y in ((356, 300), (368, 318), (358, 336), (366, 352))))
    return (bathroom(False) + person(p, 320 - 40 * flip, 480, 1.0, "shake", flip, turn=flip)
            + '<path d="M170,330 L470,330 L450,390 Q320,420 190,390 Z" fill="#FFFFFF" stroke="#C9D3D6" stroke-width="4"/>'
            + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="8" fill="#7FB3D5"/>' for x, y in ((350, 250), (365, 280), (340, 300), (372, 310))))


def adhan(dark=False) -> str:
    sky = "#1F2A44" if dark else "#CFE6F2"
    b = f'<rect width="640" height="480" fill="{sky}"/>'
    if dark:
        b += '<rect y="330" width="640" height="150" fill="#E8A96A" opacity=".55"/><circle cx="520" cy="90" r="34" fill="#F3EBD8"/><circle cx="535" cy="80" r="30" fill="#1F2A44"/>'
        b += "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#F3EBD8"/>' for x, y in ((80, 60), (160, 110), (260, 50), (400, 80), (600, 160), (60, 180)))
    col = "#151515" if dark else "#F3EBD8"
    b += f'<rect y="400" width="640" height="80" fill="{"#0E0E12" if dark else "#E3D2B0"}"/>'
    b += (f'<rect x="290" y="150" width="60" height="250" fill="{col}"/><rect x="280" y="220" width="80" height="16" fill="{GOLD}"/>'
          f'<path d="M290,150 L320,80 L350,150 Z" fill="{GOLD}"/><rect x="300" y="250" width="40" height="40" rx="20" fill="{GOLD2 if dark else "#9FB7C4"}"/>')
    if not dark:
        b += "".join(f'<path d="M{370+k*28},{170-k*10} Q{400+k*36},{200} {370+k*28},{230+k*10}" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>' for k in range(3))
        b += "".join(f'<path d="M{270-k*28},{170-k*10} Q{240-k*36},{200} {270-k*28},{230+k*10}" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>' for k in range(3))
    return b


def family_tree_names() -> str:
    """The Prophet's family as a tree of name circles (Dialogue 2)."""
    def c(x, y, r, name, col, fs=24):
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
                f'<text x="{x}" y="{y+fs*0.35}" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="{fs}" fill="#15120D">{name}</text>')
    g = ['<rect width="640" height="480" fill="#F3EBD8"/>']
    g.append('<path d="M320,460 Q300,380 320,300 Q340,230 320,170" fill="none" stroke="#7A5534" stroke-width="22" stroke-linecap="round"/>')
    for x2, y2 in ((150, 400), (150, 330), (480, 410), (500, 330), (180, 250), (470, 250), (110, 120), (200, 60), (330, 40), (450, 60), (540, 120)):
        sx, sy = (320, 420) if y2 > 300 else (320, 260) if y2 > 200 else (320, 160)
        g.append(f'<line x1="{sx}" y1="{sy}" x2="{x2}" y2="{y2}" stroke="#7A5534" stroke-width="8"/>')
    g.append(c(320, 420, 50, "عَبْدُ المُطَّلِب", GOLD2, 20))
    g.append(c(150, 400, 38, "حَمْزَة", "#E8C266", 20)); g.append(c(150, 330, 38, "العَبّاس", "#E8C266", 20))
    g.append(c(480, 410, 40, "أَبو طالِب", "#E8C266", 18)); g.append(c(500, 330, 36, "صَفِيَّة", "#B9A4D6", 20))
    g.append(c(320, 270, 50, "عَبْدُ الله", GOLD2, 22)); g.append(c(405, 315, 32, "آمِنَة", "#E9A3B8", 18))
    g.append(c(320, 150, 62, "مُحَمَّد ﷺ", GOLD, 24))
    for (x, y, n, col) in ((110, 120, "القاسِم", "#9CCBEA"), (200, 60, "عَبْدُ الله", "#9CCBEA"), (180, 250, "إِبْراهيم", "#9CCBEA"),
                           (330, 40, "فاطِمَة", "#9DC08B"), (450, 60, "رُقَيَّة", "#9DC08B"), (540, 120, "زَيْنَب", "#9DC08B"), (470, 250, "أُمّ كُلْثوم", "#9DC08B")):
        g.append(c(x, y, 36, n, col, 17))
    return "".join(g)


def word(text: str, y: float = 440) -> str:
    return (f'<rect x="{320-130}" y="{y-36}" width="260" height="52" rx="26" fill="{BLACK}" opacity=".85"/>'
            f'<text x="320" y="{y+2}" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="30" fill="{GOLD2}">{text}</text>')


def kids(xs=(250, 390), who=("boy", "girl"), base=490, s=0.78, bg="living") -> str:
    return svg(room(bg) + "".join(person(p, x, base, s, "stand", 1 if i == 0 else -1, turn=0) for i, (p, x) in enumerate(zip(who, xs))))
