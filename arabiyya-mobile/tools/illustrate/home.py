"""Home objects and places (Unit 3 onward): houses, buildings, rooms, furniture, appliances."""
from kit import *  # noqa: F401,F403
from kit import card, floor, person, svg, room, GOLD, GOLD2, CREAM, BLACK, W, H

SKY = '<rect width="640" height="480" fill="#CFE6F2"/>'
GRASS = '<rect y="400" width="640" height="80" fill="#8DBE62"/>'
PAVE = '<rect y="400" width="640" height="80" fill="#CDBB9A"/>'
WALL = '<rect width="640" height="480" fill="#EFE6D4"/>'


def num_plate(x, y, n, w=54):
    return (f'<rect x="{x-w/2}" y="{y-26}" width="{w}" height="46" rx="8" fill="#1E3A5F" stroke="#FFFFFF" stroke-width="3"/>'
            f'<text x="{x}" y="{y+10}" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="32" fill="#FFFFFF">{n}</text>')


def palm(x, y=400, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-6,0 Q-14,-90 4,-170 L14,-170 Q0,-90 8,0 Z" fill="#8A6A44"/>'
            + "".join(f'<path d="M8,-170 Q{dx*0.6},{-200+dy*0.4} {dx},{-170+dy}" stroke="#5F8C40" stroke-width="14" fill="none" stroke-linecap="round"/>'
                      for dx, dy in ((-90, 10), (-70, -40), (90, 10), (70, -40), (0, -60)))
            + '</g>')


def house(n=None, bg=True):
    g = (SKY + GRASS + palm(80) + palm(560, s=0.85) if bg else "") + (
        '<rect x="170" y="210" width="300" height="190" fill="#F3EBD8"/><path d="M150,215 L320,110 L490,215 Z" fill="#B2453B"/>'
        '<rect x="295" y="300" width="56" height="100" rx="4" fill="#7A5534"/><circle cx="340" cy="352" r="5" fill="#D4A437"/>'
        '<rect x="195" y="250" width="70" height="60" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="6"/>'
        '<rect x="380" y="250" width="70" height="60" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="6"/>'
        '<rect x="160" y="395" width="320" height="10" fill="#C9B18A"/>')
    if n:
        g += num_plate(323, 280, n, 44)
    return g


def building(floors=5, mark=None, n_label=None, bg=True):
    """Apartment block, floor 1 at the bottom. mark = floor number to highlight."""
    fh = min(56, 300 // floors)
    top = 400 - fh * floors - 20
    g = [SKY + PAVE if bg else "", f'<rect x="190" y="{top}" width="260" height="{400-top}" fill="#D8C29A"/>',
         f'<rect x="180" y="{top-10}" width="280" height="14" fill="#B8873A"/>']
    for i in range(floors):
        y = 400 - 20 - fh * (i + 1)
        if mark == i + 1:
            g.append(f'<rect x="184" y="{y}" width="272" height="{fh}" fill="{GOLD2}" opacity=".85"/>')
        for x in (210, 280, 350):
            g.append(f'<rect x="{x}" y="{y+fh*0.2}" width="48" height="{fh*0.6}" fill="#9FB7C4" stroke="#FFFFFF" stroke-width="3"/>')
        g.append(f'<rect x="410" y="{y+fh*0.2}" width="26" height="{fh*0.6}" fill="#9FB7C4" stroke="#FFFFFF" stroke-width="3"/>')
    g.append('<rect x="292" y="360" width="56" height="40" fill="#7A5534"/>')
    if mark:
        y = 400 - 20 - fh * mark + fh / 2
        g.append(f'<path d="M560,{y} L470,{y}" stroke="{BLACK}" stroke-width="6" marker-end=""/><path d="M470,{y-14} L452,{y} L470,{y+14} Z" fill="{BLACK}"/>')
        g.append(num_plate(585, y + 4, n_label or ["", "١", "٢", "٣", "٤", "٥", "٦", "٧"][mark]))
    return "".join(g)


def door(n=None, open_=False, x=240, colour="#7A5534"):
    g = (f'<rect x="{x-20}" y="70" width="200" height="330" fill="#B8A88C"/>'
         + (f'<rect x="{x}" y="90" width="160" height="310" fill="#F2D98A"/><path d="M{x},90 L{x+60},110 L{x+60},380 L{x},400 Z" fill="{colour}"/>' if open_ else
            f'<rect x="{x}" y="90" width="160" height="310" fill="{colour}"/><rect x="{x+20}" y="110" width="120" height="120" rx="6" fill="none" stroke="#5E3F25" stroke-width="5"/>'
            f'<rect x="{x+20}" y="250" width="120" height="120" rx="6" fill="none" stroke="#5E3F25" stroke-width="5"/><circle cx="{x+138}" cy="250" r="8" fill="{GOLD}"/>'))
    if n:
        g += num_plate(x + 260, 160, n)
    return g


def corridor():
    g = [WALL, '<path d="M0,480 L240,300 L400,300 L640,480 Z" fill="#C9B18A"/>', '<rect x="240" y="120" width="160" height="180" fill="#E3D6BD"/>',
         '<path d="M0,0 L240,120 L240,300 L0,480 Z" fill="#E8DCC4"/><path d="M640,0 L400,120 L400,300 L640,480 Z" fill="#E8DCC4"/>']
    for x0, x1, s in ((40, 120, -1), (150, 200, -1)):
        g.append(f'<path d="M{x0},{170+x0*0.3} L{x1},{170+x1*0.45} L{x1},{360-x1*0.2} L{x0},{420-x0*0.4} Z" fill="#7A5534"/>')
    for x0, x1 in ((600, 520), (490, 440)):
        g.append(f'<path d="M{x0},{170+(640-x0)*0.3} L{x1},{170+(640-x1)*0.45} L{x1},{360-(640-x1)*0.2} L{x0},{420-(640-x0)*0.4} Z" fill="#7A5534"/>')
    g.append('<rect x="295" y="170" width="50" height="130" fill="#7A5534"/>')
    return "".join(g)


# ---------------------------------------------------------------- furniture and appliances
def armchair(x=320, y=400, s=1.0, c="#8C3B2E"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-200" width="220" height="150" rx="40" fill="{c}"/>'
            f'<rect x="-140" y="-120" width="60" height="110" rx="24" fill="{_d(c)}"/><rect x="80" y="-120" width="60" height="110" rx="24" fill="{_d(c)}"/>'
            f'<rect x="-90" y="-80" width="180" height="60" rx="16" fill="#E8DCC4"/><rect x="-120" y="-20" width="240" height="20" rx="6" fill="{_d(c)}"/>'
            '<rect x="-110" y="0" width="12" height="20" fill="#3A2A1E"/><rect x="98" y="0" width="12" height="20" fill="#3A2A1E"/></g>')


def _d(c):
    from art import _shade
    return _shade(c, 0.8)


def sofa(x=320, y=400, s=1.0, c="#4D5B6A"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-170" y="-150" width="340" height="90" rx="26" fill="{_d(c)}"/>'
            f'<rect x="-190" y="-80" width="380" height="70" rx="22" fill="{c}"/><rect x="-200" y="-110" width="50" height="110" rx="20" fill="{_d(c)}"/>'
            f'<rect x="150" y="-110" width="50" height="110" rx="20" fill="{_d(c)}"/><rect x="-120" y="-130" width="60" height="50" rx="12" fill="{GOLD2}"/>'
            '<rect x="70" y="-130" width="60" height="50" rx="12" fill="#C96A5A"/></g>')


def lamp(x, y=400, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-30" y="-100" width="60" height="100" fill="#7A5534"/>'
            '<rect x="-6" y="-160" width="12" height="60" fill="#B8873A"/><path d="M-40,-160 L40,-160 L26,-215 L-26,-215 Z" fill="#F2D98A"/>'
            '<ellipse cx="0" cy="-170" rx="70" ry="50" fill="#F2D98A" opacity=".25"/></g>')


def rug(x=320, y=330, w=360, h=150):
    return (f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="6" fill="#9C2F2F"/>'
            f'<rect x="{x-w/2+14}" y="{y-h/2+14}" width="{w-28}" height="{h-28}" fill="none" stroke="{GOLD}" stroke-width="6"/>'
            f'<path d="M{x},{y-h/2+30} L{x+w*0.22},{y} L{x},{y+h/2-30} L{x-w*0.22},{y} Z" fill="#1F3A5F"/>'
            f'<path d="M{x},{y-h/2+50} L{x+w*0.12},{y} L{x},{y+h/2-50} L{x-w*0.12},{y} Z" fill="{GOLD}"/>'
            + "".join(f'<line x1="{x-w/2+i}" y1="{y-h/2}" x2="{x-w/2+i}" y2="{y-h/2-12}" stroke="#E8DCC4" stroke-width="3"/>'
                      f'<line x1="{x-w/2+i}" y1="{y+h/2}" x2="{x-w/2+i}" y2="{y+h/2+12}" stroke="#E8DCC4" stroke-width="3"/>' for i in range(8, int(w), 16)))


def curtain(x=320, w=300, top=70, bottom=400):
    g = [f'<rect x="{x-w/2+30}" y="{top+20}" width="{w-60}" height="{bottom-top-60}" fill="#CFE3EE"/>',
         f'<rect x="{x-w/2-20}" y="{top}" width="{w+40}" height="12" rx="6" fill="{GOLD}"/>']
    for side in (-1, 1):
        ex = x + side * w / 2
        g.append(f'<path d="M{ex},{top+10} L{x+side*20},{top+10} Q{x+side*70},{(top+bottom)/2} {ex - side*30},{bottom} L{ex+side*10},{bottom} Z" fill="#C9A77A"/>')
        for k in (0.25, 0.5, 0.75):
            lx = ex - side * (w / 2 - 20) * k
            g.append(f'<path d="M{lx},{top+14} Q{lx+side*20},{(top+bottom)/2} {lx+side*10},{bottom-6}" stroke="#A8865A" stroke-width="3" fill="none"/>')
    return "".join(g)


def bed(x=320, y=400, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-230" width="400" height="150" rx="14" fill="#5E3F25"/>'
            '<rect x="-210" y="-100" width="420" height="80" rx="10" fill="#FFFFFF"/><rect x="-210" y="-70" width="420" height="60" rx="8" fill="#B2453B"/>'
            '<rect x="-180" y="-140" width="140" height="50" rx="20" fill="#F3EBD8"/><rect x="40" y="-140" width="140" height="50" rx="20" fill="#F3EBD8"/>'
            '<rect x="-210" y="-14" width="420" height="16" fill="#5E3F25"/><rect x="-200" y="0" width="14" height="20" fill="#3A2A1E"/><rect x="186" y="0" width="14" height="20" fill="#3A2A1E"/></g>')


def fridge(x=320, y=400, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-320" width="160" height="320" rx="14" fill="#E6EBEE" stroke="#A9B3BA" stroke-width="4"/>'
            '<line x1="-80" y1="-210" x2="80" y2="-210" stroke="#A9B3BA" stroke-width="4"/>'
            '<rect x="50" y="-290" width="10" height="60" rx="5" fill="#8A949C"/><rect x="50" y="-190" width="10" height="90" rx="5" fill="#8A949C"/></g>')


def oven(x=320, y=360, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-180" width="300" height="180" rx="14" fill="#E6EBEE" stroke="#8A949C" stroke-width="4"/>'
            '<rect x="-130" y="-150" width="190" height="120" rx="8" fill="#2A2620"/><rect x="-120" y="-140" width="170" height="100" rx="6" fill="#4A3A2A"/>'
            '<ellipse cx="-35" cy="-70" rx="50" ry="16" fill="#C9783B"/>'
            + "".join(f'<circle cx="105" cy="{cy}" r="16" fill="#3A3F4A"/>' for cy in (-140, -95, -50))
            + '<rect x="-140" y="0" width="20" height="14" fill="#3A3F4A"/><rect x="120" y="0" width="20" height="14" fill="#3A3F4A"/></g>')


def heater(x=320, y=90, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="0" width="180" height="250" rx="70" fill="#F7F7F5" stroke="#C9D3D6" stroke-width="4"/>'
            '<rect x="-40" y="190" width="80" height="22" rx="6" fill="#C8323C"/><circle cx="0" cy="201" r="7" fill="#FFFFFF"/>'
            '<rect x="-46" y="248" width="12" height="50" fill="#9AA3AD"/><rect x="34" y="248" width="12" height="50" fill="#9AA3AD"/></g>')


def mirror(x=320, y=230, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-160" width="220" height="300" rx="20" fill="{GOLD}"/>'
            '<rect x="-90" y="-140" width="180" height="260" rx="12" fill="#D6E7EF"/><path d="M-60,-110 L-20,-110 L-80,40 L-90,40 Z" fill="#FFFFFF" opacity=".7"/>'
            '<path d="M30,-120 L50,-120 L-10,60 L-30,60 Z" fill="#FFFFFF" opacity=".5"/></g>')


def table(x=320, y=400, w=200):
    return (f'<rect x="{x-w/2}" y="{y-90}" width="{w}" height="16" rx="4" fill="#7A5534"/>'
            f'<rect x="{x-w/2+10}" y="{y-74}" width="12" height="74" fill="#5E3F25"/><rect x="{x+w/2-22}" y="{y-74}" width="12" height="74" fill="#5E3F25"/>')


# ---------------------------------------------------------------- rooms
def living():
    return (WALL + floor() + '<rect x="400" y="60" width="180" height="160" rx="6" fill="#CFE3EE" stroke="#FFFFFF" stroke-width="8"/>'
            + rug(320, 430, 380, 80) + sofa(250, 400, 0.85) + armchair(520, 405, 0.6) + lamp(70, 400, 0.9)
            + '<rect x="210" y="70" width="120" height="86" rx="4" fill="#D4A437"/><rect x="218" y="78" width="104" height="70" fill="#F3EBD8"/>'
            '<path d="M230,138 L262,104 L284,126 L306,98 L312,138 Z" fill="#B8873A"/>')


def bedroom():
    return (f'<rect width="640" height="480" fill="#E9DCCB"/>' + floor("#B89A74") + lamp(80, 400, 0.8) + lamp(560, 400, 0.8)
            + bed(320, 420, 0.95) + '<rect x="250" y="40" width="140" height="90" rx="4" fill="#D4A437"/><rect x="258" y="48" width="124" height="74" fill="#BFDDEB"/>')


def kitchen():
    return ('<rect width="640" height="480" fill="#F1ECE2"/>' + floor("#B9AE9C", 410)
            + '<rect x="20" y="60" width="380" height="110" rx="6" fill="#FFFFFF" stroke="#D5CFC4" stroke-width="4"/>'
            + "".join(f'<line x1="{x}" y1="60" x2="{x}" y2="170" stroke="#D5CFC4" stroke-width="4"/>' for x in (115, 210, 305))
            + '<rect x="20" y="270" width="380" height="140" fill="#FFFFFF" stroke="#D5CFC4" stroke-width="4"/><rect x="14" y="256" width="392" height="18" fill="#8A7A66"/>'
            + "".join(f'<line x1="{x}" y1="270" x2="{x}" y2="410" stroke="#D5CFC4" stroke-width="4"/>' for x in (115, 210, 305))
            + '<rect x="130" y="210" width="50" height="46" rx="6" fill="#C8323C"/><path d="M240,256 L240,224 Q240,210 258,210 L270,210" stroke="#9AA3AD" stroke-width="7" fill="none"/>'
            + fridge(510, 410, 0.95))


def bathroom_full():
    return bathroom() + mirror(320, 140, 0.5)


def furniture():
    return WALL + floor() + sofa(230, 400, 0.75) + armchair(500, 400, 0.6) + table(370, 430, 150) + lamp(600, 400, 0.7) + lamp(60, 400, 0.7)


def shop():
    return ('<rect width="640" height="480" fill="#EDE3D0"/>' + floor("#BFA67E")
            + '<rect x="0" y="40" width="640" height="56" fill="#1E1A17"/>'
            + f'<text x="320" y="80" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="32" fill="{GOLD2}">أَثاث</text>'
            + armchair(110, 400, 0.45) + lamp(590, 400, 0.6) + '<rect x="200" y="120" width="70" height="40" rx="4" fill="#D4A437"/>')


def plan():
    g = ['<rect width="640" height="480" fill="#F3EBD8"/><rect x="60" y="40" width="520" height="400" fill="#FFFFFF" stroke="#2A2620" stroke-width="10"/>',
         '<line x1="300" y1="40" x2="300" y2="260" stroke="#2A2620" stroke-width="8"/><line x1="60" y1="260" x2="580" y2="260" stroke="#2A2620" stroke-width="8"/>',
         '<line x1="420" y1="260" x2="420" y2="440" stroke="#2A2620" stroke-width="8"/><line x1="200" y1="260" x2="200" y2="440" stroke="#2A2620" stroke-width="8"/>',
         '<rect x="230" y="254" width="40" height="14" fill="#FFFFFF"/><rect x="340" y="254" width="40" height="14" fill="#FFFFFF"/><rect x="440" y="254" width="40" height="14" fill="#FFFFFF"/>']
    # bed, sofa, bath, oven icons
    g.append('<rect x="340" y="90" width="120" height="140" rx="8" fill="#B2453B"/><rect x="350" y="96" width="44" height="26" rx="8" fill="#F3EBD8"/><rect x="406" y="96" width="44" height="26" rx="8" fill="#F3EBD8"/>')
    g.append('<rect x="90" y="190" width="180" height="50" rx="14" fill="#4D5B6A"/><rect x="140" y="110" width="80" height="50" rx="6" fill="#9C2F2F"/>')
    g.append('<ellipse cx="500" cy="350" rx="50" ry="30" fill="#BFDDEB" stroke="#9AA3AD" stroke-width="4"/><rect x="80" y="290" width="100" height="40" fill="#E6EBEE" stroke="#8A949C" stroke-width="4"/>')
    g.append('<rect x="230" y="300" width="160" height="110" rx="10" fill="#EFE6D4"/>')
    return "".join(g)


def street_sign(text="حَيُّ المَطارِ"):
    return ('<rect width="640" height="480" fill="#E3D2B0"/><rect x="380" y="60" width="200" height="340" rx="90" fill="#B89A74"/>'
            '<rect x="400" y="140" width="160" height="260" rx="70" fill="#7A5534"/><rect x="60" y="80" width="200" height="140" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="8"/>'
            + PAVE + '<rect x="40" y="250" width="300" height="90" rx="10" fill="#1E3A5F" stroke="#FFFFFF" stroke-width="5"/>'
            + f'<text x="190" y="308" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="40" fill="#FFFFFF">{text}</text>')


def airport():
    return (SKY + '<rect y="380" width="640" height="100" fill="#9AA3AD"/><rect x="0" y="420" width="640" height="8" fill="#FFFFFF" opacity=".6"/>'
            '<rect x="470" y="170" width="40" height="210" fill="#D8C29A"/><path d="M440,170 L540,170 L525,120 L455,120 Z" fill="#3E6E9E"/>'
            '<rect x="40" y="300" width="380" height="80" fill="#E3D2B0"/><rect x="40" y="300" width="380" height="24" fill="#3E6E9E"/>'
            '<g transform="translate(250,170) rotate(-12)"><rect x="-150" y="-16" width="300" height="32" rx="16" fill="#FFFFFF"/>'
            '<path d="M-20,0 L-70,-90 L-40,-90 L40,0 Z" fill="#DCE3E8"/><path d="M-20,0 L-70,90 L-40,90 L40,0 Z" fill="#C9D3D6"/>'
            '<path d="M-140,-10 L-170,-60 L-150,-60 L-110,-10 Z" fill="#B2453B"/><circle cx="130" cy="-4" r="6" fill="#3E6E9E"/></g>')


def university():
    cols = "".join(f'<rect x="{x}" y="200" width="26" height="170" fill="#FFFFFF"/>' for x in (180, 240, 300, 360, 420))
    return (SKY + GRASS + '<rect x="150" y="190" width="340" height="190" fill="#E8DCC4"/><path d="M130,195 L320,110 L510,195 Z" fill="#D8C29A"/>'
            + cols + '<rect x="140" y="370" width="360" height="16" fill="#C9B18A"/>'
            '<g transform="translate(320,150)"><path d="M-40,0 L0,-18 L40,0 L0,18 Z" fill="#1E1A17"/><rect x="-20" y="4" width="40" height="16" fill="#1E1A17"/>'
            f'<line x1="30" y1="2" x2="34" y2="26" stroke="{GOLD}" stroke-width="3"/></g>')


def district():
    houses = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{400-y}" fill="{c}"/><path d="M{x-8},{y+4} L{x+w/2},{y-40} L{x+w+8},{y+4} Z" fill="#B2453B"/>'
                     f'<rect x="{x+w/2-14}" y="{400-50}" width="28" height="50" fill="#7A5534"/>'
                     for x, y, w, c in ((30, 250, 120, "#F3EBD8"), (190, 220, 110, "#E8DCC4"), (340, 260, 120, "#F3EBD8"), (500, 230, 110, "#E8DCC4")))
    return SKY + houses + '<rect y="400" width="640" height="80" fill="#9AA3AD"/><rect y="436" width="640" height="6" fill="#FFFFFF" opacity=".7"/>' + palm(170, 400, 0.6) + palm(480, 400, 0.55)


def sparkle(x, y, r=18):
    return f'<path d="M{x},{y-r} L{x+r*0.3},{y-r*0.3} L{x+r},{y} L{x+r*0.3},{y+r*0.3} L{x},{y+r} L{x-r*0.3},{y+r*0.3} L{x-r},{y} L{x-r*0.3},{y-r*0.3} Z" fill="{GOLD2}"/>'
