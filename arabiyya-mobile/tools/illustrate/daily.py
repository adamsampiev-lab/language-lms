"""Daily-life objects and scenes (Unit 4 onward): clocks, transport, chores, media, sleep."""
from home import *  # noqa: F401,F403
from home import person, svg, room, floor, card, GOLD, GOLD2, CREAM, BLACK, WALL, SKY, PAVE, GRASS
from kit import musalla, mosque, quran, sink_scene, CAST

CAST.update({
    "tariq": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="none"),
    "tahir": dict(g="m", skin="l", top="thobe", cloth="#F3EBD8", hair="black", beard="none"),
    "latifa": dict(g="f", skin="l", top="dress", cloth="#3E6E9E", hijab="#E7D9C0"),
    "faisal": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
    "adil": dict(g="m", skin="l", top="sweater", cloth="#5D6E7F", hair="black", beard="short"),
    "dad": dict(g="m", skin="l", top="shirt", cloth="#E8E2D2", hair="grey", beard="none"),
})

AR_DIG = "٠١٢٣٤٥٦٧٨٩"


def ar(n):
    return "".join(AR_DIG[int(c)] for c in str(n))


def clock(cx=320, cy=230, r=150, h=7, m=0, bells=False):
    import math
    g = []
    if bells:
        g.append(f'<circle cx="{cx-r*0.7}" cy="{cy-r*0.85}" r="{r*0.3}" fill="{GOLD}"/><circle cx="{cx+r*0.7}" cy="{cy-r*0.85}" r="{r*0.3}" fill="{GOLD}"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r+10}" fill="{GOLD}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF"/>')
    for k in range(1, 13):
        a = math.radians(k * 30 - 90)
        g.append(f'<text x="{cx + math.cos(a)*r*0.78:.0f}" y="{cy + math.sin(a)*r*0.78 + r*0.08:.0f}" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="{r*0.2:.0f}" fill="{"#2E6FB0" if k % 3 == 0 else "#15120D"}">{ar(k)}</text>')
    ha = math.radians((h % 12) * 30 + m * 0.5 - 90)
    ma = math.radians(m * 6 - 90)
    g.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(ha)*r*0.5:.0f}" y2="{cy + math.sin(ha)*r*0.5:.0f}" stroke="#15120D" stroke-width="{r*0.07:.0f}" stroke-linecap="round"/>')
    g.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(ma)*r*0.75:.0f}" y2="{cy + math.sin(ma)*r*0.75:.0f}" stroke="#15120D" stroke-width="{r*0.04:.0f}" stroke-linecap="round"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.06:.0f}" fill="#C8323C"/>')
    return "".join(g)


def clock_card(h):
    return card() + clock(320, 240, 170, h)


def corner_clock(h):
    return clock(560, 80, 62, h)


def bus(x=320, y=400, s=1.0, school=True):
    c = "#F2B630" if school else "#E6EBEE"
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-230" y="-220" width="460" height="190" rx="24" fill="{c}"/>'
            + "".join(f'<rect x="{-210 + i*80}" y="-200" width="62" height="60" rx="6" fill="#BFDDEB"/>' for i in range(5))
            + f'<rect x="-230" y="-120" width="460" height="10" fill="#15120D" opacity=".6"/><rect x="150" y="-120" width="60" height="90" fill="#BFDDEB" stroke="#15120D" stroke-width="3"/>'
            + '<circle cx="-140" cy="-30" r="36" fill="#2A2620"/><circle cx="-140" cy="-30" r="14" fill="#9AA3AD"/>'
              '<circle cx="140" cy="-30" r="36" fill="#2A2620"/><circle cx="140" cy="-30" r="14" fill="#9AA3AD"/>'
            + ('<rect x="-150" y="-260" width="300" height="40" rx="8" fill="#15120D"/>'
               f'<text x="0" y="-231" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="26" fill="{GOLD2}">حافِلَةُ المَدْرَسَةِ</text>' if school else '')
            + '</g>')


def car(x=320, y=400, s=1.0, c="#B9C2CA"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-220,-40 L-200,-110 L-110,-120 L-60,-190 L90,-190 L150,-120 L215,-105 L225,-40 Z" fill="{c}"/>'
            '<path d="M-50,-178 L80,-178 L125,-122 L-95,-122 Z" fill="#BFDDEB"/><line x1="15" y1="-178" x2="15" y2="-122" stroke="' + c + '" stroke-width="8"/>'
            '<circle cx="-130" cy="-40" r="40" fill="#2A2620"/><circle cx="-130" cy="-40" r="16" fill="#9AA3AD"/>'
            '<circle cx="140" cy="-40" r="40" fill="#2A2620"/><circle cx="140" cy="-40" r="16" fill="#9AA3AD"/>'
            '<rect x="190" y="-100" width="26" height="14" rx="6" fill="#F2D98A"/></g>')


def school():
    return (SKY + PAVE + '<rect x="110" y="150" width="420" height="250" fill="#E3D2B0"/><rect x="100" y="140" width="440" height="20" fill="#B2453B"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="54" height="50" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="5"/>' for x in (140, 220, 380, 460) for y in (190, 280))
            + '<rect x="290" y="300" width="60" height="100" fill="#7A5534"/><rect x="250" y="180" width="140" height="70" rx="8" fill="#2E6FB0"/>'
            f'<text x="320" y="228" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="34" fill="#FFFFFF">مَدْرَسَة</text>'
            '<line x1="320" y1="140" x2="320" y2="60" stroke="#6B6B6B" stroke-width="5"/><rect x="322" y="60" width="60" height="38" fill="#2E8B57"/>')


def book(x=320, y=250, s=1.0, c="#C8323C"):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-6)"><rect x="-130" y="-100" width="260" height="190" rx="8" fill="#F3EBD8" stroke="#C9B18A" stroke-width="4"/>'
            f'<rect x="-140" y="-110" width="260" height="190" rx="10" fill="{c}"/><rect x="-140" y="-110" width="26" height="190" rx="8" fill="#9C2F2F"/>'
            f'<rect x="-80" y="-70" width="160" height="50" rx="6" fill="{GOLD}"/><rect x="-60" y="0" width="120" height="8" rx="4" fill="{GOLD}" opacity=".7"/></g>')


def newspaper(x=320, y=240, s=1.0):
    g = [f'<g transform="translate({x},{y}) scale({s}) rotate(-5)"><rect x="-200" y="-150" width="400" height="300" fill="#F7F4EC" stroke="#C9C2B4" stroke-width="3"/>',
         '<rect x="-180" y="-130" width="360" height="44" fill="#15120D"/>',
         f'<text x="0" y="-96" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="32" fill="#FFFFFF">الصَّحيفَة</text>',
         '<rect x="-180" y="-70" width="160" height="110" fill="#BFDDEB"/>']
    for y in range(-70, 130, 18):
        g.append(f'<rect x="0" y="{y}" width="180" height="7" fill="#9AA3AD"/>')
    for y in range(60, 130, 18):
        g.append(f'<rect x="-180" y="{y}" width="160" height="7" fill="#9AA3AD"/>')
    g.append('</g>')
    return "".join(g)


def tv(x=320, y=250, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-170" y="-110" width="340" height="210" rx="12" fill="#151515"/>'
            '<rect x="-156" y="-96" width="312" height="182" fill="#3E6E9E"/><path d="M-156,86 L-80,10 L-10,60 L60,-10 L156,70 L156,86 Z" fill="#7FA36B"/>'
            '<circle cx="90" cy="-50" r="22" fill="#F2D98A"/><rect x="-30" y="100" width="60" height="30" fill="#2A2620"/><rect x="-80" y="128" width="160" height="10" rx="5" fill="#2A2620"/></g>')


def plates(x=320, y=330, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})">' + "".join(
        f'<ellipse cx="0" cy="{-i*16}" rx="150" ry="40" fill="#F7F7F5" stroke="#B7C2C8" stroke-width="4"/><ellipse cx="0" cy="{-i*16}" rx="80" ry="20" fill="none" stroke="#7FB3D5" stroke-width="4"/>' for i in range(4)) + '</g>'


def washer(x=320, y=400, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-110" y="-260" width="220" height="260" rx="14" fill="#F3F5F6" stroke="#B7C2C8" stroke-width="4"/>'
            '<rect x="-110" y="-260" width="220" height="50" rx="10" fill="#DDE3E6"/><circle cx="60" cy="-235" r="12" fill="#3A3F4A"/>'
            '<circle cx="0" cy="-110" r="72" fill="#9AA3AD"/><circle cx="0" cy="-110" r="56" fill="#BFDDEB"/><path d="M-40,-100 Q0,-130 40,-100 Q0,-80 -40,-100 Z" fill="#C8323C" opacity=".6"/></g>')


def iron_board(x=320, y=400):
    return (f'<path d="M{x-200},{y-120} L{x+150},{y-120} Q{x+220},{y-120} {x+200},{y-100} L{x-200},{y-100} Z" fill="#3E6E9E"/>'
            f'<line x1="{x-120}" y1="{y-100}" x2="{x+60}" y2="{y}" stroke="#6B6B6B" stroke-width="8"/><line x1="{x+60}" y1="{y-100}" x2="{x-120}" y2="{y}" stroke="#6B6B6B" stroke-width="8"/>'
            f'<rect x="{x-150}" y="{y-134}" width="200" height="16" rx="6" fill="#FFFFFF"/>')


def iron(x, y):
    return (f'<path d="M{x-50},{y} L{x+40},{y} Q{x+60},{y} {x+50},{y-20} L{x-20},{y-40} L{x-50},{y-40} Z" fill="#E6EBEE" stroke="#8A949C" stroke-width="3"/>'
            f'<path d="M{x-30},{y-40} Q{x},{y-70} {x+20},{y-30}" fill="none" stroke="#3A3F4A" stroke-width="7"/>')


def vacuum(hx, hy, fx, fy):
    return (f'<line x1="{hx}" y1="{hy}" x2="{fx}" y2="{fy}" stroke="#8A949C" stroke-width="9" stroke-linecap="round"/>'
            f'<rect x="{fx-40}" y="{fy-8}" width="80" height="18" rx="6" fill="#3A3F4A"/><ellipse cx="{hx-120}" cy="{fy-30}" rx="50" ry="40" fill="#C8323C"/>'
            f'<path d="M{hx-80},{fy-50} Q{hx-60},{hy+40} {hx},{hy+10}" stroke="#3A3F4A" stroke-width="6" fill="none"/>')


def clothes_rack():
    g = [WALL + floor(), '<line x1="80" y1="90" x2="560" y2="90" stroke="#6B6B6B" stroke-width="10"/><line x1="90" y1="90" x2="90" y2="400" stroke="#6B6B6B" stroke-width="8"/><line x1="550" y1="90" x2="550" y2="400" stroke="#6B6B6B" stroke-width="8"/>']
    for i, c in enumerate(["#B2453B", "#2F3B4C", "#E8E2D2", "#C9783B", "#3E6E9E", "#2E8B57"]):
        x = 140 + i * 72
        g.append(f'<path d="M{x},92 L{x},110" stroke="#3A3F4A" stroke-width="4"/><path d="M{x-40},130 L{x},110 L{x+40},130 L{x+32},300 L{x-32},300 Z" fill="{c}"/>')
    return "".join(g)


def sleeper(p="boy", awake=False):
    from art import CAST as C, SKIN, HAIR
    q = C[p]
    skin = SKIN[q["skin"]]
    hc = HAIR.get(q.get("hair", "black"), "#1E1A17")
    g = [bedroom_bg(), bed(320, 430, 1.0)]
    if awake:
        g.append(person(p, 330, 390, 0.9, "wave", 1))
        g.append('<rect x="110" y="330" width="420" height="90" rx="10" fill="#B2453B"/>')
    else:
        g.append(f'<ellipse cx="220" cy="278" rx="40" ry="34" fill="{skin}"/><path d="M182,270 Q190,236 226,240 Q258,244 256,262 Q230,250 200,262 Z" fill="{hc}"/>'
                 '<path d="M206,282 q8,6 16,0 M232,282 q8,6 16,0" stroke="#2A211B" stroke-width="3" fill="none"/>'
                 '<rect x="150" y="300" width="380" height="80" rx="16" fill="#B2453B"/>'
                 f'<text x="300" y="220" font-family="Figtree, sans-serif" font-weight="700" font-size="40" fill="#3E6E9E">z z z</text>')
    return "".join(g)


def bedroom_bg():
    return '<rect width="640" height="480" fill="#E9DCCB"/>' + floor("#B89A74") + '<rect x="250" y="40" width="140" height="90" rx="4" fill="#D4A437"/><rect x="258" y="48" width="124" height="74" fill="#BFDDEB"/>'


def sunrise(high=False):
    sy = 150 if high else 330
    return (f'<rect width="640" height="480" fill="{"#CFE6F2" if high else "#F5D6A8"}"/><circle cx="320" cy="{sy}" r="60" fill="{GOLD2}"/>'
            '<rect y="330" width="640" height="150" fill="#5B8DB0"/>' + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2" fill="#FFFFFF" opacity=".5"/>' for x, y, w in ((140, 360, 120), (360, 380, 160), (220, 410, 100), (420, 430, 90))))


def beach():
    return ('<rect width="640" height="480" fill="#CFE6F2"/><rect y="250" width="640" height="90" fill="#5B8DB0"/><rect y="330" width="640" height="150" fill="#EBD9AE"/>'
            '<circle cx="540" cy="90" r="46" fill="' + GOLD2 + '"/><line x1="230" y1="160" x2="250" y2="400" stroke="#7A5534" stroke-width="8"/>'
            '<path d="M110,190 Q230,80 370,170 Z" fill="#C8323C"/><path d="M190,150 Q230,100 290,135" stroke="#FFFFFF" stroke-width="10" fill="none"/>'
            '<rect x="320" y="370" width="170" height="20" rx="6" fill="#3E6E9E"/><line x1="330" y1="390" x2="320" y2="420" stroke="#6B6B6B" stroke-width="5"/><line x1="480" y1="390" x2="490" y2="420" stroke="#6B6B6B" stroke-width="5"/>')


def runners(hl):
    g = ['<rect width="640" height="480" fill="#EBD9AE"/><rect y="300" width="640" height="180" fill="#D9C08E"/>']
    for i in range(5):
        x = 540 - i * 105
        on = (i + 1) == hl
        c = "#C8323C" if on else "#8A7A66"
        op = "1" if on else ".55"
        g.append(f'<g opacity="{op}" transform="translate({x},{300 - (i % 2) * 6})">'
                 f'<circle cx="0" cy="-150" r="20" fill="#D9A47A"/><path d="M-4,-128 L-10,-60" stroke="{c}" stroke-width="22" stroke-linecap="round"/>'
                 f'<path d="M-10,-60 L-40,-10 M-10,-60 L20,-20 L30,0" stroke="#2A2620" stroke-width="12" stroke-linecap="round" fill="none"/>'
                 f'<path d="M-4,-118 L-36,-90 M-4,-118 L26,-100" stroke="#D9A47A" stroke-width="9" stroke-linecap="round"/></g>')
        g.append(f'<rect x="{x-22}" y="330" width="44" height="40" rx="6" fill="{"#15120D" if on else "#FFFFFF"}"/><text x="{x}" y="362" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="30" fill="{GOLD2 if on else "#15120D"}">{ar(i+1)}</text>')
    g.append('<rect x="20" y="120" width="10" height="200" fill="#FFFFFF"/><rect x="20" y="120" width="40" height="30" fill="url(#check)"/>')
    return "".join(g)


def mosque_variant(k):
    sky = ["#CFE6F2", "#F5D6A8", "#2A3550"][k]
    dome = ["#D4A437", "#2E6FB0", "#2E8B57"][k]
    return (f'<rect width="640" height="480" fill="{sky}"/>' + PAVE
            + f'<rect x="170" y="240" width="300" height="160" fill="#F3EBD8"/><path d="M200,245 Q320,{90 + k*20} 440,245 Z" fill="{dome}"/>'
            + f'<rect x="110" y="140" width="30" height="260" fill="#F3EBD8"/><path d="M105,145 L125,100 L145,145 Z" fill="{dome}"/>'
            + f'<rect x="500" y="140" width="30" height="260" fill="#F3EBD8"/><path d="M495,145 L515,100 L535,145 Z" fill="{dome}"/>'
            + '<path d="M290,400 L290,330 Q320,295 350,330 L350,400 Z" fill="#7A5534"/>'
            + "".join(f'<path d="M{x},310 L{x},280 Q{x+15},264 {x+30},280 L{x+30},310 Z" fill="#BFDDEB"/>' for x in (200, 410)))
