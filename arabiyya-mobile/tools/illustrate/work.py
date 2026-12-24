"""Work scenes for Unit 8: clinic, hospital, company, pharmacy, cockpit, engineer's desk, nursing, work-hours clocks, groups of children."""
import math
import sys; sys.path.insert(0, '.')
from study import *  # noqa
from study import t as T_
import art
from art import CAST, person, svg, room, W, H, GOLD, name_tag, on_head
from home import SKY, PAVE, palm
from daily import clock

CAST.update({
    "uthman": dict(g="m", skin="l", top="coat", cloth="#9FC3D8", hair="black", beard="full", glasses=True, steth=True),
    "ali_eng": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", hair="black", beard="short", helmet=True),
    "pharm": dict(g="m", skin="t", top="coat", cloth="#E8E2D2", hair="black", beard="short", glasses=True),
    "nurse_m": dict(g="m", skin="m", top="polo", cloth="#3E8E8A", hair="black", beard="none"),
    "pilot": dict(g="m", skin="l", top="jacket", cloth="#1F2A3D", inner="#FFFFFF", hair="brown", beard="none", head="police"),
    "patient": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="none"),
    "maryam_t": dict(g="f", skin="m", top="abaya", cloth="#1E1A17", hijab="#2A2620"),
    "zaynab_t": dict(g="f", skin="l", top="abaya", cloth="#2A2620", hijab="#3A3F4A", glasses=True),
    "lecturer": dict(g="m", skin="l", top="jacket", cloth="#2A2620", inner="#FFFFFF", hair="black", beard="short"),
    "kid_b1": dict(g="m", skin="l", top="polo", cloth="#E2B85A", hair="black", beard="none"),
    "kid_b2": dict(g="m", skin="t", top="shirt", cloth="#6FA8DC", hair="black", beard="none"),
    "kid_b3": dict(g="m", skin="m", top="polo", cloth="#8DBE62", hair="brown", beard="none"),
    "kid_g1": dict(g="f", skin="l", top="dress", cloth="#C96A5A", long_hair=True, hair="brown"),
    "kid_g2": dict(g="f", skin="m", top="dress", cloth="#7B5EA7", long_hair=True, hair="black"),
    "kid_g3": dict(g="f", skin="t", top="dress", cloth="#E98A2B", long_hair=True, hair="#1E1A17"),
})
KIDS = ["kid_b1", "kid_g1", "kid_b2", "kid_g2", "kid_b3", "kid_g3", "kid_b2", "kid_g1", "kid_b1"]
P = person
CREAM_BG = '<rect width="640" height="480" fill="#F3EBD8"/>'


def pilot_kit(x, base, s, turn=0):
    """Pilot cap and headset over a person drawn at (x, base, s)."""
    if art.LOOK == 3:      # the cap belongs to the head (head="police"); dark glasses and shoulder marks go over it
        return (f'<g transform="translate({x},{base}) scale({s})"><path d="M-2,-226 L52,-228" stroke="#15120D" stroke-width="4"/><rect x="-2" y="-232" width="28" height="19" rx="8" fill="#15120D"/>'
                f'<rect x="30" y="-234" width="26" height="19" rx="8" fill="#15120D"/><rect x="-66" y="-134" width="26" height="8" rx="2" fill="{GOLD}"/><rect x="50" y="-136" width="24" height="8" rx="2" fill="{GOLD}"/></g>')
    hy = -270
    return (f'<g transform="translate({x},{base}) scale({s})">'
            f'<path d="M-44,{hy-30} Q-40,{hy-78} 0,{hy-80} Q40,{hy-78} 44,{hy-30} Z" fill="#1F2A3D"/>'
            f'<path d="M-52,{hy-30} Q0,{hy-14} 52,{hy-30} L46,{hy-20} Q0,{hy-6} -46,{hy-20} Z" fill="#15120D"/>'
            f'<circle cx="{turn*3}" cy="{hy-56}" r="9" fill="{GOLD}"/>'
            f'<rect x="-50" y="{hy-10}" width="16" height="30" rx="7" fill="#3A3F4A"/><rect x="34" y="{hy-10}" width="16" height="30" rx="7" fill="#3A3F4A"/>'
            f'<path d="M-40,{hy+16} Q-36,{hy+40} -6,{hy+36}" stroke="#3A3F4A" stroke-width="4" fill="none"/><circle cx="-4" cy="{hy+36}" r="5" fill="#3A3F4A"/>'
            f'<g transform="translate({turn*11},0)"><rect x="-26" y="{hy-10}" width="22" height="14" rx="6" fill="#15120D"/><rect x="4" y="{hy-10}" width="22" height="14" rx="6" fill="#15120D"/><line x1="-4" y1="{hy-4}" x2="4" y2="{hy-4}" stroke="#15120D" stroke-width="3"/></g>'
            '<rect x="-46" y="-120" width="22" height="8" fill="' + GOLD + '"/><rect x="24" y="-120" width="22" height="8" fill="' + GOLD + '"/></g>')


def nurse_cap(x, base, s, turn=1):
    hy = -270
    return f'<g transform="{on_head(x, base, s, turn)}"><path d="M-40,{hy-24} Q-38,{hy-66} 0,{hy-68} Q38,{hy-66} 40,{hy-24} Z" fill="#3E8E8A"/><path d="M-40,{hy-24} L40,{hy-24}" stroke="#2F6E6A" stroke-width="5"/></g>'


def office(sign=""):
    return ('<rect width="640" height="480" fill="#E9E4D8"/><rect y="400" width="640" height="80" fill="#B9A588"/>'
            '<rect x="40" y="70" width="170" height="130" rx="6" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="8"/><line x1="125" y1="70" x2="125" y2="200" stroke="#FFFFFF" stroke-width="6"/>'
            '<rect x="460" y="60" width="140" height="190" fill="#C98A3B"/>' + "".join(f'<rect x="472" y="{y}" width="116" height="6" fill="#8E5A32"/>' for y in (110, 160, 210))
            + "".join(f'<rect x="{x}" y="{y-34}" width="14" height="34" fill="{c}"/>' for x, y, c in ((478, 110, "#2E5E8C"), (494, 110, "#7B2D3B"), (510, 110, "#D4A437"), (482, 160, "#2E7D6B"), (500, 160, "#C9783B"), (540, 210, "#5A4E7A")))
            + (T_(320, 120, sign, 30, "#5A4E3A") if sign else ""))


def clinic_bg():
    return ('<rect width="640" height="480" fill="#EAF1F2"/><rect y="400" width="640" height="80" fill="#C5D3D6"/>'
            '<rect x="420" y="60" width="140" height="170" rx="6" fill="#FFFFFF" stroke="#C5D3D6" stroke-width="4"/>'
            '<rect x="476" y="96" width="28" height="80" fill="#C8323C"/><rect x="450" y="122" width="80" height="28" fill="#C8323C"/>'
            '<path d="M60,400 L60,300 L250,300 L250,400" fill="#FFFFFF" stroke="#C5D3D6" stroke-width="4"/><rect x="50" y="290" width="210" height="20" rx="6" fill="#9FC3D8"/>')


def clinic():
    return svg(clinic_bg() + P('patient', 170, 470, 0.85, 'stand', 1, turn=1) + P('uthman', 420, 490, 1.0, 'point', -1, turn=-1))


def hospital():
    wins = "".join(f'<rect x="{x}" y="{y}" width="36" height="30" fill="#BFDDEB"/>' for x in range(150, 500, 52) for y in (150, 200, 250, 300))
    return (SKY + PAVE + '<rect x="120" y="110" width="400" height="290" fill="#F3EEE4"/><rect x="110" y="100" width="420" height="18" fill="#D8CFB8"/>' + wins
            + '<rect x="270" y="330" width="100" height="70" fill="#9FC3D8" stroke="#FFFFFF" stroke-width="5"/>'
            + '<rect x="250" y="40" width="140" height="56" rx="10" fill="#FFFFFF" stroke="#C8323C" stroke-width="5"/><rect x="306" y="48" width="28" height="40" fill="#C8323C"/><rect x="300" y="54" width="40" height="28" fill="#C8323C" opacity="0"/><rect x="292" y="58" width="56" height="20" fill="#C8323C"/>'
            + T_(320, 140, "مُسْتَشْفى", 30, "#C8323C") + palm(70, 400, 0.6) + palm(575, 400, 0.6))


def company():
    rows = "".join(f'<line x1="170" y1="{y}" x2="470" y2="{y}" stroke="#FFFFFF" stroke-width="3"/>' for y in range(110, 400, 36))
    cols = "".join(f'<line x1="{x}" y1="80" x2="{x}" y2="400" stroke="#FFFFFF" stroke-width="3"/>' for x in range(200, 470, 45))
    return (SKY + PAVE + '<rect x="170" y="80" width="300" height="320" fill="#5E95C8"/>' + rows + cols
            + '<rect x="100" y="200" width="70" height="200" fill="#8FB6D8"/><rect x="470" y="170" width="80" height="230" fill="#8FB6D8"/>'
            + '<rect x="280" y="330" width="80" height="70" fill="#2A4E70"/><rect x="210" y="36" width="220" height="40" rx="8" fill="#1E1A17"/>' + T_(320, 66, "شَرِكَة", 28, "#F3EBD8"))


def pharmacy_bg():
    out = ['<rect width="640" height="480" fill="#EEF3F2"/><rect y="400" width="640" height="80" fill="#C5D3D6"/>']
    cols = ["#FFFFFF", "#E0705F", "#6FA8DC", "#8DBE62", "#E2B85A"]
    for r in range(4):
        y = 70 + r * 66
        out.append(f'<rect x="30" y="{y+52}" width="580" height="8" fill="#B8C4C6"/>')
        for k in range(18):
            x = 40 + k * 32
            out.append(f'<rect x="{x}" y="{y+18 + (k*7+r)%14}" width="26" height="{34 - (k*7+r)%14}" rx="3" fill="{cols[(k+r)%5]}" stroke="#9AA3AD" stroke-width="1"/>')
    out.append('<rect x="440" y="30" width="170" height="34" rx="6" fill="#2E7D6B"/>' + T_(525, 56, "صَيْدَلِيَّة", 24, "#FFFFFF"))
    return "".join(out)


def counter(y=360):
    return f'<rect x="0" y="{y}" width="640" height="{480-y}" fill="#E8E2D2"/><rect x="0" y="{y}" width="640" height="14" fill="#B8C4C6"/>'


def pharmacy(customer=False):
    who = P('pharm', 400 if customer else 320, 520, 1.1, 'stand', -1, turn=-1 if customer else 0)
    cust = P('friend', 140, 520, 0.95, 'point', 1, turn=1) if customer else ""
    return svg(pharmacy_bg() + who + cust + counter(400))


def cockpit(person_key='pilot'):
    return svg('<rect width="640" height="480" fill="#9FD0EE"/><path d="M0,300 Q200,250 400,280 Q560,300 640,270 L640,480 L0,480 Z" fill="#7FA9C9"/>'
               '<path d="M0,320 L200,330 Q300,336 380,320 L640,300" stroke="#E8DCC4" stroke-width="6" fill="none"/>'
               '<path d="M0,0 L640,0 L640,70 L420,90 L380,330 L0,330 Z" fill="none"/><path d="M0,0 L640,0 L640,60 Q420,80 360,110 L330,330 L0,330 L0,0" fill="none"/>'
               '<rect x="0" y="0" width="640" height="40" fill="#3A3F4A"/><path d="M380,40 L400,40 L360,340 L340,340 Z" fill="#3A3F4A"/>'
               + P(person_key, 180, 560, 1.15, 'stand', 1, turn=1) + pilot_kit(180, 560, 1.15, turn=1)
               + '<rect x="300" y="350" width="340" height="130" fill="#2A2620"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="#15120D" stroke="#9AA3AD" stroke-width="3"/><line x1="{x}" y1="{y}" x2="{x+10}" y2="{y-12}" stroke="#F3EBD8" stroke-width="3"/>' for x in (350, 410, 470, 530, 590) for y in (390, 445))
               + '<path d="M160,480 L200,410 L240,480 Z" fill="#3A3F4A"/>')


def eng_desk():
    return svg('<rect width="640" height="480" fill="#E4EAE0"/><rect y="400" width="640" height="80" fill="#B9A588"/><rect x="40" y="60" width="200" height="150" fill="#A8C48E"/>'
               + P('ali_eng', 330, 470, 1.0, 'point', 1, turn=1)
               + '<rect x="180" y="330" width="420" height="20" rx="4" fill="#E8DCC4"/><rect x="200" y="350" width="14" height="60" fill="#8E7A5A"/><rect x="566" y="350" width="14" height="60" fill="#8E7A5A"/>'
               '<g transform="translate(450,320) rotate(-6)"><rect x="-120" y="-30" width="240" height="40" fill="#FFFFFF" stroke="#2E5E8C" stroke-width="3"/>'
               + "".join(f'<line x1="{x}" y1="-24" x2="{x}" y2="4" stroke="#2E5E8C" stroke-width="2"/>' for x in range(-100, 120, 24))
               + '<rect x="-150" y="-36" width="40" height="52" rx="18" fill="#F3EEE4" stroke="#C5D3D6" stroke-width="3"/></g>')


def teacher_board(who='lecturer', text="أَهْلًا وَسَهْلًا"):
    return svg(classroom(text) + P(who, 520, 500, 1.0, 'point', -1, turn=-1))


def nursing():
    bed = '<rect x="40" y="300" width="330" height="60" rx="10" fill="#FFFFFF" stroke="#C5D3D6" stroke-width="4"/><rect x="40" y="270" width="80" height="40" rx="14" fill="#DDE8EC"/><rect x="60" y="360" width="12" height="50" fill="#9AA3AD"/><rect x="340" y="360" width="12" height="50" fill="#9AA3AD"/>'
    drip = '<line x1="430" y1="80" x2="430" y2="400" stroke="#9AA3AD" stroke-width="6"/><rect x="410" y="80" width="40" height="60" rx="10" fill="#CFE3EE" stroke="#9AA3AD" stroke-width="3"/><path d="M430,140 Q420,220 330,300" stroke="#9AA3AD" stroke-width="3" fill="none"/>'
    return svg('<rect width="640" height="480" fill="#EAF1F2"/><rect y="400" width="640" height="80" fill="#C5D3D6"/>' + drip + bed
               + P('nurse_m', 510, 500, 1.0, 'stand', -1, turn=-1) + nurse_cap(510, 500, 1.0, -1))


def hours(n, start=12):
    """Clock with the n working hours shaded (from `start`)."""
    cx, cy, r = 320, 250, 170
    a0 = math.radians((start % 12) * 30 - 90)
    a1 = math.radians(((start + n) % 12) * 30 - 90) if n < 12 else a0 + 2 * math.pi - 0.001
    large = 1 if n * 30 > 180 else 0
    sector = (f'<path d="M{cx},{cy} L{cx + math.cos(a0)*r:.1f},{cy + math.sin(a0)*r:.1f} A{r},{r} 0 {large} 1 {cx + math.cos(a1)*r:.1f},{cy + math.sin(a1)*r:.1f} Z" fill="#F2C58A" opacity=".7"/>')
    return svg(CREAM_BG + clock(cx, cy, r, (start + n) % 12 or 12, 0) + sector + clock_hands(cx, cy, r, (start + n) % 12, start)
               + T_(320, 465, f"{ar_num(n)} ساعات", 30, "#2E5E8C"))


def clock_hands(cx, cy, r, h, m_h):
    ha = math.radians((h % 12) * 30 - 90)
    return (f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(ha)*r*0.5:.0f}" y2="{cy + math.sin(ha)*r*0.5:.0f}" stroke="#15120D" stroke-width="{r*0.07:.0f}" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r*0.75:.0f}" stroke="#15120D" stroke-width="{r*0.04:.0f}" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="{r*0.06:.0f}" fill="#C8323C"/>')


def kids(n, bg=None, label=True):
    rows = [n] if n <= 5 else [n - n // 2, n // 2]
    out = [bg or '<rect width="640" height="480" fill="#DDEBD5"/><rect y="400" width="640" height="80" fill="#8DBE62"/>']
    k = 0
    for ri, cnt in enumerate(rows):
        base = 360 if len(rows) == 2 and ri == 0 else 470
        s = 0.5 if len(rows) == 2 else 0.6
        span = 520
        for i in range(cnt):
            x = 60 + span * (i + 0.5) / cnt + (20 if ri == 0 and len(rows) == 2 else 0)
            out.append(P(KIDS[k % len(KIDS)], x, base, s, 'stand' if k % 3 else 'wave', 1 if i % 2 else -1, turn=0))
            k += 1
    if label:
        out.append(f'<rect x="270" y="18" width="100" height="56" rx="12" fill="#1E1A17"/>' + T_(320, 58, ar_num(n), 40, "#F3EBD8"))
    return svg("".join(out))


def staff_room():
    return ('<rect width="640" height="480" fill="#EDE6D6"/><rect y="400" width="640" height="80" fill="#BFA67E"/>'
            '<rect x="230" y="60" width="180" height="120" rx="6" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="8"/><path d="M60,60 L60,400" stroke="#C9B18A" stroke-width="6"/>'
            '<path d="M480,40 Q520,200 470,400 L560,400 Q600,200 560,40 Z" fill="#D9C8A6"/>')
