"""People and places for Unit 11: flags, passports, country cards, city vs village, sea, trips, train, traffic, pollution, moving house."""
import math
import sys; sys.path.insert(0, '.')
from weather import *  # noqa
from weather import T_
from art import CAST, person, svg, bubble, _star, GOLD, GOLD2, BLACK
from kit import card, floor
from daily import car, bus, clock, book
from pray import kaaba_scene, nabawi_scene, plane, suitcase
from home import palm, house, building, university, curtain, fridge, rug, sofa, armchair, lamp, SKY, PAVE, GRASS, WALL
from work import company, hospital, office, teacher_board, clinic_bg
from study import classroom, shelves, desk, laptop
from shop import market, alarm, COL

CAST.update({
    "thabit": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="full"),
    "harith": dict(g="m", skin="l", top="jacket", cloth="#2F3B4C", inner="#FFFFFF", hair="black", beard="short"),
    "layth": dict(g="m", skin="m", top="shirt", cloth="#5D7B5A", hair="black", beard="short"),
    "thamir": dict(g="m", skin="t", top="jacket", cloth="#4A3020", inner="#F3EBD8", hair="black", beard="full"),
    "abdulaziz": dict(g="m", skin="d", top="shirt", cloth="#BFDDEB", hair="black", beard="none"),
    "abdurrahman": dict(g="m", skin="d", top="coat", cloth="#FFFFFF", hair="black", beard="short", steth=True),
    "ibrahim11": dict(g="m", skin="m", top="vest", cloth="#4D6E8F", hair="black", beard="short", helmet=True),
    "bride": dict(g="f", skin="l", top="dress", cloth="#FFFFFF", hijab="#F3EBD8"),
    "groom": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="short"),
})
P = person


# ---------------------------------------------------------------- flags
def flagx(c, x, y, w):
    """Flags of the countries in this unit (simplified), top-left at (x, y)."""
    h = w * 2 / 3
    g = [f'<g transform="translate({x},{y})"><clipPath id="fl{c}{int(x)}{int(y)}"><rect width="{w}" height="{h}" rx="{w*0.05}"/></clipPath><g clip-path="url(#fl{c}{int(x)}{int(y)})">']
    third_h = lambda cols: "".join(f'<rect y="{h*i/3}" width="{w}" height="{h/3+1}" fill="{c_}"/>' for i, c_ in enumerate(cols))
    third_v = lambda cols: "".join(f'<rect x="{w*i/3}" width="{w/3+1}" height="{h}" fill="{c_}"/>' for i, c_ in enumerate(cols))
    if c == "mali":
        g.append(third_v(["#14B53A", "#FCD116", "#CE1126"]))
    elif c == "senegal":
        g.append(third_v(["#00853F", "#FDEF42", "#E31B23"]) + _star(w / 2, h / 2, h * 0.16, "#00853F"))
    elif c == "yemen":
        g.append(third_h(["#CE1126", "#FFFFFF", "#000000"]))
    elif c == "iraq":
        g.append(third_h(["#CE1126", "#FFFFFF", "#000000"]) + f'<text x="{w/2}" y="{h*0.6}" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="{h*0.2}" fill="#007A3D">اللّٰهُ أَكْبَرُ</text>')
    elif c == "libya":
        g.append(f'<rect width="{w}" height="{h/4}" fill="#E70013"/><rect y="{h/4}" width="{w}" height="{h/2}" fill="#000000"/><rect y="{h*3/4}" width="{w}" height="{h/4}" fill="#239E46"/>'
                 f'<circle cx="{w*0.48}" cy="{h/2}" r="{h*0.15}" fill="#FFFFFF"/><circle cx="{w*0.51}" cy="{h/2}" r="{h*0.12}" fill="#000000"/>' + _star(w * 0.58, h / 2, h * 0.07, "#FFFFFF"))
    elif c == "iran":
        g.append(third_h(["#239F40", "#FFFFFF", "#DA0000"]) + f'<circle cx="{w/2}" cy="{h/2}" r="{h*0.1}" fill="none" stroke="#DA0000" stroke-width="{h*0.03}"/>')
    elif c == "kenya":
        g.append(f'<rect width="{w}" height="{h}" fill="#FFFFFF"/><rect width="{w}" height="{h*0.28}" fill="#000000"/><rect y="{h*0.36}" width="{w}" height="{h*0.28}" fill="#BB0000"/><rect y="{h*0.72}" width="{w}" height="{h*0.28}" fill="#006600"/>'
                 f'<ellipse cx="{w/2}" cy="{h/2}" rx="{w*0.09}" ry="{h*0.32}" fill="#BB0000" stroke="#000" stroke-width="{w*0.012}"/><rect x="{w/2-w*0.03}" y="{h*0.3}" width="{w*0.06}" height="{h*0.4}" fill="#000"/>')
    elif c == "eritrea":
        g.append(f'<polygon points="0,0 {w},0 0,{h/2}" fill="#12AD2B"/><polygon points="0,{h} {w},{h} 0,{h/2}" fill="#4189DD"/><polygon points="0,0 {w},{h/2} 0,{h}" fill="#EA0437"/>'
                 f'<circle cx="{w*0.24}" cy="{h/2}" r="{h*0.17}" fill="none" stroke="#FFC726" stroke-width="{h*0.035}"/>')
    elif c == "saudi":
        g.append(f'<rect width="{w}" height="{h}" fill="#006C35"/><text x="{w/2}" y="{h*0.48}" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="{h*0.16}" fill="#FFFFFF">لا إِلَهَ إِلّا اللّٰهُ</text>'
                 f'<path d="M{w*0.25},{h*0.7} L{w*0.75},{h*0.7}" stroke="#FFFFFF" stroke-width="{h*0.04}" stroke-linecap="round"/>')
    elif c == "syria":
        g.append(third_h(["#CE1126", "#FFFFFF", "#000000"]) + _star(w * 0.36, h / 2, h * 0.1, "#007A3D") + _star(w * 0.64, h / 2, h * 0.1, "#007A3D"))
    g.append(f'</g><rect width="{w}" height="{h}" rx="{w*0.05}" fill="none" stroke="#1E1A17" stroke-opacity=".25" stroke-width="2"/></g>')
    return "".join(g)


AR = {"mali": "مالي", "senegal": "السِّنِغال", "yemen": "اليَمَن", "iraq": "العِراق", "libya": "ليبْيا", "iran": "إيران", "kenya": "كينيا",
      "eritrea": "إِرِيتْرِيا", "saudi": "السُّعودِيَّة", "syria": "سورِيا",
      "makkah": "مَكَّة", "madina": "المَدينَة", "jeddah": "جُدَّة", "riyadh": "الرِّياض", "algiers": "الجَزائِر", "tripoli": "طَرابُلُس"}
LAND = {"mali": "#E9C985", "senegal": "#C9D98A", "yemen": "#E3C48B", "kenya": "#A9C97A", "eritrea": "#D9C08A"}


def country_card(c):
    """A country: its flag on a pole planted in a simple landscape, with the name."""
    g = sky("#BFE0F2", "#EAF4FA") + f'<path d="M0,330 Q160,300 320,330 T640,320 L640,480 L0,480 Z" fill="{LAND.get(c, "#D9C8A0")}"/>'
    if c in ("kenya", "senegal", "mali"):
        g += leafy_tree(90, 360, 0.6, "#5F8C40", "#7FA85A") + leafy_tree(560, 350, 0.5, "#5F8C40", "#7FA85A")
    else:
        g += palm(90, 360, 0.7) + palm(560, 350, 0.6)
    g += '<rect x="226" y="70" width="10" height="300" rx="5" fill="#6E6258"/><circle cx="231" cy="66" r="10" fill="' + GOLD + '"/>'
    g += flagx(c, 236, 80, 210)
    return svg(g + label(AR[c], 320, 440))


# ---------------------------------------------------------------- cities / places as small cards
def place(k, x, y, s=1.0):
    """A small round card for a city or country, centre (x, y), radius 120*s, with its name under it."""
    r = 120 * s
    cid = f"pl{k}{int(x)}"
    inner = ""
    if k in ("makkah", "madina"):
        sc = kaaba_scene() if k == "makkah" else nabawi_scene()
        inner = f'<g transform="translate({x-r*1.6},{y-r*1.2}) scale({r*3.2/640})">{sc}</g>'
    elif k == "riyadh":
        inner = f'<g transform="translate({x-r*1.6},{y-r*1.2}) scale({r*3.2/640})">{city_riyadh()}</g>'
    elif k == "algiers":
        inner = f'<g transform="translate({x-r*1.6},{y-r*1.2}) scale({r*3.2/640})">{city_algiers()}</g>'
    elif k == "jeddah":
        sc = (sky("#9FD2F0") + '<rect y="250" width="640" height="230" fill="#2E86B8"/>'
              + '<path d="M318,250 L322,250 L330,40 L310,40 Z" fill="#FFFFFF" opacity=".95"/>'
              + "".join(f'<path d="M320,{y0} q{dx},-40 {dx*2},20" stroke="#FFFFFF" stroke-width="6" fill="none" opacity=".8"/>' for y0, dx in ((50, 30), (50, -30), (70, 46), (70, -46)))
              + "".join(f'<rect x="{bx}" y="{by}" width="{bw}" height="{250-by}" fill="#D8CFB8"/>' for bx, by, bw in ((20, 150, 60), (90, 120, 50), (480, 130, 60), (550, 160, 70)))
              + '<path d="M0,300 Q160,290 320,300 T640,300" stroke="#FFFFFF" stroke-width="4" fill="none" opacity=".6"/>')
        inner = f'<g transform="translate({x-r*1.6},{y-r*1.2}) scale({r*3.2/640})">{sc}</g>'
    else:
        inner = f'<rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#F3EBD8"/>' + flagx("libya" if k == "tripoli" else k, x - r * 0.8, y - r * 0.53, r * 1.6)
    return (f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{GOLD}" stroke-width="8"/>'
            + T_(x, y + r + 46, AR[k], 30, "#1E1A17"))


def arrow_left(x0, x1, y, c=GOLD):
    return (f'<path d="M{x0},{y} L{x1+20},{y}" stroke="{c}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M{x1+40},{y-26} L{x1},{y} L{x1+40},{y+26}" stroke="{c}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def move_from_to(a, b):
    """Left A (on the right, Arabic reading order) and moved to B (on the left)."""
    return svg('<rect width="640" height="480" fill="#F3EBD8"/>' + place(a, 480, 200, 1.0) + place(b, 160, 200, 1.0) + arrow_left(380, 260, 200))


# ---------------------------------------------------------------- passports, cards
PP_COL = {"mali": "#1F5A3A", "iraq": "#1E3A2E", "eritrea": "#2A3A6E", "senegal": "#2E5E3A", "yemen": "#5A1E28", "generic": "#7B2D3B"}


def passport(c="generic", x=320, y=240, s=1.0, r=-6, open_=False):
    col = PP_COL.get(c, "#7B2D3B")
    emb = flagx(c, -50, -10, 100) if c in AR else f'<circle cx="0" cy="20" r="40" fill="none" stroke="{GOLD2}" stroke-width="6"/>'
    name = AR.get(c, "")
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})">'
            f'<rect x="-118" y="-150" width="236" height="320" rx="14" fill="{_dk(col)}"/><rect x="-110" y="-160" width="236" height="320" rx="14" fill="{col}"/>'
            f'<text x="8" y="-100" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="34" fill="{GOLD2}">جَوازُ سَفَرٍ</text>'
            f'<g transform="translate(8,-40)">{emb}</g>'
            + (f'<text x="8" y="120" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="30" fill="{GOLD2}">{name}</text>' if name else "")
            + '</g>')


def _dk(c):
    h = c.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return f"#{int(r*.7):02X}{int(g*.7):02X}{int(b*.7):02X}"


def passport_card(c):
    return svg(card("#EFE6D4") + '<ellipse cx="330" cy="430" rx="170" ry="16" fill="#000" opacity=".12"/>' + passport(c, 320, 250, 1.1, -6))


def id_card():
    g = card("#EFE6D4") + '<g transform="translate(320,240) rotate(-4)">'
    g += '<rect x="-230" y="-140" width="460" height="280" rx="22" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/><rect x="-230" y="-140" width="460" height="64" rx="22" fill="#2E5E8C"/><rect x="-230" y="-96" width="460" height="20" fill="#2E5E8C"/>'
    g += T_(0, -95, "الجِنْسِيَّةُ", 34, "#FFFFFF")
    g += '<rect x="90" y="-50" width="110" height="140" rx="10" fill="#E8E2D2"/><circle cx="145" cy="0" r="30" fill="#D9A47A"/><path d="M95,90 Q145,30 195,90 Z" fill="#2F3B4C"/>'
    g += "".join(f'<rect x="-190" y="{y}" width="{w}" height="14" rx="7" fill="#CFC6B4"/>' for y, w in ((-40, 230), (-5, 190), (30, 210), (65, 150)))
    g += flagx("yemen", -200, 96, 60) + '</g>'
    return svg(g)


# ---------------------------------------------------------------- trips
def trip_card(dest, hours):
    """How long does the trip take: plane over a dotted path to the destination, and a clock face with the hours."""
    g = '<rect width="640" height="480" fill="#F3EBD8"/>'
    g += '<path d="M520,330 Q330,120 170,230" stroke="#8A7A66" stroke-width="6" stroke-dasharray="4 18" stroke-linecap="round" fill="none"/>'
    g += f'<g transform="translate(360,170) scale(-.36,.36)">{plane(0, 0, 1.0)}</g>'
    g += place(dest, 150, 230, 0.7)
    # hours: a stop-watch with the hours filled as a pie
    cx, cy, r = 510, 330, 80
    frac = min(hours, 12) / 12
    a = 2 * math.pi * frac
    ex, ey = cx + r * math.sin(a), cy - r * math.cos(a)
    large = 1 if frac > 0.5 else 0
    g += f'<circle cx="{cx}" cy="{cy}" r="{r+12}" fill="{BLACK}"/><rect x="{cx-12}" y="{cy-r-34}" width="24" height="22" rx="5" fill="{BLACK}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF"/>'
    g += f'<path d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 {large} 1 {ex:.1f},{ey:.1f} Z" fill="{GOLD}" opacity=".8"/>'
    g += "".join(f'<line x1="{cx + (r-10)*math.sin(i*math.pi/6):.1f}" y1="{cy - (r-10)*math.cos(i*math.pi/6):.1f}" x2="{cx + r*math.sin(i*math.pi/6):.1f}" y2="{cy - r*math.cos(i*math.pi/6):.1f}" stroke="#1E1A17" stroke-width="4"/>' for i in range(12))
    g += f'<rect x="{cx-110}" y="{cy+100}" width="220" height="48" rx="24" fill="{BLACK}"/>' + T_(cx, cy + 135, f"{ad(hours)} {'ساعات' if 3 <= hours <= 10 else 'ساعة'}", 28, GOLD2)
    return svg(g)


def road_trip():
    g = sky("#9FD2F0", "#EAF4FA") + '<rect y="250" width="640" height="230" fill="#E3C48B"/>'
    g += '<path d="M250,250 L390,250 L640,480 L0,480 Z" fill="#6E6A66"/>' + "".join(
        f'<path d="M{320 - 4 - k*1.5},{250 + k*14} L{320 + 4 + k*1.5},{250 + k*14} L{320 + 6 + k*2},{262 + k*16} L{320 - 6 - k*2},{262 + k*16} Z" fill="#FFFFFF"/>' for k in (1, 4, 8, 13))
    g += '<rect x="500" y="150" width="10" height="130" fill="#6E6258"/><rect x="440" y="110" width="150" height="70" rx="10" fill="#2E7D4B" stroke="#FFFFFF" stroke-width="4"/>' + T_(515, 155, "مَكَّة ٧٠ كم", 24, "#FFFFFF")
    g += car(300, 460, 0.7, "#C8323C") + suitcase(120, 420, 0.8) + city_skyline(0.35, 250)
    return svg(g)


def city_skyline(s=1.0, base=400, x0=0):
    cols = ["#9AA9B8", "#B8C2CC", "#7F93A8", "#C8BFAF", "#A6B4C2", "#8EA0B2"]
    out = []
    xs = [(20, 120, 50), (75, 200, 60), (140, 150, 50), (195, 260, 70), (270, 170, 55), (330, 300, 60), (395, 210, 60), (460, 250, 55), (520, 160, 60), (585, 220, 50)]
    for i, (x, h, w) in enumerate(xs):
        hh = h * s
        out.append(f'<rect x="{x0 + x}" y="{base - hh}" width="{w}" height="{hh}" fill="{cols[i % 6]}"/>')
        for yy in range(int(base - hh + 12), int(base - 10), 22):
            out.append(f'<rect x="{x0 + x + 8}" y="{yy}" width="{w - 16}" height="8" fill="#E9F1F6" opacity=".7"/>')
    return "".join(out)


def city():
    return svg(sky("#BFE0F2", "#EAF4FA") + cloud(520, 80, 0.8) + city_skyline(1.0, 400) + PAVE + car(170, 470, 0.4, "#2E5E8C") + car(470, 470, 0.4, "#C8323C"))


def village(people=""):
    g = sky("#BFE0F2", "#EAF4FA") + cloud(120, 80, 0.7) + '<path d="M0,300 Q200,240 400,290 T640,270 L640,480 L0,480 Z" fill="#8DBE62"/>'
    g += '<path d="M0,360 Q320,330 640,370 L640,480 L0,480 Z" fill="#A9CE78"/>'
    for i, (x, y) in enumerate(((140, 300), (300, 290), (470, 305))):
        c = ["#E8D7B4", "#F0E2C4", "#DCC9A2"][i]
        g += f'<rect x="{x-50}" y="{y-60}" width="100" height="70" fill="{c}"/><polygon points="{x-60},{y-58} {x},{y-100} {x+60},{y-58}" fill="#A0523C"/><rect x="{x-12}" y="{y-30}" width="24" height="40" fill="#7A5534"/>'
    g += palm(60, 340, 0.6) + palm(580, 345, 0.55)
    g += "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="16" fill="#FFFFFF"/><circle cx="{x+24}" cy="{y-6}" r="9" fill="#3A3330"/>' for x, y in ((380, 400), (440, 420), (330, 430)))
    return svg(g + people)


def sea():
    g = sky("#8EC3EA", "#DDEFF9") + sun(520, 90, 46, False) + '<rect y="230" width="640" height="250" fill="#2E86B8"/>'
    g += "".join(f'<path d="M{x},{y} q20,-12 40,0 t40,0" stroke="#BFE3F5" stroke-width="5" fill="none"/>' for x, y in ((40, 290), (200, 330), (420, 300), (330, 400), (80, 420), (500, 440)))
    g += '<path d="M240,250 L400,250 L380,280 L260,280 Z" fill="#FFFFFF"/><path d="M318,250 L318,140 L380,240 Z" fill="#F3EBD8"/><rect x="316" y="140" width="4" height="110" fill="#6E6258"/>'
    g += cloud(150, 100, 0.8)
    return svg(g)


def beach_family(who=("husband", "wife", "boy", "girl")):
    g = sky("#8EC3EA", "#DDEFF9") + sun(540, 80, 40, False) + '<rect y="200" width="640" height="130" fill="#2E86B8"/>'
    g += '<path d="M0,300 Q160,285 320,300 T640,292 L640,480 L0,480 Z" fill="#EBD9AE"/>'
    g += "".join(f'<path d="M{x},{y} q20,-12 40,0 t40,0" stroke="#BFE3F5" stroke-width="5" fill="none"/>' for x, y in ((40, 240), (300, 260), (480, 230)))
    g += umbrella(540, 300, 0.9, "#C8323C", True)
    xs = {1: (320,), 2: (230, 410), 3: (170, 320, 470), 4: (120, 250, 380, 500)}[len(who)]
    for i, (x, p) in enumerate(zip(xs, who)):
        kid = p in ("boy", "girl", "kid_b1", "kid_g1")
        g += P(p, x, 500, 0.62 if kid else 0.85, 'wave' if i == 0 else 'stand', 1 if x < 320 else -1, turn=1 if x < 320 else -1)
    return svg(g)


def train(x=320, y=380, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<path d="M-300,-20 L170,-20 Q290,-20 300,-110 L300,-130 Q240,-170 120,-170 L-300,-170 Z" fill="#F3F1EC"/>'
            '<path d="M-300,-60 L240,-60 Q290,-70 298,-100 L-300,-100 Z" fill="#C8323C"/>'
            '<path d="M150,-160 Q240,-160 285,-125 L230,-115 Q190,-150 150,-150 Z" fill="#2A3550"/>'
            + "".join(f'<rect x="{-280 + i*80}" y="-150" width="56" height="34" rx="6" fill="#2A3550"/>' for i in range(5))
            + '<rect x="-320" y="-20" width="640" height="10" fill="#6E6A66"/></g>')


def train_scene():
    g = sky("#BFE0F2", "#EAF4FA") + '<path d="M0,300 Q320,260 640,300 L640,480 L0,480 Z" fill="#A9CE78"/>'
    g += '<rect y="392" width="640" height="10" fill="#8A7A66"/>' + "".join(f'<rect x="{x}" y="400" width="26" height="10" fill="#6E5A44"/>' for x in range(0, 640, 46))
    g += "".join(f'<path d="M{x},{y} L{x-120},{y}" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".8"/>' for x, y in ((40, 260), (60, 300), (30, 340)))
    return svg(g + train(360, 392, 0.95))


def traffic():
    g = sky("#C9D6DE") + city_skyline(0.8, 260) + '<rect y="260" width="640" height="220" fill="#6E6A66"/>'
    g += "".join(f'<path d="M{x},{y} L{x+50},{y}" stroke="#F3EBD8" stroke-width="5"/>' for x in range(0, 640, 100) for y in (330, 400))
    cols = ["#C8323C", "#2E5E8C", "#E8B92E", "#FFFFFF", "#2E8B57", "#1E1A17", "#B9C2CA"]
    k = 0
    for row, (y, s) in enumerate(((320, 0.28), (390, 0.34), (470, 0.42))):
        x = -20 + row * 40
        while x < 680:
            g += car(x, y, s, cols[k % 7])
            x += 470 * s
            k += 1
    g += '<rect x="560" y="160" width="40" height="100" rx="8" fill="#1E1A17"/><circle cx="580" cy="182" r="12" fill="#C8323C"/><circle cx="580" cy="210" r="12" fill="#5A4E3A"/><circle cx="580" cy="238" r="12" fill="#3A4E3A"/>'
    return svg(g)


def pollution():
    g = sky("#B9B6AE", "#DCD8CE") + '<rect y="380" width="640" height="100" fill="#8A8478"/>'
    for x, h in ((140, 220), (230, 260), (420, 240)):
        g += f'<rect x="{x}" y="{380-h}" width="40" height="{h}" fill="#7A6E66"/><rect x="{x}" y="{390-h}" width="40" height="12" fill="#C8323C"/>'
        g += "".join(f'<circle cx="{x + 20 + i*26}" cy="{360 - h - i*30}" r="{24 + i*8}" fill="#5E5A56" opacity="{0.75 - i*0.12:.2f}"/>' for i in range(5))
    g += '<rect x="300" y="290" width="220" height="90" fill="#9A8E80"/>' + "".join(f'<polygon points="{x},290 {x+44},250 {x+44},290" fill="#9A8E80"/>' for x in (300, 344, 388, 432, 476))
    return svg(g)


def clean_air():
    g = sky("#7FC4EE", "#E2F3FB") + sun(520, 90, 44) + '<path d="M0,320 Q160,270 320,310 T640,290 L640,480 L0,480 Z" fill="#7FB65A"/>'
    g += leafy_tree(140, 380, 0.9) + leafy_tree(470, 370, 0.7) + pine(560, 380, 0.7)
    g += "".join(f'<path d="M{x},{y} q30,-16 60,0 t60,0" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>' for x, y in ((180, 150), (240, 200), (120, 240)))
    g += P('layth', 330, 520, 0.9, 'stand', 1)
    return svg(g)


def quiet():
    g = '<rect width="640" height="480" fill="#2A3550"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((60, 40), (200, 80), (320, 30), (580, 120), (440, 60), (120, 150)))
    g += '<circle cx="520" cy="90" r="40" fill="#F3EBD8"/><circle cx="540" cy="78" r="36" fill="#2A3550"/>'
    g += '<path d="M0,330 Q320,300 640,330 L640,480 L0,480 Z" fill="#3E5A3E"/>'
    g += '<rect x="230" y="240" width="180" height="120" fill="#E8D7B4"/><polygon points="215,244 320,180 425,244" fill="#A0523C"/><rect x="300" y="300" width="40" height="60" fill="#7A5534"/><rect x="250" y="270" width="40" height="34" fill="#F2D98A"/><rect x="350" y="270" width="40" height="34" fill="#F2D98A"/>'
    g += palm(120, 360, 0.6) + palm(520, 360, 0.55)
    g += T_(470, 210, "Z z z", 34, "#F3EBD8", "start")
    return svg(g)


def noise():
    g = sky("#E9C9A8", "#F6E6D2") + city_skyline(0.7, 300) + '<rect y="300" width="640" height="180" fill="#8A8478"/>'
    g += car(130, 440, 0.4, "#C8323C") + car(520, 450, 0.4, "#2E5E8C")
    g += "".join(f'<path d="M{x},{y} q{d*14},-20 0,-40" stroke="#C8323C" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y, d in ((220, 380, 1), (236, 390, 1.6), (430, 380, -1), (414, 390, -1.6)))
    g += P('harith', 320, 520, 0.95, 'stand', 1)
    g += '<ellipse cx="262" cy="270" rx="18" ry="30" fill="#F1C7A0"/><ellipse cx="378" cy="270" rx="18" ry="30" fill="#F1C7A0"/>'
    g += T_(320, 80, "!!", 60, "#C8323C")
    return svg(g)


def air():
    g = sky("#9FD2F0", "#EAF4FA") + '<path d="M0,360 Q320,330 640,360 L640,480 L0,480 Z" fill="#8DBE62"/>'
    g += "".join(f'<path d="M{x},{y} q60,-30 120,0 t120,0" stroke="#FFFFFF" stroke-width="8" fill="none" stroke-linecap="round"/>' for x, y in ((40, 120), (160, 200), (60, 280)))
    g += "".join(f'<path d="M{x},{y} q10,-18 26,-10 q-6,16 -26,10 Z" fill="#7FB65A" transform="rotate({r},{x},{y})"/>' for x, y, r in ((440, 140, 20), (500, 220, -30), (420, 260, 60), (560, 170, 10)))
    g += f'<g transform="translate(560,360) rotate(12)">{leafy_tree(0, 0, 0.9)}</g>'
    return svg(g)


def problem():
    g = sky("#C9DCEB") + PAVE + car(250, 450, 0.8, "#B9C2CA")
    g += "".join(f'<circle cx="{110 + i*20}" cy="{300 - i*36}" r="{22 + i*6}" fill="#7A7470" opacity="{0.8 - i*0.15:.2f}"/>' for i in range(4))
    g += '<path d="M60,330 L120,330 L120,300" stroke="#1E1A17" stroke-width="0"/>'
    g += P('khalid10', 500, 520, 0.95, 'self', -1, turn=-1) + T_(540, 120, "؟!", 64, "#C8323C")
    return svg(g)


def halfhour():
    g = card("#F3EBD8")
    cx, cy, r = 320, 230, 160
    g += f'<circle cx="{cx}" cy="{cy}" r="{r+16}" fill="{BLACK}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF"/>'
    g += f'<path d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 0 1 {cx},{cy+r} Z" fill="{GOLD}" opacity=".75"/>'
    g += "".join(f'<line x1="{cx + (r-18)*math.sin(i*math.pi/6):.1f}" y1="{cy - (r-18)*math.cos(i*math.pi/6):.1f}" x2="{cx + r*math.sin(i*math.pi/6):.1f}" y2="{cy - r*math.cos(i*math.pi/6):.1f}" stroke="#1E1A17" stroke-width="6"/>' for i in range(12))
    g += f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+r-30}" stroke="#1E1A17" stroke-width="8" stroke-linecap="round"/><line x1="{cx}" y1="{cy}" x2="{cx+70}" y2="{cy-40}" stroke="#1E1A17" stroke-width="12" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="10" fill="#1E1A17"/>'
    g += T_(320, 450, "٣٠ دَقيقَة", 32, "#1E1A17")
    return svg(g)


def moving():
    g = SKY + PAVE
    g += '<rect x="40" y="200" width="160" height="200" fill="#E8D7B4"/><polygon points="30,204 120,140 210,204" fill="#A0523C"/><rect x="100" y="320" width="40" height="80" fill="#7A5534"/>'
    g += '<rect x="450" y="110" width="150" height="290" fill="#D8CFB8"/>' + "".join(f'<rect x="{x}" y="{y}" width="30" height="30" fill="#BFDDEB"/>' for x in (470, 520, 565) for y in (130, 180, 230, 280, 330))
    # truck with boxes
    g += ('<g transform="translate(300,430)"><rect x="-130" y="-140" width="170" height="120" fill="#F3F1EC" stroke="#B9B2A4" stroke-width="4"/>'
          '<path d="M40,-100 L100,-100 L130,-60 L130,-20 L40,-20 Z" fill="#2E5E8C"/><rect x="60" y="-92" width="36" height="30" fill="#BFDDEB"/>'
          '<circle cx="-80" cy="-14" r="24" fill="#2A2620"/><circle cx="90" cy="-14" r="24" fill="#2A2620"/>'
          + "".join(f'<rect x="{x}" y="{y}" width="46" height="40" fill="#C9A26B" stroke="#8E6A3A" stroke-width="3"/>' for x, y in ((-120, -60), (-70, -60), (-95, -100)))
          + '</g>')
    g += f'<path d="M210,120 Q320,50 430,110" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M408,82 L436,114 L396,122" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def there():
    g = SKY + '<path d="M0,330 Q320,300 640,330 L640,480 L0,480 Z" fill="#CDBB9A"/>'
    g += '<g transform="translate(470,250) scale(.45)"><rect x="-80" y="-120" width="160" height="150" fill="#E8D7B4"/><polygon points="-96,-116 0,-200 96,-116" fill="#A0523C"/><rect x="-18" y="-40" width="36" height="70" fill="#7A5534"/></g>'
    g += palm(560, 300, 0.4) + P('thamir', 190, 520, 1.05, 'point', 1, turn=1)
    g += '<path d="M330,200 Q400,160 430,210" stroke="' + GOLD + '" stroke-width="6" stroke-dasharray="4 12" fill="none" stroke-linecap="round"/>'
    return svg(g)


def friends():
    return svg(SKY + GRASS + leafy_tree(560, 400, 0.8) + P('layth', 170, 520, 0.9, 'wave', 1, turn=1) + P('thamir', 320, 520, 0.95, 'stand', 1) + P('harith', 470, 520, 0.9, 'stand', -1, turn=-1))


def happy():
    g = '<rect width="640" height="480" fill="#F6E7C4"/>' + "".join(sparkle(x, y, r) for x, y, r in ((120, 120, 18), (520, 100, 22), (560, 260, 14), (90, 300, 14)))
    return svg(g + P('thabit', 320, 560, 1.4, 'wave', 1))


def sparkle(x, y, r=18):
    return f'<path d="M{x},{y-r} L{x+r*0.25},{y-r*0.25} L{x+r},{y} L{x+r*0.25},{y+r*0.25} L{x},{y+r} L{x-r*0.25},{y+r*0.25} L{x-r},{y} L{x-r*0.25},{y-r*0.25} Z" fill="{GOLD}"/>'


def manager():
    g = office("") + P('harith', 320, 360, 0.8, 'stand', 1)
    g += '<rect x="170" y="330" width="300" height="20" fill="#8E5A32"/><rect x="190" y="350" width="260" height="70" fill="#A0703E"/>'
    g += laptop(260, 330, 0.45) + '<rect x="350" y="300" width="130" height="30" rx="4" fill="#1E1A17"/>' + T_(415, 322, "المُديرُ", 22, GOLD2)
    return svg(g)


def wedding():
    g = '<rect width="640" height="480" fill="#F6E7C4"/><path d="M0,0 L640,0 L640,60 Q480,110 320,70 Q160,110 0,60 Z" fill="' + GOLD + '" opacity=".35"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{GOLD}"/>' for x, y in ((80, 160), (560, 150), (120, 260), (520, 280), (300, 120)))
    g += P('groom', 230, 520, 1.0, 'stand', 1, turn=1) + P('bride', 410, 520, 0.95, 'stand', -1, turn=-1)
    g += '<path d="M320,190 C300,160 260,180 285,210 L320,245 L355,210 C380,180 340,160 320,190 Z" fill="#C8323C"/>'
    return svg(g)


def visits():
    g = SKY + PAVE + '<rect x="330" y="120" width="300" height="280" fill="#E8D7B4"/><polygon points="320,124 480,50 640,124" fill="#A0523C"/>'
    g += '<rect x="380" y="230" width="90" height="170" fill="#5A3A24"/><rect x="390" y="240" width="70" height="160" fill="#2A2620"/>'
    g += P('thamir', 430, 520, 0.85, 'wave', -1, turn=-1) + P('layth', 200, 520, 1.0, 'hold', 1, turn=1)
    g += '<rect x="240" y="320" width="70" height="56" fill="#C8323C"/><rect x="270" y="320" width="10" height="56" fill="' + GOLD + '"/><rect x="240" y="342" width="70" height="10" fill="' + GOLD + '"/>'
    return svg(g)


def before():
    g = card("#F3EBD8") + '<line x1="60" y1="260" x2="580" y2="260" stroke="#1E1A17" stroke-width="8" stroke-linecap="round"/>'
    g += f'<circle cx="520" cy="260" r="26" fill="{GOLD}"/>' + T_(520, 330, "الآنَ", 32, "#1E1A17")
    g += '<circle cx="140" cy="260" r="20" fill="#8A7A66"/>' + T_(140, 330, "قَبْلَ ١٠ سَنَواتٍ", 26, "#1E1A17")
    g += f'<path d="M480,190 Q330,110 180,190" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M200,160 L176,196 L218,204" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def companies():
    g = SKY + PAVE
    for x, h, c, t in ((40, 230, "#5E95C8", "أ"), (190, 300, "#4D7FAE", "ب"), (360, 260, "#6C9BC4", "ج"), (500, 200, "#7FA6C8", "د")):
        g += f'<rect x="{x}" y="{400-h}" width="120" height="{h}" fill="{c}"/>' + "".join(f'<line x1="{x}" y1="{y}" x2="{x+120}" y2="{y}" stroke="#FFFFFF" stroke-width="3"/>' for y in range(430 - h, 400, 30))
        g += f'<rect x="{x+30}" y="{400-h-36}" width="60" height="30" rx="6" fill="#1E1A17"/>' + T_(x + 60, 400 - h - 12, t, 22, GOLD2)
    return svg(g)


def hospitals():
    return svg(SKY + PAVE + "".join(_hosp(x, s) for x, s in ((150, 0.8), (440, 1.0))))


def _hosp(x, s):
    return (f'<g transform="translate({x},400) scale({s})"><rect x="-130" y="-260" width="260" height="260" fill="#F3EEE4" stroke="#D8CFB8" stroke-width="4"/>'
            + "".join(f'<rect x="{xx}" y="{yy}" width="32" height="28" fill="#BFDDEB"/>' for xx in (-110, -60, 30, 80) for yy in (-200, -150, -100))
            + '<rect x="-36" y="-70" width="72" height="70" fill="#9FC3D8"/><rect x="-30" y="-250" width="60" height="44" rx="6" fill="#FFFFFF" stroke="#C8323C" stroke-width="4"/>'
              '<rect x="-7" y="-246" width="14" height="36" fill="#C8323C"/><rect x="-18" y="-235" width="36" height="14" fill="#C8323C"/></g>')


def unis():
    return svg(SKY + GRASS + "".join(_uni(x, s) for x, s in ((160, 0.75), (460, 0.95))))


def _uni(x, s):
    cols = "".join(f'<rect x="{xx}" y="-160" width="20" height="150" fill="#FFFFFF"/>' for xx in (-100, -55, -10, 35, 80))
    return (f'<g transform="translate({x},400) scale({s})"><rect x="-130" y="-170" width="260" height="170" fill="#E8DCC4"/><path d="M-150,-166 L0,-240 L150,-166 Z" fill="#D8C29A"/>{cols}'
            '<g transform="translate(0,-200) scale(.7)"><path d="M-40,0 L0,-18 L40,0 L0,18 Z" fill="#1E1A17"/><rect x="-20" y="4" width="40" height="16" fill="#1E1A17"/></g></g>')


def markets():
    g = sky("#F2D9A8", "#FBF1DC") + '<rect y="380" width="640" height="100" fill="#D8C29A"/>'
    for i, x in enumerate((20, 230, 440)):
        c = ["#C8323C", "#2E7D4B", "#2E5E8C"][i]
        g += f'<rect x="{x}" y="200" width="180" height="180" fill="#F3EBD8"/>' + "".join(f'<path d="M{x + k*36},160 L{x + k*36 + 36},160 L{x + k*36 + 36},210 Q{x + k*36 + 18},226 {x + k*36},210 Z" fill="{c if k % 2 == 0 else "#FFFFFF"}"/>' for k in range(5))
        g += f'<rect x="{x+10}" y="300" width="160" height="80" fill="#8E5A32"/>'
        g += "".join(f'<circle cx="{x + 30 + k*30}" cy="292" r="14" fill="{["#C8323C", "#F09A28", "#E8B92E", "#6E9B4A", "#C8323C"][(k + i) % 5]}"/>' for k in range(5))
    g += P('shopper_f', 330, 540, 0.7, 'stand', 1) + P('grocer', 120, 540, 0.6, 'stand', 1, turn=1)
    return svg(g)


def lecturer():
    return teacher_board('thamir', "الجامِعَةُ")


def umrah():
    g = kaaba_scene()
    return svg(g + P('pilgrim', 520, 560, 0.9, 'stand', -1, turn=-1))


CAST["pilgrim"] = dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="full")


def trip():
    return road_trip()


# ---------------------------------------------------------------- dialogues, scenes
def d1():
    g = sky("#9FD2F0") + '<rect y="240" width="640" height="120" fill="#2E86B8"/><path d="M0,330 L640,330 L640,480 L0,480 Z" fill="#E3D6B8"/>' + palm(580, 340, 0.6)
    return svg(g + P('thabit', 200, 520, 1.0, 'talk', 1, turn=1) + P('harith', 440, 520, 1.0, 'stand', -1, turn=-1))


def d2():
    return svg(room('office') + P('layth', 200, 500, 1.0, 'talk', 1, turn=1) + P('thamir', 440, 500, 1.0, 'stand', -1, turn=-1))


def d3():
    left = city_skyline(0.9, 380)
    g = sky("#BFE0F2", "#EAF4FA") + '<clipPath id="cl"><rect width="320" height="480"/></clipPath><g clip-path="url(#cl)">' + left + '<rect y="380" width="640" height="100" fill="#CDBB9A"/></g>'
    g += '<path d="M320,330 Q480,300 640,320 L640,480 L320,480 Z" fill="#8DBE62"/><rect x="320" y="380" width="320" height="100" fill="#A9CE78"/>'
    g += '<rect x="450" y="290" width="90" height="60" fill="#E8D7B4"/><polygon points="440,292 495,252 550,292" fill="#A0523C"/>' + palm(600, 380, 0.5)
    return svg(g + P('ahmad', 200, 520, 1.0, 'talk', 1, turn=1) + P('badr', 440, 520, 1.0, 'stand', -1, turn=-1))


def listen(kind):
    if kind == "family":
        return beach_family(("husband", "wife", "boy", "girl"))
    if kind == "friends":
        return beach_family(("layth", "thamir", "harith"))
    if kind == "market":
        g = sky("#F2D9A8", "#FBF1DC") + '<rect y="380" width="640" height="100" fill="#D8C29A"/>'
        for i, x in enumerate((20, 330)):
            c = ["#C8323C", "#2E7D4B"][i]
            g += f'<rect x="{x}" y="160" width="290" height="200" fill="#F3EBD8"/>' + "".join(f'<path d="M{x + k*48},130 L{x + k*48 + 48},130 L{x + k*48 + 48},180 Q{x + k*48 + 24},196 {x + k*48},180 Z" fill="{c if k % 2 == 0 else "#FFFFFF"}"/>' for k in range(6))
            g += f'<rect x="{x+10}" y="290" width="270" height="70" fill="#8E5A32"/>' + "".join(f'<circle cx="{x + 30 + k*30}" cy="282" r="13" fill="{["#C8323C", "#F09A28", "#E8B92E", "#6E9B4A"][(k + i) % 4]}"/>' for k in range(9))
        return svg(g + P('husband', 230, 540, 0.85, 'stand', 1, turn=1) + P('wife', 400, 540, 0.82, 'talk', -1, turn=-1))
    if kind == "library":
        return svg(shelves(P('student_m', 220, 520, 0.95, 'hold', 1, turn=1) + P('teacher', 430, 520, 0.95, 'talk', -1, turn=-1)))
    raise ValueError(kind)


def van_scene():
    g = sky("#BFE0F2") + '<rect y="330" width="640" height="150" fill="#6E9B4A"/>' + "".join(pine(x, 340, s) for x, s in ((40, 0.9), (110, 1.1), (520, 1.0), (600, 0.8)))
    g += car(330, 450, 1.0, "#7FB3D5")
    g += "".join(f'<circle cx="{x}" cy="300" r="20" fill="#D9A47A"/><path d="M{x-22},330 Q{x},300 {x+22},330 Z" fill="{c}"/>' for x, c in ((290, "#2F3B4C"), (360, "#7B2D3B"), (410, "#E2B85A")))
    return svg(g)


def mall_family():
    return mall()


def carpark():
    g = sky("#BFE0F2") + '<rect y="300" width="640" height="180" fill="#8DBE62"/>' + leafy_tree(80, 330, 0.8) + leafy_tree(560, 320, 0.7)
    g += car(430, 460, 0.95, "#FFFFFF") + P('husband', 170, 540, 0.9, 'point', 1, turn=1) + P('boy', 260, 540, 0.65, 'stand', 1)
    return svg(g)


def guests():
    g = room('living') + sofa(180, 430, 0.9, "#C9B79A") + sofa(470, 430, 0.9, "#C9B79A")
    g += P('husband', 140, 470, 0.72, 'talk', 1, turn=1) + P('khalid', 230, 470, 0.72, 'stand', 1, turn=1) + P('thabit', 420, 470, 0.72, 'stand', -1, turn=-1) + P('wife', 520, 470, 0.7, 'stand', -1, turn=-1)
    g += '<rect x="270" y="420" width="100" height="40" fill="#8E5A32"/>' + tea(320, 420, 0.4)
    return svg(g)


def thabit_read():
    return beach_family(("thabit", "khawla", "boy", "girl"))


def abdulaziz():
    return svg(classroom("اللُّغَةُ العَرَبِيَّةُ") + P('abdulaziz', 320, 520, 1.0, 'hold', 1) + '<rect x="160" y="420" width="320" height="20" fill="#B8873A"/>' + book(320, 405, 0.5, "#2E5E8C"))


def abdurrahman():
    return svg(clinic_bg() + P('abdurrahman', 320, 520, 1.1, 'stand', 1))


def ibrahim_read():
    g = sky("#9FD2F0") + '<rect y="250" width="640" height="90" fill="#2E86B8"/><path d="M0,320 L640,320 L640,480 L0,480 Z" fill="#E3D6B8"/>'
    g += '<rect x="40" y="200" width="180" height="140" fill="#F0E2C4"/><polygon points="26,204 130,140 234,204" fill="#A0523C"/><rect x="110" y="270" width="36" height="70" fill="#7A5534"/>'
    return svg(g + P('ibrahim11', 330, 520, 0.95, 'wave', 1, turn=1) + P('wife', 470, 520, 0.9, 'stand', -1, turn=-1) + P('boy', 560, 520, 0.62, 'stand', -1, turn=-1))


# ---------------------------------------------------------------- colours (writing)
def coloured(kind):
    g = card("#EFE6D4")
    if kind == "curtain":
        g += curtain(320, 360, 60, 420).replace("#C9A77A", "#3E9B5A").replace("#A8865A", "#2E7D44")
    elif kind == "car":
        g += car(320, 380, 1.15, "#2E5EC8")
    elif kind == "carpet":
        g += rug(320, 250, 460, 260)
    elif kind == "bus":
        g += bus(320, 400, 1.1, False).replace("#E6EBEE", "#F2B630")
    elif kind == "clock":
        g += alarm("#1E1A17")
    elif kind == "fridge":
        g += fridge(320, 440, 1.2).replace("#E6EBEE", "#FFFFFF")
    return svg(g)
