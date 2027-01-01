"""Hobbies for Unit 12: reading, books and magazines, stamps, calligraphy, press, sport (football, swimming, riding), trips, home-making, clubs, adjectives."""
import math
import sys; sys.path.insert(0, '.')
from places import *  # noqa
from places import T_, city_skyline, sparkle, _dk
from art import CAST, person, svg, GOLD, GOLD2, BLACK
from kit import card, floor, quran, adhan
from daily import book, newspaper, clock, sleeper, clothes_rack, tv
from study import laptop, shelves, classroom, wristwatch, desk
from food import tea, glass, apple, plate
from home import armchair, oven, bed, bedroom, lamp, WALL
from pray import bus_stop, plane
from shop import thobe, shirt

CAST.update({
    "shakir": dict(g="m", skin="m", top="shirt", cloth="#E8E2D2", hair="black", beard="short"),
    "sharif12": dict(g="m", skin="l", top="sweater", cloth="#3E6E9E", hair="brown", beard="none"),
    "shihab": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
    "shuayb": dict(g="m", skin="m", top="jacket", cloth="#3A3F4A", inner="#FFFFFF", hair="black", beard="full"),
    "mudarrisa": dict(g="f", skin="m", top="abaya", cloth="#2A2A2E", hijab="#7B2D3B", glasses=True),
    "girl_a": dict(g="f", skin="l", top="dress", cloth="#2E5E8C", hijab="#FFFFFF"),
    "girl_b": dict(g="f", skin="t", top="dress", cloth="#7B2D3B", hijab="#E8C266"),
    "girl_c": dict(g="f", skin="m", top="dress", cloth="#2E7D6B", hijab="#F3EBD8"),
    "old_man": dict(g="m", skin="l", top="sweater", cloth="#6B6B6B", hair="grey", beard="full", glasses=True),
    "rider": dict(g="m", skin="m", top="polo", cloth="#C8323C", hair="black", beard="none", helmet=True),
    "zaynab12": dict(g="f", skin="l", top="dress", cloth="#C8323C", hijab="#2F3B4C"),
})
P = person
INK = "#1E1A17"


def ruqaa(x, y, text, size=60, fill=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" direction="rtl" font-family="Aref Ruqaa" font-weight="700" font-size="{size}" fill="{fill}">{text}</text>'


def naskh(x, y, text, size=60, fill=INK):
    return f'<text x="{x}" y="{y}" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="{size}" fill="{fill}">{text}</text>'


# ---------------------------------------------------------------- objects
def book_stack(x=320, y=400, s=1.0, cols=("#7B2D3B", "#2F3B4C", "#2E5E8C", "#8C3B2E")):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for i, c in enumerate(cols):
        w = 300 - i * 24 + (i % 2) * 30
        dx = (i % 2) * 18 - 9
        yy = -i * 52
        g += (f'<rect x="{-w/2+dx}" y="{yy-50}" width="{w}" height="50" rx="6" fill="{c}"/><rect x="{-w/2+dx+8}" y="{yy-42}" width="{w-16}" height="34" fill="#F6EEDC"/>'
              f'<rect x="{-w/2+dx}" y="{yy-50}" width="{w}" height="12" rx="4" fill="{c}"/><rect x="{-w/2+dx}" y="{yy-12}" width="{w}" height="12" rx="4" fill="{c}"/>'
              f'<rect x="{-w/2+dx}" y="{yy-50}" width="30" height="50" rx="6" fill="{_dk(c)}"/>')
    return g + '</g>'


def magazine(x, y, s, c, r, title="مَجَلَّة"):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-90" y="-120" width="180" height="240" rx="6" fill="{c}"/>'
            f'<rect x="-76" y="-104" width="152" height="30" fill="#FFFFFF" opacity=".9"/>' + naskh(0, -80, title, 24, c)
            + '<circle cx="0" cy="10" r="48" fill="#FFFFFF" opacity=".35"/><rect x="-70" y="80" width="140" height="10" fill="#FFFFFF" opacity=".6"/></g>')


def magazines():
    return svg(card("#EFE6D4") + magazine(210, 250, 1.0, "#2E5E8C", -14) + magazine(320, 240, 1.05, "#C8323C", 0) + magazine(440, 250, 1.0, "#E8B92E", 14))


def islamic_books():
    g = '<rect width="640" height="480" fill="#EFE6D4"/><rect y="380" width="640" height="100" fill="#8E5A32"/>'
    for i in range(8):
        x = 40 + i * 72
        c = ["#5A1E28", "#1F3A5F", "#5A1E28", "#2E5E3A", "#5A1E28", "#1F3A5F", "#5A1E28", "#2E5E3A"][i]
        g += f'<rect x="{x}" y="90" width="66" height="290" rx="6" fill="{c}"/>'
        g += f'<rect x="{x+6}" y="120" width="54" height="8" fill="{GOLD}"/><rect x="{x+6}" y="340" width="54" height="8" fill="{GOLD}"/>'
        g += f'<path d="M{x+33},170 l16,24 l-16,24 l-16,-24 Z" fill="none" stroke="{GOLD}" stroke-width="4"/>'
        g += f'<text x="{x+33}" y="290" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="24" fill="{GOLD2}">{["الفِقْه", "التَّفْسير", "الحَديث", "السّيرَة", "الفِقْه", "التَّفْسير", "الحَديث", "السّيرَة"][i]}</text>'.replace('<text', f'<text transform="rotate(-90,{x+33},280)"')
    return svg(g)


def science_book():
    g = card("#EFE6D4") + '<g transform="translate(320,250)">'
    g += '<path d="M-230,110 L0,80 L230,110 L230,-130 L0,-160 L-230,-130 Z" fill="#FFFDF6" stroke="#C9B18A" stroke-width="4"/><line x1="0" y1="-160" x2="0" y2="80" stroke="#C9B18A" stroke-width="4"/>'
    g += '<ellipse cx="-115" cy="-30" rx="70" ry="24" fill="none" stroke="#2E5E8C" stroke-width="5"/><ellipse cx="-115" cy="-30" rx="70" ry="24" fill="none" stroke="#2E5E8C" stroke-width="5" transform="rotate(60,-115,-30)"/>'
    g += '<ellipse cx="-115" cy="-30" rx="70" ry="24" fill="none" stroke="#2E5E8C" stroke-width="5" transform="rotate(-60,-115,-30)"/><circle cx="-115" cy="-30" r="12" fill="#C8323C"/>'
    g += "".join(f'<line x1="30" y1="{yy}" x2="200" y2="{yy+4}" stroke="#9AA3AD" stroke-width="6" stroke-linecap="round"/>' for yy in range(-120, 60, 26))
    return svg(g + '</g>')


def stamp(x, y, w, c, motif="sun", r=0):
    h = w * 1.2
    perf = "".join(f'<circle cx="{-w/2 + i*w/8:.1f}" cy="{-h/2}" r="{w*0.035:.1f}" fill="#EFE6D4"/><circle cx="{-w/2 + i*w/8:.1f}" cy="{h/2}" r="{w*0.035:.1f}" fill="#EFE6D4"/>' for i in range(9))
    perf += "".join(f'<circle cx="{-w/2}" cy="{-h/2 + i*h/9:.1f}" r="{w*0.035:.1f}" fill="#EFE6D4"/><circle cx="{w/2}" cy="{-h/2 + i*h/9:.1f}" r="{w*0.035:.1f}" fill="#EFE6D4"/>' for i in range(10))
    m = {"sun": f'<circle cx="0" cy="-{h*0.08}" r="{w*0.2}" fill="{GOLD2}"/><path d="M{-w*0.38},{h*0.2} Q0,{-h*0.05} {w*0.38},{h*0.2} Z" fill="#2E7D4B"/>',
         "palm": f'<rect x="-{w*0.03}" y="-{h*0.15}" width="{w*0.06}" height="{h*0.35}" fill="#8A6A44"/><circle cx="0" cy="-{h*0.18}" r="{w*0.18}" fill="#5F8C40"/>',
         "bird": f'<path d="M{-w*0.25},0 q{w*0.12},-{h*0.15} {w*0.25},0 q{w*0.12},-{h*0.15} {w*0.25},0" stroke="#FFFFFF" stroke-width="{w*0.04}" fill="none"/>',
         "mosque": f'<path d="M{-w*0.22},{h*0.2} L{-w*0.22},0 Q0,-{h*0.25} {w*0.22},0 L{w*0.22},{h*0.2} Z" fill="#FFFFFF"/>',
         "ship": f'<path d="M{-w*0.3},{h*0.08} L{w*0.3},{h*0.08} L{w*0.2},{h*0.2} L{-w*0.2},{h*0.2} Z" fill="#FFFFFF"/><path d="M0,{h*0.08} L0,-{h*0.25} L{w*0.2},{h*0.05} Z" fill="#FFFFFF"/>'}[motif]
    return (f'<g transform="translate({x},{y}) rotate({r})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#FFFFFF"/>{perf}'
            f'<rect x="{-w*0.4}" y="{-h*0.4}" width="{w*0.8}" height="{h*0.7}" fill="{c}"/>{m}'
            f'<text x="0" y="{h*0.42}" text-anchor="middle" font-family="Figtree, sans-serif" font-weight="700" font-size="{w*0.14}" fill="#3A3330">25</text></g>')


def stamps_pile():
    g = card("#EFE6D4")
    rows = [(150, 150, "#2E5E8C", "sun", -10), (290, 130, "#C8323C", "palm", 6), (440, 150, "#2E7D4B", "bird", -4), (210, 300, "#7B5EA7", "mosque", 8),
            (360, 300, "#E8B92E", "ship", -8), (500, 300, "#C9783B", "sun", 10), (90, 320, "#3E6E9E", "bird", -14)]
    for x, y, c, m, r in rows:
        g += stamp(x, y, 120, c, m, r)
    return svg(g)


def one_stamp():
    return svg(card("#EFE6D4") + stamp(320, 240, 230, "#6E8F4A", "mosque", -4))


def calligraphy(kind="naskh"):
    g = '<rect width="640" height="480" fill="#FBF6EA"/><rect x="40" y="40" width="560" height="400" rx="10" fill="none" stroke="' + GOLD + '" stroke-width="6"/>'
    if kind == "naskh":
        g += naskh(320, 220, "بِسْمِ اللّٰهِ", 96) + naskh(320, 350, "الرَّحْمَٰنِ الرَّحيمِ", 70, "#7B2D3B")
    else:
        g += ruqaa(320, 220, "خَطُّ الرُّقْعَةِ", 92) + ruqaa(320, 350, "العَرَبِيَّةُ جَميلَةٌ", 70, "#7B2D3B")
    return svg(g)


def papers_pile():
    return svg(card("#EFE6D4") + newspaper(250, 250, 0.8).replace("rotate(-5)", "rotate(-12)") + newspaper(390, 250, 0.8))


def wing(title="جَناحُ الصَّحافَةِ"):
    g = '<rect width="640" height="480" fill="#EFE8DC"/><rect y="380" width="640" height="100" fill="#C9B79A"/>'
    g += '<rect x="80" y="40" width="480" height="70" rx="12" fill="' + BLACK + '"/>' + naskh(320, 90, title, 38, GOLD2)
    for x in (110, 330):
        g += f'<rect x="{x}" y="150" width="200" height="230" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="5"/>'
    g += newspaper(210, 260, 0.4) + newspaper(430, 260, 0.4).replace("rotate(-5)", "rotate(4)")
    return svg(g)


def exhibition(people=True):
    g = '<rect width="640" height="480" fill="#F0E6CE"/><path d="M0,0 L640,0 L560,80 L80,80 Z" fill="#E2D2AC"/>'
    g += '<rect y="330" width="640" height="150" fill="#C9AE7E"/><path d="M80,80 L80,330 M560,80 L560,330" stroke="#D8C59C" stroke-width="10"/>'
    g += "".join(f'<rect x="{x}" y="120" width="100" height="120" fill="#FFFFFF" stroke="{GOLD}" stroke-width="6"/>' for x in (110, 270, 430))
    g += stamp(160, 180, 50, "#2E5E8C", "sun") + ruqaa(320, 195, "خَطّ", 44) + f'<g transform="translate(480,180) scale(.22)">{magazine(0, 0, 1, "#C8323C", 0)}</g>'
    g += '<rect x="80" y="20" width="480" height="50" rx="10" fill="' + BLACK + '"/>' + naskh(320, 56, "مَعْرِضُ الهِواياتِ", 30, GOLD2)
    if people:
        g += P('shihab', 210, 520, 0.75, 'point', 1, turn=1) + P('shuayb', 420, 520, 0.75, 'stand', -1, turn=-1)
    return svg(g)


def envelope(x, y, s=1.0, r=0):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-120" y="-75" width="240" height="150" rx="6" fill="#FFFDF6" stroke="#C9B18A" stroke-width="4"/>'
            '<path d="M-120,-75 L0,10 L120,-75" fill="none" stroke="#C9B18A" stroke-width="4"/>' + stamp(80, -38, 44, "#C8323C", "bird")
            + '<rect x="-90" y="20" width="110" height="8" fill="#9AA3AD"/><rect x="-90" y="38" width="80" height="8" fill="#9AA3AD"/></g>')


def letters():
    return svg(card("#EFE6D4") + envelope(260, 300, 1.0, -10) + envelope(380, 200, 1.0, 8))


def kitchen_scene(who=None):
    g = '<rect width="640" height="480" fill="#F1E6D2"/><rect y="300" width="640" height="180" fill="#C98A3B"/><rect y="290" width="640" height="20" fill="#E8E2D2"/>'
    g += "".join(f'<rect x="{x}" y="60" width="120" height="110" rx="6" fill="#E7C891" stroke="#B88A4A" stroke-width="4"/>' for x in (40, 180, 440))
    g += '<rect x="310" y="40" width="110" height="120" fill="#9AA3AD"/><path d="M290,160 L440,160 L420,200 L310,200 Z" fill="#8A949C"/>'
    g += '<ellipse cx="370" cy="286" rx="80" ry="14" fill="#2A2620"/><path d="M300,230 L440,230 L430,286 L310,286 Z" fill="#C8323C"/><rect x="290" y="222" width="160" height="14" rx="6" fill="#9C2F2F"/>'
    g += "".join(f'<path d="M{x},210 q-10,-20 0,-40" stroke="#FFFFFF" stroke-width="6" fill="none" opacity=".7"/>' for x in (340, 370, 400))
    g += apple(130, 270, 0.8, "#E8B92E") + apple(170, 276, 0.8) + '<ellipse cx="220" cy="276" rx="26" ry="18" fill="#F3EBD8"/>'
    if who:
        g += P(who, 540, 560, 0.85, 'stand', -1, turn=-1)
    return svg(g)


def sewing():
    g = card("#EFE6D4") + '<rect y="360" width="640" height="120" fill="#B88A5A"/>'
    g += '<path d="M150,360 L150,250 Q150,170 230,170 L470,170 Q500,170 500,200 L500,250 L440,250 L440,230 L220,230 L220,360 Z" fill="#F7F4EC" stroke="#B9B2A4" stroke-width="5"/>'
    g += '<rect x="420" y="250" width="30" height="60" fill="#B9B2A4"/><line x1="435" y1="310" x2="435" y2="345" stroke="#6B6B6B" stroke-width="4"/>'
    g += '<path d="M330,345 Q420,300 540,350 L560,370 L310,370 Z" fill="#E77B9A"/>' + "".join(f'<path d="M{x},350 l10,8" stroke="#FFFFFF" stroke-width="3"/>' for x in range(340, 540, 22))
    g += '<circle cx="250" cy="200" r="20" fill="' + GOLD + '"/><rect x="100" y="360" width="440" height="16" fill="#8E5A32"/>'
    return svg(g)


def horse(x, y, s=1.0, c="#6A3E22"):
    d = _dk(c)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-120" y="-20" width="16" height="110" rx="6" fill="{d}"/><rect x="-80" y="-20" width="16" height="110" rx="6" fill="{c}"/>'
            f'<rect x="70" y="-20" width="16" height="110" rx="6" fill="{d}"/><rect x="104" y="-20" width="16" height="110" rx="6" fill="{c}"/>'
            f'<ellipse cx="0" cy="-30" rx="140" ry="62" fill="{c}"/>'
            f'<path d="M100,-60 L160,-170 L210,-150 L220,-110 L180,-110 L150,-40 Z" fill="{c}"/>'
            f'<path d="M150,-170 Q120,-130 104,-70" stroke="#2A1A10" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M-140,-50 Q-190,-10 -170,60" stroke="#2A1A10" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<circle cx="190" cy="-145" r="6" fill="#15120D"/><path d="M160,-170 L168,-196 L178,-166 Z" fill="{c}"/>'
            '<path d="M-40,-90 L40,-90 L36,-60 L-36,-60 Z" fill="#2F3B4C"/></g>')


def riding():
    g = sky("#BFE0F2") + '<rect y="330" width="640" height="150" fill="#C9B07A"/>' + "".join(f'<rect x="{x}" y="290" width="10" height="60" fill="#FFFFFF"/>' for x in range(20, 640, 70))
    g += '<rect y="300" width="640" height="8" fill="#FFFFFF"/><rect y="324" width="640" height="8" fill="#FFFFFF"/>'
    g += P('rider', 300, 345, 0.62, 'stand', 1) + horse(300, 400, 1.0)
    return svg(g)


def swimming():
    g = sky("#BFE0F2") + '<rect y="160" width="640" height="320" fill="#2E86B8"/>'
    g += "".join(f'<path d="M{x},{y} q20,-12 40,0 t40,0" stroke="#BFE3F5" stroke-width="5" fill="none"/>' for x, y in ((40, 220), (420, 200), (80, 420), (480, 440), (260, 400)))
    g += '<ellipse cx="320" cy="300" rx="170" ry="34" fill="#4FA3D1"/>'
    g += '<circle cx="320" cy="270" r="46" fill="#D9A47A"/><path d="M274,262 Q320,210 366,262 Z" fill="#C8323C"/><rect x="290" y="258" width="60" height="14" rx="7" fill="#1E1A17"/>'
    g += '<path d="M360,300 Q430,220 480,250" stroke="#D9A47A" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M280,300 Q230,320 180,310" stroke="#D9A47A" stroke-width="26" fill="none" stroke-linecap="round"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" opacity=".8"/>' for x, y, r in ((490, 240, 8), (505, 260, 6), (170, 300, 8), (200, 290, 5)))
    return svg(g)


def ball(x, y, r):
    def pent(cx, cy, rr, rot):
        pts = " ".join(f"{cx + rr*math.cos(rot + i*2*math.pi/5):.1f},{cy + rr*math.sin(rot + i*2*math.pi/5):.1f}" for i in range(5))
        return f'<polygon points="{pts}" fill="#1E1A17"/>'
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF"/>' + pent(x, y, r * 0.28, -math.pi / 2)
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        g += f'<line x1="{x + r*0.28*math.cos(a):.1f}" y1="{y + r*0.28*math.sin(a):.1f}" x2="{x + r*0.72*math.cos(a):.1f}" y2="{y + r*0.72*math.sin(a):.1f}" stroke="#1E1A17" stroke-width="{r*0.04:.1f}"/>'
        g += pent(x + r * 0.88 * math.cos(a + math.pi / 5), y + r * 0.88 * math.sin(a + math.pi / 5), r * 0.2, a + math.pi / 5 + math.pi)
    return f'<clipPath id="bl{int(x)}{int(y)}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#bl{int(x)}{int(y)})">{g}</g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#1E1A17" stroke-width="{r*0.05:.1f}"/>'


def football():
    g = sky("#BFE0F2") + '<rect y="260" width="640" height="220" fill="#4E9A3C"/>' + "".join(f'<rect x="{x}" y="260" width="80" height="220" fill="#5AA846"/>' for x in range(0, 640, 160))
    g += '<rect x="380" y="140" width="230" height="10" fill="#FFFFFF"/><rect x="380" y="140" width="10" height="140" fill="#FFFFFF"/><rect x="600" y="140" width="10" height="140" fill="#FFFFFF"/>'
    g += "".join(f'<line x1="{x}" y1="150" x2="{x}" y2="280" stroke="#FFFFFF" stroke-width="2" opacity=".6"/>' for x in range(395, 600, 20))
    g += ball(220, 390, 60)
    return svg(g)


def stadium():
    g = '<rect width="640" height="480" fill="#7F93A8"/>' + "".join(f'<circle cx="{(i*37)%640}" cy="{20 + (i*53)%120}" r="6" fill="{["#C8323C", "#FFFFFF", "#2E5E8C", "#E8B92E"][i%4]}"/>' for i in range(80))
    g += '<path d="M0,150 L640,150 L640,480 L0,480 Z" fill="#4E9A3C"/>' + "".join(f'<path d="M{x},150 L{x+80},150 L{x+40+80},480 L{x-40},480 Z" fill="#5AA846"/>' for x in range(0, 640, 160))
    g += '<ellipse cx="320" cy="300" rx="110" ry="50" fill="none" stroke="#FFFFFF" stroke-width="5"/><line x1="320" y1="150" x2="320" y2="480" stroke="#FFFFFF" stroke-width="5"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/><rect x="{x-6}" y="{y+8}" width="12" height="20" fill="{c}"/>' for x, y, c in ((150, 220, "#C8323C"), (240, 330, "#C8323C"), (420, 260, "#2E5E8C"), (500, 360, "#2E5E8C"), (330, 400, "#C8323C"), (560, 210, "#2E5E8C")))
    return svg(g + ball(380, 320, 10))


def hikers():
    g = sky("#9FD2F0") + '<path d="M0,480 L0,260 L160,120 L300,240 L420,90 L640,300 L640,480 Z" fill="#A08A6E"/><path d="M420,90 L470,140 L440,150 L400,120 Z" fill="#FFFFFF"/>'
    g += '<path d="M0,480 L120,330 L640,420 L640,480 Z" fill="#8A7458"/>'
    for x, y, c in ((260, 470, "#2E5E8C"), (380, 450, "#C8323C")):
        g += P('friend' if c == "#C8323C" else 'brother', x, y, 0.6, 'stand', 1, turn=1) + f'<rect x="{x-60}" y="{y-110}" width="40" height="70" rx="10" fill="{c}"/>'
    return svg(g)


def travel():
    g = sky("#7FC4EE", "#E2F3FB") + cloud(140, 340, 1.1) + cloud(520, 120, 0.8) + cloud(420, 380, 0.9)
    g += f'<g transform="translate(320,220) scale(.9)">{plane(0, 0, 1.0)}</g>' + suitcase(120, 430, 0.9)
    return svg(g)


def reader(who="boy", bg="living", hold=True):
    g = room(bg) + armchair(320, 470, 1.1, "#8C3B2E") + P(who, 320, 440, 0.8, 'carry', 1) + book(330, 360, 0.35, "#2E5E8C")
    return svg(g)


def old_reader():
    return svg('<rect width="640" height="480" fill="#D8CFC0"/>' + shelves("", 40, 4).replace('fill="#EFE6D4"', 'fill="#D8CFC0"', 1) + armchair(320, 480, 1.2, "#4D5B6A") + P('old_man', 320, 460, 0.85, 'carry', 1) + book(330, 370, 0.35, "#7B2D3B"))


def in_library():
    return svg(shelves(P('shakir', 320, 520, 1.0, 'carry', 1) + book(330, 420, 0.4, "#2E7D4B")))


def library_big():
    return svg(shelves("", 20, 5))


def paper_reader():
    return svg(room('living') + P('sharif12', 320, 540, 1.1, 'carry', 1) + newspaper(320, 430, 0.5))


def keen():
    g = room('living') + P('boy', 320, 520, 1.0, 'carry', 1) + book(330, 420, 0.4, "#C8323C")
    g += '<path d="M440,170 C420,140 380,160 405,190 L440,225 L475,190 C500,160 460,140 440,170 Z" fill="#C8323C"/>'
    return svg(g)


def useful():
    g = card("#F6E7C4") + "".join(sparkle(x, y, r) for x, y, r in ((120, 110, 20), (520, 100, 24), (560, 300, 16)))
    g += P('student_m', 300, 540, 1.1, 'carry', 1) + book(310, 430, 0.45, "#2E7D4B")
    g += '<circle cx="470" cy="160" r="46" fill="#F2D98A"/><rect x="452" y="200" width="36" height="30" rx="6" fill="#9AA3AD"/>' + "".join(f'<line x1="{470 + 64*math.cos(a):.0f}" y1="{160 + 64*math.sin(a):.0f}" x2="{470 + 84*math.cos(a):.0f}" y2="{160 + 84*math.sin(a):.0f}" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>' for a in [i * math.pi / 4 for i in range(8)])
    return svg(g)


def sport():
    g = card("#EFE6D4") + ball(220, 260, 90)
    g += '<g transform="translate(450,260) rotate(-25)"><rect x="-120" y="-12" width="240" height="24" rx="10" fill="#6B6B6B"/>' + "".join(f'<rect x="{x}" y="-50" width="30" height="100" rx="8" fill="#2A2620"/>' for x in (-120, 90)) + '</g>'
    return svg(g)


def hobby_icons():
    g = card("#EFE6D4")
    g += f'<g transform="translate(170,170) scale(.5)">{book(0, 0, 1, "#C8323C")}</g>' + ball(470, 170, 70)
    g += stamp(170, 350, 100, "#2E5E8C", "palm", -6) + f'<g transform="translate(470,350) scale(.4)">{plane(0, 0, 1.0)}</g>'
    return svg(g)


def words_card():
    g = card("#EFE6D4") + '<rect x="100" y="80" width="440" height="320" rx="16" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="5"/>'
    g += naskh(320, 170, "جَناحٌ", 52, "#C8323C") + naskh(320, 250, "صُحُفٌ", 52, "#2E5E8C") + naskh(320, 330, "لُغاتٌ", 52, "#2E7D4B")
    return svg(g)


def languages():
    g = card("#EFE6D4") + '<rect x="100" y="70" width="440" height="340" rx="16" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="5"/>'
    g += naskh(320, 150, "العَرَبِيَّةُ لِلْجَميعِ", 44)
    g += "".join(f'<text x="320" y="{y}" text-anchor="middle" font-family="Figtree, sans-serif" font-weight="700" font-size="34" fill="{c}">{t}</text>' for y, t, c in ((220, "Arabic for all", "#2E5E8C"), (280, "Арабский для всех", "#C8323C"), (340, "L’arabe pour tous", "#2E7D4B")))
    return svg(g)


def all_people():
    g = room('living')
    for i, (p, x) in enumerate((("shakir", 100), ("girl_a", 200), ("shihab", 300), ("girl_b", 400), ("shuayb", 500), ("boy", 580))):
        g += P(p, x, 520, 0.6 if p != "boy" else 0.48, 'wave' if i % 2 else 'stand', 1)
    return svg(g)


def ballot():
    g = '<rect width="640" height="480" fill="#F2D23A"/><rect x="150" y="60" width="340" height="360" rx="8" fill="#FFFFFF" transform="rotate(-4,320,240)"/>'
    g += '<g transform="rotate(-4,320,240)">' + naskh(300, 190, "نَعَمْ", 48) + '<rect x="380" y="150" width="56" height="56" fill="none" stroke="#1E1A17" stroke-width="6"/><path d="M390,176 L404,196 L432,154" stroke="#2E7D4B" stroke-width="10" fill="none" stroke-linecap="round"/>'
    g += naskh(300, 320, "لا", 48) + '<rect x="380" y="280" width="56" height="56" fill="none" stroke="#1E1A17" stroke-width="6"/></g>'
    g += '<g transform="translate(470,170) rotate(35)"><rect x="-10" y="-140" width="20" height="200" rx="6" fill="#2E5E8C"/><path d="M-10,60 L0,90 L10,60 Z" fill="#1E1A17"/></g>'
    return svg(g)


def hadith_page():
    g = card("#EFE6D4") + '<g transform="rotate(-6,320,240)"><rect x="110" y="60" width="420" height="360" fill="#FBF6EA" stroke="#C9B18A" stroke-width="4"/>'
    g += naskh(320, 130, "الحَديثُ الشَّريفُ", 40, "#7B2D3B") + "".join(f'<rect x="{150 + (k%2)*30}" y="{170 + k*36}" width="{340 - (k%2)*30}" height="10" rx="5" fill="#9AA3AD"/>' for k in range(7))
    return svg(g + '</g>')


def chinese_food():
    g = card("#EFE6D4") + plate(320, 300, 1.4)
    g += '<path d="M200,280 Q320,380 440,280 Z" fill="#C8323C"/><ellipse cx="320" cy="280" rx="120" ry="30" fill="#E8C266"/>'
    g += "".join(f'<path d="M{x},280 q20,-24 40,0 t40,0" stroke="#F2D98A" stroke-width="6" fill="none"/>' for x in (220, 260, 300))
    g += '<line x1="380" y1="140" x2="300" y2="270" stroke="#8E5A32" stroke-width="8" stroke-linecap="round"/><line x1="410" y1="150" x2="330" y2="275" stroke="#8E5A32" stroke-width="8" stroke-linecap="round"/>'
    return svg(g)


def saudi_plane():
    return svg(sky("#7FC4EE", "#E2F3FB") + cloud(150, 360, 1.0) + f'<g transform="translate(320,220) scale(1.2)">{plane(0, 0, 1.0).replace("#C8323C", "#2E7D4B")}</g>')


def seventy():
    return svg('<rect width="640" height="480" fill="#BDB8AE"/>' + naskh(320, 330, "٧٠", 260, "#1E1A17"))


def thobe_hanger():
    return svg(card("#EFE6D4") + '<path d="M320,60 q0,-20 16,-20" stroke="#6B6B6B" stroke-width="6" fill="none"/>' + thobe(320, 250, 1.2, "#FFFFFF"))


def at_computer(who="zaynab12"):
    return svg(room('office') + P(who, 230, 520, 0.95, 'stand', 1, turn=1) + '<rect x="250" y="400" width="340" height="16" fill="#8E5A32"/>' + laptop(440, 395, 0.7))


def adj(kind):
    g = card("#EFE6D4")
    if kind in ("long", "short"):
        g += '<rect x="420" y="60" width="40" height="360" fill="#FFFFFF" stroke="#C9B18A" stroke-width="3"/>' + "".join(f'<line x1="420" y1="{y}" x2="{440 if y % 60 else 450}" y2="{y}" stroke="#1E1A17" stroke-width="3"/>' for y in range(80, 420, 20))
        g += P('mahmud', 300, 520, 1.15 if kind == "long" else 0.75, 'stand', 1)
    elif kind == "big":
        g += P('old_man', 320, 560, 1.3, 'stand', 1)
    elif kind == "small":
        g += P('boy', 320, 540, 1.1, 'wave', 1)
    elif kind in ("near", "far"):
        g = sky("#BFE0F2") + '<rect y="220" width="640" height="120" fill="#2E86B8"/><path d="M0,320 L640,320 L640,480 L0,480 Z" fill="#E3D6B8"/>'
        g += P('friend', 320, 560, 1.3, 'stand', 1) if kind == "near" else P('friend', 470, 330, 0.25, 'stand', 1)
    elif kind == "many":
        g += '<path d="M120,420 Q320,470 520,420 L480,360 L160,360 Z" fill="#B88A5A"/>'
        for row, n in enumerate((7, 6, 5, 4, 3)):
            for i in range(n):
                g += apple(320 + (i - (n - 1) / 2) * 64, 350 - row * 52, 1.55, "#C8323C" if (i + row) % 3 else "#A82830")
    elif kind == "few":
        g += apple(260, 260, 3.2) + apple(390, 270, 3.0, "#A82830")
    elif kind == "hot":
        g += tea(320, 380, 2.0) + "".join(f'<path d="M{x},180 q-16,-30 0,-60 q16,-30 0,-60" stroke="#B9B2A4" stroke-width="8" fill="none" opacity=".8"/>' for x in (290, 330, 370))
    elif kind == "cold":
        g += glass(320, 400, 1.6, "#CFE3EE", 0.85) + "".join(f'<rect x="{x}" y="{y}" width="40" height="40" rx="6" fill="#FFFFFF" opacity=".8" transform="rotate(15,{x},{y})"/>' for x, y in ((280, 250), (330, 230), (300, 300)))
    elif kind == "dear":
        g += '<g transform="translate(300,250) rotate(-20)"><rect x="-200" y="-18" width="330" height="36" rx="18" fill="#1E1A17"/><rect x="-60" y="-18" width="20" height="36" fill="' + GOLD + '"/><path d="M130,-18 L210,0 L130,18 Z" fill="' + GOLD + '"/></g>'
        g += '<rect x="420" y="320" width="150" height="70" rx="10" fill="#C8323C"/>' + naskh(495, 368, "٥٠٠", 40, "#FFFFFF")
    elif kind == "cheap":
        g += '<g transform="translate(300,250) rotate(-20)"><rect x="-200" y="-14" width="330" height="28" fill="#F2C230"/><rect x="-220" y="-14" width="24" height="28" fill="#E77B9A"/><path d="M130,-14 L190,0 L130,14 Z" fill="#E8D7B4"/><path d="M175,-4 L190,0 L175,4 Z" fill="#2A2620"/></g>'
        g += '<rect x="420" y="320" width="150" height="70" rx="10" fill="#2E7D4B"/>' + naskh(495, 368, "١", 40, "#FFFFFF")
    return svg(g)


def beds():
    g = '<rect width="640" height="480" fill="#E9DCCB"/><rect y="300" width="640" height="180" fill="#B89A74"/>'
    g += f'<g transform="translate(470,300) scale(.45)">{bed(0, 0, 1.0)}</g>' + bed(230, 470, 0.9)
    return svg(g)


def hours_card(scene_svg, n):
    """An activity scene with a clock badge showing the number of hours as a pie."""
    inner = scene_svg[scene_svg.find('>') + 1:scene_svg.rfind('</svg>')]
    cx, cy, r = 548, 92, 64
    a = 2 * math.pi * n / 12
    ex, ey = cx + r * math.sin(a), cy - r * math.cos(a)
    g = inner + f'<circle cx="{cx}" cy="{cy}" r="{r+10}" fill="{BLACK}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF"/>'
    g += f'<path d="M{cx},{cy} L{cx},{cy-r} A{r},{r} 0 {1 if n > 6 else 0} 1 {ex:.1f},{ey:.1f} Z" fill="{GOLD}"/>'
    g += f'<rect x="{cx-50}" y="{cy+80}" width="100" height="40" rx="20" fill="{BLACK}"/>' + naskh(cx, cy + 110, f"{ad(n)} ساعات", 22, GOLD2)
    return svg(g)


def study_desk(who="student_m"):
    return svg(room('living') + P(who, 300, 470, 0.9, 'carry', 1) + '<rect x="120" y="400" width="400" height="20" fill="#8E5A32"/><rect x="140" y="420" width="16" height="60" fill="#6E4A2A"/><rect x="484" y="420" width="16" height="60" fill="#6E4A2A"/>' + book(310, 392, 0.4, "#2E5E8C"))


def writer():
    g = '<rect width="640" height="480" fill="#C98A5A"/><rect x="120" y="120" width="360" height="300" fill="#FFFDF6" transform="rotate(-8,300,270)"/>'
    g += "".join(f'<path d="M{170},{y} q40,-10 80,0 t80,0 t80,0" stroke="#2E5E8C" stroke-width="4" fill="none" transform="rotate(-8,300,270)"/>' for y in range(170, 320, 30))
    g += '<path d="M640,260 Q520,300 430,330 L400,300 Q500,240 640,200 Z" fill="#D9A47A"/><g transform="translate(420,320) rotate(-50)"><rect x="-8" y="-100" width="16" height="110" rx="4" fill="#1E1A17"/></g>'
    return svg(g)


def waiter_scene():
    return svg(bus_stop() + P('mahmud', 230, 470, 0.8, 'stand', 1, turn=1))


def office_work():
    return svg(room('office') + P('engineer', 320, 478, 1.0, 'stand', 1) + '<rect x="160" y="420" width="320" height="20" fill="#8E5A32"/>' + laptop(320, 425, 0.45))


def blue_shirt():
    return svg(card("#EFE6D4") + shirt(320, 250, 1.2, "#3E7FC8"))


def watch_card():
    return svg(card("#EFE6D4") + clock(320, 240, 150, 10, 10, False))


# ---------------------------------------------------------------- dialogues and readings
def d1():
    return svg(room('living') + shelves("", 380, 2).replace('<rect width="640" height="480" fill="#EFE6D4"/><rect y="400" width="640" height="80" fill="#C9B18A"/>', '')
               + P('shakir', 170, 520, 1.0, 'talk', 1, turn=1) + P('sharif12', 410, 520, 1.0, 'hold', -1, turn=-1))


def d2():
    return exhibition(True)


def d3():
    g = classroom("الجَمْعِيّاتُ") + P('mudarrisa', 120, 500, 0.9, 'point', 1, turn=1)
    g += "".join(P(p, x, 520, 0.62, 'stand', -1, turn=-1) for p, x in (("girl_a", 300), ("girl_b", 400), ("girl_c", 500), ("student_f", 590)))
    return svg(g)


def siblings():
    return svg(university_bg() + P('sharif12', 230, 520, 1.0, 'hold', 1, turn=1) + P('zaynab12', 420, 520, 0.95, 'stand', -1, turn=-1))


def university_bg():
    u = university()
    return u


def two_students():
    g = SKY + PAVE + bus(170, 450, 0.55) + car(470, 455, 0.55, "#2E5E8C")
    return svg(g + P('ahmad', 230, 520, 0.8, 'stand', 1, turn=1) + P('said', 420, 520, 0.8, 'stand', -1, turn=-1))


def airport():
    g = '<rect width="640" height="480" fill="#E9EEF2"/><rect y="320" width="640" height="160" fill="#DCE3E8"/><rect x="0" y="60" width="640" height="30" fill="#2E5E8C"/>'
    g += "".join(f'<rect x="{x}" y="230" width="90" height="90" fill="#C9D3DB"/><rect x="{x+20}" y="150" width="50" height="40" fill="#2A3550"/>' for x in (40, 180, 320, 460))
    g += naskh(320, 84, "المَطارُ", 26, "#FFFFFF")
    g += P('friend', 140, 520, 0.6, 'stand', 1) + suitcase(200, 470, 0.6) + P('sister', 360, 520, 0.6, 'stand', -1) + P('khalil', 520, 520, 0.6, 'stand', -1)
    return svg(g)
