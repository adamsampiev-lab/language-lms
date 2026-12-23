"""Weather scenes for Unit 10: seasons, rain, snow, heat, thermometers, cities, prepositions of place, car positions, desert trip."""
import math
import sys; sys.path.insert(0, '.')
from shop import *  # noqa
from shop import T_
from art import CAST, person, svg, landmark, bust, GOLD, GOLD2
from kit import card, floor, tree, coat
from daily import car, bus, tv, beach, school
from pray import kaaba_scene, nabawi_scene, plane, suitcase
from study import laptop, college, lab, shelves, calendar
from home import university, SKY, PAVE, WALL
from work import company
from food import fish_plate, chicken_plate, tea, coffee, glass, dates, grapes, fruit_basket, plate

CAST.update({
    "badr": dict(g="m", skin="t", top="shirt", cloth="#E8E2D2", hair="black", beard="short"),
    "hassan": dict(g="m", skin="l", top="shirt", cloth="#FFFFFF", hair="black", beard="full"),
    "khalid10": dict(g="m", skin="l", top="shirt", cloth="#FFFFFF", hair="black", beard="none"),
    "hazim": dict(g="m", skin="m", top="shirt", cloth="#F3EBD8", hair="black", beard="short"),
    "boy10": dict(g="m", skin="l", top="polo", cloth="#FFFFFF", hair="brown", beard="none"),
    "salih": dict(g="m", skin="l", top="jacket", cloth="#3A3F4A", inner="#E8E2D2", hair="black", beard="full"),
    "umar": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
})
P = person


# ---------------------------------------------------------------- skies and grounds
def sky(c="#CFE6F2", c2=None):
    if c2:
        return (f'<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
                '<rect width="640" height="480" fill="url(#sk)"/>')
    return f'<rect width="640" height="480" fill="{c}"/>'


def cloud(x, y, s=1.0, c="#FFFFFF"):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="{c}"><ellipse cx="0" cy="0" rx="70" ry="34"/><circle cx="-36" cy="-14" r="34"/>'
            '<circle cx="18" cy="-28" r="42"/><circle cx="54" cy="-6" r="30"/></g>')


def sun(x, y, r=50, rays=True):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F5C33B"/>'
    if rays:
        for k in range(12):
            a = k * math.pi / 6
            g += (f'<line x1="{x + math.cos(a)*(r+12):.0f}" y1="{y + math.sin(a)*(r+12):.0f}" x2="{x + math.cos(a)*(r+36):.0f}" y2="{y + math.sin(a)*(r+36):.0f}" '
                  'stroke="#F5C33B" stroke-width="8" stroke-linecap="round"/>')
    return g


def rain(n=60, seed=3, x0=0, x1=640, y0=0, y1=480):
    out = []
    for k in range(n):
        x = x0 + (k * 97 + seed * 31) % (x1 - x0)
        y = y0 + (k * 53 + seed * 17) % (y1 - y0)
        out.append(f'<line x1="{x}" y1="{y}" x2="{x-8}" y2="{y+26}" stroke="#7FA9CC" stroke-width="4" stroke-linecap="round"/>')
    return "".join(out)


def snow(n=50, seed=5):
    return "".join(f'<circle cx="{(k*89+seed*13) % 640}" cy="{(k*61+seed*7) % 400}" r="{3 + k % 4}" fill="#FFFFFF"/>' for k in range(n))


def bare_tree(x, y, s=1.0, c="#4A3828"):
    br = ''.join(f'<path d="M0,{-120 - i*40} L{d*(60 - i*8)},{-180 - i*40}" stroke="{c}" stroke-width="{10 - i*2}" stroke-linecap="round"/>' for i in range(4) for d in (-1, 1))
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-12,0 L-6,-300 L6,-300 L12,0 Z" fill="{c}"/>{br}</g>'


def leafy_tree(x, y, s=1.0, c1="#6E9B4A", c2="#8DBE62"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-14" y="-150" width="28" height="150" rx="8" fill="#7A5534"/>'
            f'<circle cx="0" cy="-210" r="100" fill="{c1}"/><circle cx="-70" cy="-160" r="62" fill="{c2}"/><circle cx="70" cy="-160" r="62" fill="{c1}"/><circle cx="-24" cy="-250" r="54" fill="{c2}"/></g>')


def pine(x, y, s=1.0, c="#3E6E4A", snowy=False):
    g = f'<g transform="translate({x},{y}) scale({s})"><rect x="-8" y="-40" width="16" height="40" fill="#5A4030"/>'
    for i, w in enumerate((90, 72, 54)):
        yy = -40 - i * 60
        g += f'<polygon points="{-w},{yy} 0,{yy-110} {w},{yy}" fill="{c}"/>'
        if snowy:
            g += f'<polygon points="{-w*0.5},{yy-55} 0,{yy-110} {w*0.5},{yy-55}" fill="#FFFFFF"/>'
    return g + '</g>'


def flowers(n=14, y0=400, seed=2):
    out = []
    for k in range(n):
        x = (k * 53 + seed * 29) % 620 + 10
        y = y0 + (k * 37) % 70
        c = ["#FFFFFF", "#F5C33B", "#E98AA8"][k % 3]
        out.append(f'<g transform="translate({x},{y})">' + "".join(f'<circle cx="{10*math.cos(a):.0f}" cy="{10*math.sin(a):.0f}" r="7" fill="{c}"/>' for a in [i * 1.2566 for i in range(5)])
                   + '<circle r="5" fill="#E2A02B"/></g>')
    return "".join(out)


def dunes():
    return ('<path d="M0,330 Q160,250 330,320 T640,300 L640,480 L0,480 Z" fill="#E3C48B"/>'
            '<path d="M0,390 Q200,330 380,400 T640,380 L640,480 L0,480 Z" fill="#D4AE6E"/>')


def season(kind):
    if kind == "spring":
        return svg(sky("#8EC3EA", "#DDEFFA") + cloud(150, 110) + cloud(470, 80, 0.8) + '<path d="M0,340 Q320,300 640,340 L640,480 L0,480 Z" fill="#7FB55A"/>'
                   + leafy_tree(520, 360, 0.6, "#7FB55A", "#A6D17C") + flowers(18, 370))
    if kind == "summer":
        return svg(sky("#9FD2F0", "#F3E2B4") + sun(500, 110, 56) + dunes() + '<path d="M120,330 Q110,250 128,200" stroke="#7A5534" stroke-width="12" fill="none"/>'
                   + "".join(f'<path d="M128,200 q{dx},{dy} {dx*2},{dy*0.4}" stroke="#4E8A3C" stroke-width="14" fill="none" stroke-linecap="round"/>' for dx, dy in ((40, -20), (-40, -20), (36, 10), (-36, 10))))
    if kind == "autumn":
        leaves = "".join(f'<ellipse cx="{(k*71) % 640}" cy="{(k*43) % 300 + 60}" rx="9" ry="5" fill="{["#D9772B", "#C8323C", "#E2B85A"][k%3]}" transform="rotate({k*37} {(k*71) % 640} {(k*43) % 300 + 60})"/>' for k in range(26))
        return svg(sky("#F2D9B5", "#F7EAD2") + '<rect y="360" width="640" height="120" fill="#C9A26A"/><path d="M260,480 Q300,420 320,360 L340,360 Q360,420 420,480 Z" fill="#E6D2AE"/>'
                   + leafy_tree(130, 380, 0.9, "#D9772B", "#E2B85A") + leafy_tree(520, 380, 0.85, "#C8572B", "#E9A23B") + leaves)
    if kind == "winter":
        return svg(sky("#C9DCEB", "#EEF4F8") + '<path d="M0,330 Q320,290 640,340 L640,480 L0,480 Z" fill="#FFFFFF"/>'
                   + bare_tree(170, 380, 0.9) + pine(470, 380, 0.9, snowy=True) + snow(60))
    raise ValueError(kind)


# ---------------------------------------------------------------- thermometers and temperature
def thermo(x=320, y=250, s=1.0, level=0.5, zero=False, temp_c="#C8323C", marks=True):
    h = 300
    fill_h = h * level
    g = (f'<g transform="translate({x},{y}) scale({s})"><rect x="-26" y="{-h/2-10}" width="52" height="{h+20}" rx="26" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="5"/>'
         f'<rect x="-10" y="{h/2 - fill_h}" width="20" height="{fill_h}" fill="{temp_c}"/><circle cx="0" cy="{h/2+36}" r="40" fill="{temp_c}" stroke="#9AA3AD" stroke-width="5"/>')
    if marks:
        for i in range(9):
            yy = -h / 2 + 10 + i * (h - 20) / 8
            g += f'<line x1="30" y1="{yy:.0f}" x2="{52 if i % 2 == 0 else 42}" y2="{yy:.0f}" stroke="#5A6475" stroke-width="4"/>'
    if zero:
        g += f'<line x1="-50" y1="40" x2="70" y2="40" stroke="#1E3A5F" stroke-width="5"/>' + T_(100, 52, "٠", 40, "#1E3A5F")
    return g + '</g>'


def badge_thermo(x, y, level):
    c = "#C8323C" if level > 0.6 else "#E98A2B" if level > 0.35 else "#2E8BC0"
    return (f'<rect x="{x-34}" y="{y-80}" width="68" height="160" rx="22" fill="#FFFFFF" opacity=".85"/>' + thermo(x, y - 14, 0.4, level, temp_c=c, marks=False))


# ---------------------------------------------------------------- cities
def big_ben():
    g = sky("#A9CBE6", "#DDEAF4") + cloud(120, 90, 0.9, "#F2F5F8") + '<rect y="400" width="640" height="80" fill="#8E949A"/>'
    g += '<rect x="60" y="260" width="520" height="140" fill="#C9A86A"/>' + "".join(f'<rect x="{x}" y="290" width="18" height="70" rx="8" fill="#8E7448"/>' for x in range(80, 570, 40))
    g += ('<rect x="270" y="90" width="100" height="310" fill="#C9A86A"/><rect x="262" y="150" width="116" height="110" fill="#B89458"/>'
          '<circle cx="320" cy="205" r="42" fill="#F3EBD8" stroke="#3A2E26" stroke-width="5"/><line x1="320" y1="205" x2="320" y2="176" stroke="#1E1A17" stroke-width="5"/>'
          '<line x1="320" y1="205" x2="340" y2="212" stroke="#1E1A17" stroke-width="5"/><polygon points="262,90 320,20 378,90" fill="#5E5A48"/>')
    return g


def city_riyadh():
    g = sky("#B9DCF2", "#F1E6CE") + sun(520, 90, 36) + '<rect y="380" width="640" height="100" fill="#9AA3AD"/>'
    for x, h, c in ((40, 140, "#D8C29A"), (120, 200, "#E3D2B0"), (430, 170, "#D8C29A"), (520, 220, "#E3D2B0")):
        g += f'<rect x="{x}" y="{380-h}" width="80" height="{h}" fill="{c}"/>' + "".join(f'<rect x="{x+12+i*22}" y="{380-h+20+j*30}" width="12" height="16" fill="#9FC3D8"/>' for i in range(3) for j in range(h // 32))
    g += '<path d="M270,380 L290,120 Q320,60 350,120 L370,380 Z" fill="#7C8C9C"/><path d="M296,160 Q320,95 344,160 Z" fill="#CFE6F2"/>'
    return g


def city_algiers():
    g = sky("#BFE0F2") + '<path d="M0,250 Q200,170 400,230 T640,200 L640,330 L0,330 Z" fill="#9CB58A"/>'
    for k in range(22):
        x, y = 20 + (k * 61) % 600, 210 + (k * 37) % 90
        g += f'<rect x="{x}" y="{y}" width="40" height="30" fill="#FFFFFF" stroke="#D2DAE0" stroke-width="2"/><rect x="{x+14}" y="{y+10}" width="10" height="12" fill="#6FA8DC"/>'
    g += '<rect y="330" width="640" height="150" fill="#3E7EC0"/>' + "".join(f'<path d="M{x},{y} l50,0 l-10,16 l-32,0 Z" fill="#FFFFFF"/><line x1="{x+25}" y1="{y}" x2="{x+25}" y2="{y-40}" stroke="#5A6475" stroke-width="3"/>' for x, y in ((100, 400), (300, 430), (480, 390)))
    return g


def city_tunis():
    g = sky("#BFE0F2") + '<rect y="300" width="640" height="180" fill="#8DBE62"/>' + '<path d="M0,300 L640,300 L640,330 L0,330 Z" fill="#C9B18A"/>'
    for x, h in ((40, 140), (140, 100), (440, 120), (540, 150)):
        g += f'<rect x="{x}" y="{300-h}" width="80" height="{h}" fill="#F3EBD8"/>' + "".join(f'<rect x="{x+14+i*28}" y="{300-h+20+j*34}" width="16" height="20" rx="8" fill="#3E7EC0"/>' for i in range(2) for j in range(h // 40))
    g += '<rect x="260" y="160" width="120" height="140" fill="#FFFFFF"/><path d="M250,160 Q320,90 390,160 Z" fill="#FFFFFF"/><rect x="300" y="240" width="40" height="60" rx="20" fill="#3E7EC0"/>'
    g += "".join(leafy_tree(x, 420, 0.3) for x in (60, 200, 440, 580))
    return g


def city_khartoum():
    g = sky("#CFE6F2", "#F6E3B4") + sun(120, 90, 40) + '<rect y="300" width="640" height="180" fill="#E3C48B"/>'
    g += '<path d="M0,380 Q200,340 320,370 T640,350 L640,420 Q420,440 320,420 T0,430 Z" fill="#4F8FBF"/>'
    for x, h in ((330, 140), (420, 180), (520, 120)):
        g += f'<rect x="{x}" y="{300-h}" width="70" height="{h}" fill="#D8C29A"/>' + "".join(f'<rect x="{x+12+i*24}" y="{300-h+20+j*30}" width="12" height="16" fill="#9FC3D8"/>' for i in range(2) for j in range(h // 32))
    return g


def city_niger():
    g = sky("#F2DCB0", "#F7EBD2") + sun(520, 90, 44) + '<rect y="330" width="640" height="150" fill="#D9A85B"/>'
    g += '<path d="M220,330 L240,150 L300,150 L320,330 Z" fill="#B9763F"/>' + "".join(f'<line x1="{x}" y1="{y}" x2="{x+30}" y2="{y}" stroke="#7A4A26" stroke-width="5"/>' for x in (225, 285) for y in range(170, 320, 30))
    g += '<rect x="300" y="240" width="200" height="90" fill="#C9864A"/><rect x="380" y="280" width="40" height="50" rx="20" fill="#7A4A26"/>'
    g += '<path d="M80,330 Q70,260 90,230" stroke="#7A5534" stroke-width="8" fill="none"/><ellipse cx="90" cy="226" rx="50" ry="18" fill="#6E9B4A"/>'
    return g


def petra():
    return (sky("#F3D2A8") + '<rect width="640" height="480" fill="#C9805A"/><path d="M0,0 L640,0 L640,60 Q500,90 320,70 T0,80 Z" fill="#B46A46"/>'
            '<rect x="170" y="120" width="300" height="300" fill="#D99A72"/><rect x="190" y="230" width="260" height="20" fill="#C9805A"/>'
            + "".join(f'<rect x="{x}" y="250" width="22" height="170" fill="#E2AE88"/>' for x in (200, 250, 368, 418))
            + '<rect x="295" y="300" width="50" height="120" fill="#5A3426"/><path d="M190,230 L320,170 L450,230 Z" fill="#E2AE88"/>'
            + "".join(f'<rect x="{x}" y="130" width="18" height="90" fill="#E2AE88"/>' for x in (210, 300, 412)) + '<path d="M290,130 Q320,96 350,130 Z" fill="#E2AE88"/>'
            '<rect y="420" width="640" height="60" fill="#B46A46"/>')


CITY = {
    "london": lambda: big_ben(), "riyadh": city_riyadh, "makkah": lambda: kaaba_scene(), "madina": lambda: nabawi_scene(),
    "damascus": lambda: landmark("sy"), "algiers": city_algiers, "tunis": city_tunis, "cairo": lambda: landmark("eg"),
    "jordan": petra, "amman": petra, "niger": city_niger, "khartoum": city_khartoum, "pakistan": lambda: landmark("pk"), "saudi": city_riyadh,
}
LEVEL = {"london": 0.08, "riyadh": 0.55, "makkah": 0.85, "madina": 0.45, "damascus": 0.3, "algiers": 0.4, "tunis": 0.4, "cairo": 0.6,
         "jordan": 0.45, "niger": 0.85, "khartoum": 0.9, "pakistan": 0.2}


def city(k):
    return svg(CITY[k]() + badge_thermo(584, 380, LEVEL[k]))


# ---------------------------------------------------------------- prepositions: a ball and a box
def box(x=320, y=330, open_=False):
    g = (f'<g transform="translate({x},{y})"><path d="M-110,-60 L110,-60 L110,90 L-110,90 Z" fill="#D9A85B" stroke="#9C7436" stroke-width="5"/>'
         '<path d="M-110,-60 L-70,-100 L150,-100 L110,-60 Z" fill="#E8C08A" stroke="#9C7436" stroke-width="5"/><path d="M110,-60 L150,-100 L150,50 L110,90 Z" fill="#C4914A" stroke="#9C7436" stroke-width="5"/>')
    if open_:
        g += '<path d="M-70,-100 L150,-100 L110,-60 L-110,-60 Z" fill="#6B4A24"/><path d="M-110,-60 L-160,-120 L-120,-150 L-70,-100 Z" fill="#E8C08A" stroke="#9C7436" stroke-width="5"/>'
    return g + '</g>'


def ball(x, y, r=40):
    return (f'<g transform="translate({x},{y})"><circle r="{r}" fill="#FFFFFF" stroke="#1E1A17" stroke-width="4"/>'
            f'<polygon points="0,{-r*0.35} {r*0.33},{-r*0.1} {r*0.2},{r*0.3} {-r*0.2},{r*0.3} {-r*0.33},{-r*0.1}" fill="#1E1A17"/>'
            + "".join(f'<line x1="{r*0.35*math.cos(a):.0f}" y1="{r*0.35*math.sin(a):.0f}" x2="{r*math.cos(a):.0f}" y2="{r*math.sin(a):.0f}" stroke="#1E1A17" stroke-width="3"/>' for a in [-1.57 + i * 1.2566 for i in range(5)])
            + '</g>')


def prep(kind):
    bg = card("#EFE6D4") + '<rect y="420" width="640" height="60" fill="#C9B18A"/>'
    shadow = '<ellipse cx="340" cy="424" rx="170" ry="16" fill="#00000020"/>'
    b = {
        "on": (box(320, 330), ball(330, 190)),
        "under": ("", ""),
        "front": (box(320, 300), ball(300, 400, 46)),
        "behind": (ball(410, 214, 34), box(320, 330)),
        "right": (box(260, 330), ball(500, 380)),
        "left": (box(380, 330), ball(140, 380)),
        "in": (box(320, 330, True), ball(330, 250, 36) + '<path d="M-110,-60 L110,-60 L110,90 L-110,90 Z" fill="#D9A85B" stroke="#9C7436" stroke-width="5" transform="translate(320,330)"/>'),
    }[kind]
    if kind == "under":  # box raised on legs, ball beneath
        body = ('<rect x="200" y="300" width="14" height="120" fill="#7A5534"/><rect x="420" y="300" width="14" height="120" fill="#7A5534"/>'
                + box(320, 220) + ball(320, 380, 38))
        return svg(bg + body)
    return svg(bg + shadow + b[0] + b[1])


# ---------------------------------------------------------------- car and people
def car_scene(who):
    g = SKY + '<rect y="390" width="640" height="90" fill="#B9B2A4"/>'
    if who == "house":
        g += ('<rect x="150" y="120" width="340" height="270" fill="#E8C06A"/><polygon points="130,130 320,50 510,130" fill="#B2453B"/>'
              '<rect x="290" y="270" width="60" height="120" fill="#7A5534"/><rect x="190" y="180" width="70" height="60" fill="#BFDDEB"/><rect x="380" y="180" width="70" height="60" fill="#BFDDEB"/>')
    if who == "son":
        g += P('kid_b1', 470, 440, 0.55, 'wave', -1)
    g += car(320, 460, 0.8, "#E8B92E")
    if who == "daughter":
        g += ('<clipPath id="win"><polygon points="280,318 384,318 420,362 244,362"/></clipPath>'
              f'<g clip-path="url(#win)">{P("kid_g1", 330, 440, 0.32, "stand", 1)}</g>')
    if who == "father":
        g += P('father', 330, 520, 0.85, 'wave', 1)
    if who == "mother":
        g += P('mother', 90, 500, 0.8, 'stand', 1, turn=1)
    if who == "tree":
        g += leafy_tree(560, 420, 0.75)
    return svg(g)


# ---------------------------------------------------------------- vocabulary scenes
def rains():
    return svg(sky("#9AA7B4", "#C6CFD7") + cloud(140, 70, 1.2, "#7C8794") + cloud(470, 60, 1.1, "#8A95A1") + '<rect y="400" width="640" height="80" fill="#7FA36B"/>'
               + rain(70) + P('boy10', 320, 540, 1.1, 'hold', 1) + umbrella(320, 190, 1.1, "#3E7EC0"))


def umbrella(x, y, s=1.0, c="#1E1A17", pattern=False):
    g = f'<g transform="translate({x},{y}) scale({s})"><path d="M-150,40 Q-150,-90 0,-100 Q150,-90 150,40 Q125,22 100,40 Q75,22 50,40 Q25,22 0,40 Q-25,22 -50,40 Q-75,22 -100,40 Q-125,22 -150,40 Z" fill="{c}"/>'
    if pattern:
        g += '<path d="M0,-100 L-50,40 M0,-100 L50,40 M0,-100 L-110,40 M0,-100 L110,40" stroke="#FFFFFF" stroke-width="4" opacity=".6"/>'
    g += '<line x1="0" y1="-100" x2="0" y2="180" stroke="#5A4030" stroke-width="8"/><path d="M0,180 Q0,210 -26,210" stroke="#5A4030" stroke-width="8" fill="none"/></g>'
    return g


def warm():
    return svg('<rect width="640" height="480" fill="#3A2A20"/><rect x="140" y="120" width="360" height="300" rx="10" fill="#7A5534"/>'
               '<rect x="180" y="170" width="280" height="250" fill="#1E1410"/><path d="M220,420 Q230,300 280,330 Q300,240 330,300 Q360,220 380,330 Q420,300 420,420 Z" fill="#F09A28"/>'
               '<path d="M260,420 Q270,340 300,360 Q320,300 340,350 Q370,330 380,420 Z" fill="#F5C33B"/><rect x="200" y="400" width="240" height="20" rx="6" fill="#5A3A22"/>'
               '<circle cx="320" cy="300" r="240" fill="#F09A28" opacity=".12"/>' + tea(540, 440, 0.6))


def wet():
    drops = "".join(f'<path d="M{x},{y} q-8,14 0,20 q8,-6 0,-20 Z" fill="#7FA9CC"/>' for x, y in ((230, 200), (420, 230), (260, 330), (390, 360), (330, 260), (200, 420), (440, 430)))
    return svg('<rect width="640" height="480" fill="#D6E2EA"/><rect y="420" width="640" height="60" fill="#5B8DB0"/>' + P('boy10', 320, 560, 1.25, 'stand', 1)
               + '<path d="M230,230 L410,230 L420,480 L220,480 Z" fill="#5B8DB0" opacity=".25"/>' + drops)


def door_scene(out=True):
    g = WALL + floor("#C9B18A") + '<rect x="360" y="110" width="160" height="290" fill="#CFE6F2"/><rect x="360" y="110" width="160" height="290" fill="none" stroke="#7A5534" stroke-width="10"/>'
    g += '<path d="M520,110 L600,90 L600,420 L520,400 Z" fill="#8E5A32"/>'
    g += P('friend', 440 if out else 200, 520, 1.0, 'stand', 1, turn=1)
    return g


def goes_out():
    return svg(door_scene() + f'<path d="M540,300 L610,300" stroke="{GOLD}" stroke-width="12" stroke-linecap="round"/><path d="M590,280 L615,300 L590,320" stroke="{GOLD}" stroke-width="12" fill="none" stroke-linecap="round"/>')


def outside():
    return svg(sky("#BFD6E6") + '<rect y="280" width="640" height="200" fill="#5B8DB0"/><path d="M220,480 L260,360 Q320,330 400,350 L460,480 Z" fill="#6B6157"/>'
               + P('hassan', 330, 440, 0.6, 'stand', 1) + cloud(150, 100, 0.8))


def mall():
    g = '<rect width="640" height="480" fill="#EDE7DD"/><path d="M0,0 L640,0 L640,40 L0,40 Z" fill="#CFE6F2"/>'
    g += "".join(f'<path d="M{x},0 Q{x+40},40 {x+80},0" stroke="#FFFFFF" stroke-width="6" fill="none"/>' for x in range(0, 640, 80))
    for row, y in enumerate((70, 220)):
        g += f'<rect x="0" y="{y+120}" width="640" height="16" fill="#B9B2A4"/><rect x="0" y="{y+136}" width="640" height="6" fill="#9AA3AD"/>'
        for i in range(5):
            x = 20 + i * 126
            c = ["#C8323C", "#2E5E8C", "#2E8B57", "#E8B92E", "#7B5EA7"][(i + row) % 5]
            g += f'<rect x="{x}" y="{y}" width="110" height="120" fill="#F7F4EC" stroke="#D2C8B4" stroke-width="3"/><rect x="{x}" y="{y}" width="110" height="20" fill="{c}"/>'
    g += '<rect y="370" width="640" height="110" fill="#D8CFC0"/>'
    g += P('shopper_f', 220, 520, 0.6, 'stand', 1, turn=1) + P('friend', 420, 520, 0.6, 'stand', -1, turn=-1)
    return svg(g)


def weather_icon():
    return svg(sky("#9FD2F0") + sun(220, 200, 70) + cloud(380, 230, 1.4) + rain(16, 4, 310, 480, 270, 420) + '<rect y="420" width="640" height="60" fill="#8DBE62"/>')


def timeline():
    g = card("#F3EBD8") + f'<line x1="90" y1="260" x2="550" y2="260" stroke="#9AA3AD" stroke-width="10" stroke-linecap="round"/>'
    for x, w, on in ((110, "أَمْسِ", False), (320, "اليَوْمَ", False), (530, "غَدًا", True)):
        g += f'<rect x="{x-24}" y="236" width="48" height="48" rx="8" fill="{GOLD if on else "#3A3F4A"}"/>' + T_(x, 200, w, 40 if on else 30, "#1E1A17" if on else "#6B6B6B")
    g += f'<path d="M500,330 L530,300 L560,330" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return svg(g)


def stays():
    from home import sofa
    return svg(room('living') + sofa(320, 420, 1.1) + P('father', 320, 470, 0.95, 'stand', 1) + '<rect x="200" y="380" width="240" height="40" fill="#4D5B6A"/>')


def left_behind():
    return svg(SKY + PAVE + '<rect x="120" y="330" width="200" height="16" rx="6" fill="#8E5A32"/><rect x="134" y="346" width="10" height="54" fill="#5A4030"/><rect x="296" y="346" width="10" height="54" fill="#5A4030"/>'
               + f'<g transform="translate(190,320) rotate(-70)">{umbrella(0, 0, 0.5, "#1E1A17", True)}</g>' + P('khalid10', 480, 520, 1.0, 'stand', 1, turn=1)
               + f'<path d="M560,300 L620,300" stroke="{GOLD}" stroke-width="10" stroke-linecap="round"/>')


def hot():
    return svg(sky("#F7C56B", "#F9E7BE") + sun(320, 160, 80) + dunes() + thermo(540, 300, 0.45, 0.9))


def cold():
    return svg(sky("#B8D2E6", "#E9F1F7") + '<path d="M0,300 L80,240 L150,290 L230,220 L320,300 L420,230 L520,290 L640,240 L640,480 L0,480 Z" fill="#E9F1F7"/>'
               '<path d="M80,240 L120,300 M230,220 L270,300 M420,230 L470,300" stroke="#B8D2E6" stroke-width="6"/>' + snow(40) + thermo(540, 300, 0.45, 0.1, temp_c="#2E8BC0"))


def mild():
    return svg(sky("#BFE0F2") + '<rect y="260" width="640" height="220" fill="#3E7EC0"/><path d="M0,260 L640,260 L640,300 Q320,290 0,300 Z" fill="#6FA8DC"/>'
               + "".join(pine(x, 270, 0.55, "#3E6E4A") for x in (40, 110, 180, 260)) + leafy_tree(520, 270, 0.6, "#C9A04A", "#E2B85A")
               + thermo(560, 350, 0.35, 0.5, temp_c="#E98A2B"))


def speaks(who="hassan"):
    phone = '<rect x="360" y="230" width="44" height="80" rx="8" fill="#2A2620" transform="rotate(-20 382 270)"/>'
    return svg('<rect width="640" height="480" fill="#E6EEF0"/>' + P(who, 320, 640, 1.55, 'stand', 1, turn=1) + phone
               + f'<path d="M430,180 q20,20 0,40 M450,165 q34,35 0,70" stroke="{GOLD}" stroke-width="6" fill="none" stroke-linecap="round"/>')


def temp():
    return svg(card("#EFE6D4") + thermo(320, 230, 1.0, 0.55) + T_(450, 140, "°٢٠", 54, "#1E1A17"))


def below_zero():
    return svg('<rect width="640" height="480" fill="#C9DCEB"/><rect x="0" y="0" width="300" height="480" fill="#B86A3C"/>'
               + "".join(f'<rect x="{x}" y="{y}" width="90" height="36" fill="#A65A30" stroke="#8E4A26" stroke-width="3"/>' for x in (0, 100, 200) for y in range(10, 480, 44))
               + thermo(440, 220, 1.0, 0.18, zero=True, temp_c="#2E8BC0"))


def spends():
    g = '<rect width="640" height="480" fill="#E3E8EC"/><rect y="360" width="640" height="120" fill="#B9C2CA"/>'
    g += "".join(f'<rect x="{x}" y="60" width="120" height="200" fill="#CFE6F2" stroke="#FFFFFF" stroke-width="6"/>' for x in (20, 170, 320, 470))
    g += plane(330, 150, 0.4)
    g += P('father', 180, 520, 0.7, 'stand', 1, turn=1) + P('mother', 300, 520, 0.68, 'stand', 1, turn=1) + P('kid_b1', 400, 520, 0.5, 'wave', 1) + suitcase(500, 470, 1.0)
    return svg(g)


def comes():
    return svg(door_scene(False) + P('khalid10', 450, 520, 0.95, 'wave', -1, turn=-1) + P('hazim', 200, 520, 0.95, 'wave', 1, turn=1))


def brings():
    case = '<rect x="300" y="400" width="150" height="100" rx="10" fill="#E6E2DA" stroke="#9AA3AD" stroke-width="4"/><path d="M350,400 L350,385 L400,385 L400,400" stroke="#5A6475" stroke-width="6" fill="none"/>'
    return svg(WALL + floor() + P('hassan', 300, 560, 1.15, 'stand', 1, turn=1) + case)


def tent(x=320, y=400, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-220,0 L-200,-150 L0,-210 L200,-150 L220,0 Z" fill="#F7F4EC" stroke="#C9C2B4" stroke-width="5"/>'
            '<path d="M-200,-150 L0,-210 L200,-150 Q0,-130 -200,-150 Z" fill="#E8E2D2"/>'
            + "".join(f'<rect x="{x0}" y="-110" width="44" height="70" rx="22" fill="#9AA3AD"/>' for x0 in (-170, -100, 56, 126))
            + '<path d="M-30,0 L-30,-90 Q0,-120 30,-90 L30,0 Z" fill="#9AA3AD"/></g>')


def tent_scene():
    return svg(sky("#9FD2F0") + cloud(500, 90, 0.8) + '<rect y="380" width="640" height="100" fill="#7FB55A"/>' + tent(320, 420, 1.1))


def beach_scene():
    return svg(sky("#8EC3EA") + '<rect y="230" width="640" height="100" fill="#2E9BC6"/><path d="M0,300 Q160,280 320,300 T640,290 L640,480 L0,480 Z" fill="#EBD9AE"/>'
               + '<path d="M0,330 Q200,360 420,330 T640,350 L640,480 L0,480 Z" fill="#4E8A3C"/>' + "".join(leafy_tree(x, 460, 0.35) for x in (80, 200, 520)))


def desert():
    return svg(sky("#9FD2F0", "#EAF4FA") + cloud(500, 90, 0.9) + dunes())


def coldn():
    scarf = '<path d="M262,336 L378,336 L378,362 L262,362 Z" fill="#C8323C"/><rect x="340" y="350" width="26" height="80" fill="#C8323C"/>'
    return svg(sky("#C9DCEB", "#EEF4F8") + '<rect y="400" width="640" height="80" fill="#FFFFFF"/>' + snow(60, 9) + P('salih', 320, 560, 1.1, 'stand', 1) + scarf)


def heat():
    sweat = "".join(f'<path d="M{x},{y} q-6,12 0,16 q6,-4 0,-16 Z" fill="#7FA9CC"/>' for x, y in ((260, 190), (380, 210), (300, 160)))
    return svg(sky("#F7C56B", "#F9E7BE") + sun(540, 90, 54) + '<rect y="400" width="640" height="80" fill="#E3C48B"/>' + P('ahmad', 320, 560, 1.1, 'stand', 1) + sweat)


# ---------------------------------------------------------------- pairs of things
def pair(a, b):
    return svg(card("#EFE6D4") + a + b)


def calendar_set():
    g = card("#F3EBD8")
    g += calendar("يَوْم", "١", False, 110, 260, 0.5) + calendar("أُسْبوع", "٧", False, 250, 260, 0.6) + calendar("شَهْر", "٣٠", False, 400, 260, 0.7) + calendar("سَنَة", "١٢", True, 545, 260, 0.55)
    return svg(g)


def split(left, right, cap_l="", cap_r=""):
    """Two scenes side by side (each scaled to half), each given as a full <svg>."""
    def half(svgtxt, x):
        inner = svgtxt[svgtxt.find('>') + 1:svgtxt.rfind('</svg>')]
        return f'<g transform="translate({x},125) scale(.48)"><clipPath id="c{x}"><rect width="640" height="480" rx="24"/></clipPath><g clip-path="url(#c{x})">{inner}</g></g>'
    caps = (T_(171, 440, cap_l, 26) if cap_l else "") + (T_(469, 440, cap_r, 26) if cap_r else "")
    return svg('<rect width="640" height="480" fill="#F3EBD8"/>' + half(left, 18) + half(right, 316) + caps)
