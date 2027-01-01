"""School / study scenes for Unit 7: boards, timetables, textbooks, labs, libraries, colleges, calendars."""
import sys; sys.path.insert(0, '.')
from pray import *  # noqa
from art import CAST, W, H, GOLD
from home import SKY, PAVE, GRASS, palm, university
from daily import clock, bus, car, school, book, newspaper, tv

CAST.update({
    "ghanim": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="none"),
    "ghalib": dict(g="m", skin="l", top="thobe", cloth="#F3EBD8", head="cap", beard="none"),
    "nada": dict(g="f", skin="l", top="dress", cloth="#1E1A17", hijab="#2A2620"),
    "ilham": dict(g="f", skin="m", top="dress", cloth="#2A2620", hijab="#3A3F4A"),
    "ghassan": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="none", bag=True),
    "saliha": dict(g="f", skin="t", top="dress", cloth="#8C3B2E", hijab="#E7D9C0"),
    "malay": dict(g="m", skin="t", top="shirt", cloth="#FFFFFF", hair="black", beard="none", bag=True),
    "pupil": dict(g="m", skin="l", top="shirt", cloth="#FFFFFF", hair="brown", beard="none"),
    "schoolgirl": dict(g="f", skin="l", top="dress", cloth="#2E5E8C", long_hair=True, hair="brown", bag=True),
})

AR = 'font-family="Noto Naskh Arabic" font-weight="700"'


def t(x, y, s, size=30, fill="#1E1A17", anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {AR} font-size="{size}" fill="{fill}">{s}</text>'


def classroom(board_text="أ ب ت"):
    return (f'<rect width="{W}" height="{H}" fill="#EDE6D6"/><rect y="400" width="640" height="80" fill="#BFA67E"/>'
            '<rect x="150" y="60" width="340" height="190" rx="8" fill="#2F3B35"/><rect x="150" y="60" width="340" height="190" rx="8" fill="none" stroke="#B8873A" stroke-width="10"/>'
            + t(320, 175, board_text, 52, "#F3EBD8") + '<rect x="170" y="250" width="300" height="10" fill="#B8873A"/>')


def desk(x, y=400, w=150, c="#B8873A"):
    return f'<rect x="{x-w/2}" y="{y-80}" width="{w}" height="14" rx="4" fill="{c}"/><rect x="{x-w/2+8}" y="{y-66}" width="10" height="66" fill="#5E3F25"/><rect x="{x+w/2-18}" y="{y-66}" width="10" height="66" fill="#5E3F25"/>'


def paper(x, y, w=90, h=60, r=-4):
    lines = "".join(f'<line x1="{-w/2+10}" y1="{-h/2+14+i*12}" x2="{w/2-10}" y2="{-h/2+14+i*12}" stroke="#9AA3AD" stroke-width="3"/>' for i in range(int((h - 20) / 12)))
    return f'<g transform="translate({x},{y}) rotate({r})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="2"/>{lines}</g>'


DAYS = ["السَّبْت", "الأَحَد", "الإِثْنَيْن", "الثُّلاثاء", "الأَرْبِعاء"]


def timetable(periods=6, days=5, x=70, y=60, w=500, h=360, fill=True, title=True):
    cw, rh = w / (periods + 1), h / (days + 1)
    cols = ["#F2B48A", "#BFDDEB", "#CDE3B5", "#F5D6A8", "#E3C6E8", "#F3EBD8"]
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="#2E5E8C" stroke-width="5"/>']
    g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" rx="10" fill="#2E5E8C"/>')
    for i in range(periods):
        cx = x + w - cw * (i + 1.5)
        g.append(t(cx, y + rh * 0.68, ar_num(i + 1), min(28, rh * 0.6), "#FFFFFF"))
    for j in range(days):
        cy = y + rh * (j + 1)
        g.append(f'<line x1="{x}" y1="{cy}" x2="{x+w}" y2="{cy}" stroke="#9FC3D8" stroke-width="2"/>')
        g.append(t(x + w - cw / 2, cy + rh * 0.65, DAYS[j % 5], min(20, rh * 0.42), "#2E5E8C"))
        if fill:
            for i in range(periods):
                g.append(f'<rect x="{x + w - cw * (i + 2) + 5}" y="{cy + 6}" width="{cw - 10}" height="{rh - 12}" rx="5" fill="{cols[(i + j * 2) % 6]}"/>')
    for i in range(periods + 1):
        lx = x + w - cw * (i + 1)
        g.append(f'<line x1="{lx}" y1="{y}" x2="{lx}" y2="{y+h}" stroke="#9FC3D8" stroke-width="2"/>')
    return "".join(g)


def ar_num(n):
    return "".join("٠١٢٣٤٥٦٧٨٩"[int(d)] for d in str(n))


def textbook(x, y, title, c, sym="", s=1.0, r=-5):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate({r})"><rect x="-110" y="-140" width="220" height="280" rx="10" fill="#E8E2D2"/>'
            f'<rect x="-118" y="-148" width="220" height="280" rx="10" fill="{c}"/><rect x="-118" y="-148" width="22" height="280" rx="8" fill="#00000033"/>'
            f'<rect x="-86" y="-120" width="170" height="70" rx="8" fill="#FFFFFF" opacity=".92"/>' + t(-1, -74, title, 34 if len(title) < 10 else 26, c)
            + f'<g transform="translate(-1,40)">{sym}</g></g>')


SYM = {
    "maths": t(0, 20, "١+٢=٣", 46, "#FFFFFF"),
    "science": '<circle r="40" fill="none" stroke="#FFFFFF" stroke-width="6"/><ellipse rx="62" ry="22" fill="none" stroke="#FFFFFF" stroke-width="5"/><ellipse rx="62" ry="22" fill="none" stroke="#FFFFFF" stroke-width="5" transform="rotate(60)"/><circle r="10" fill="#FFFFFF"/>',
    "arabic": t(0, 24, "أ ب ت", 50, "#FFFFFF"),
    "islamic": '<path d="M-40,40 L-40,-10 Q0,-60 40,-10 L40,40 Z" fill="#FFFFFF"/><path d="M-6,-62 L6,-62 L6,-40 L-6,-40 Z" fill="#FFFFFF"/><path d="M0,-80 a10,10 0 1 0 8,14 a8,8 0 1 1 -8,-14" fill="#FFFFFF"/>',
}


def subject_book(kind, title, c):
    return SKY.replace("#CFE6F2", "#F3EBD8") + textbook(320, 250, title, c, SYM[kind], 1.15)


def laptop(x=320, y=300, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-180" width="300" height="190" rx="12" fill="#2A2620"/><rect x="-136" y="-166" width="272" height="162" rx="4" fill="#9FC3D8"/>'
            '<rect x="-120" y="-150" width="110" height="60" rx="4" fill="#FFFFFF" opacity=".7"/><rect x="0" y="-150" width="116" height="10" rx="4" fill="#FFFFFF" opacity=".7"/><rect x="0" y="-130" width="90" height="10" rx="4" fill="#FFFFFF" opacity=".7"/>'
            '<path d="M-190,10 L190,10 L170,40 L-170,40 Z" fill="#6B6B6B"/><rect x="-40" y="18" width="80" height="10" rx="4" fill="#4A4A4A"/></g>')


def lab(people=""):
    bottles = "".join(f'<path d="M{x},230 l0,-40 l-14,-30 l0,-14 l28,0 l0,14 l-14,30" fill="none" stroke="#5A6475" stroke-width="4"/><path d="M{x-12},226 l12,-30 l12,30 Z" fill="{c}"/>'
                      for x, c in ((140, "#6FA8DC"), (200, "#8DBE62"), (450, "#E0705F"), (510, "#E2B85A")))
    return (f'<rect width="{W}" height="{H}" fill="#E6EEF0"/><rect y="400" width="640" height="80" fill="#BFCBCF"/>'
            '<rect x="60" y="60" width="520" height="100" rx="6" fill="#D8E2E6"/>' + "".join(f'<rect x="{x}" y="70" width="110" height="80" rx="4" fill="#FFFFFF"/>' for x in (80, 210, 340, 460))
            + people + '<rect x="40" y="250" width="560" height="26" rx="4" fill="#2A2620"/><rect x="60" y="276" width="520" height="124" fill="#4D5B6A"/>'
            + "".join(f'<rect x="{x}" y="290" width="110" height="96" rx="4" fill="#5E6E80"/><rect x="{x+45}" y="300" width="20" height="6" rx="3" fill="#C9C2B4"/>' for x in (75, 200, 325, 450))
            + bottles + '<path d="M300,250 L300,190 Q300,170 320,170 L340,170" stroke="#9AA3AD" stroke-width="8" fill="none"/>')


def shelves(people="", x0=40, n=4):
    cols = ["#7B2D3B", "#2E5E8C", "#D4A437", "#2E7D6B", "#8C3B2E", "#5A4E7A", "#C9783B"]
    out = [f'<rect width="{W}" height="{H}" fill="#EFE6D4"/><rect y="400" width="640" height="80" fill="#C9B18A"/>']
    w = (560) / n
    for i in range(n):
        x = x0 + i * w
        out.append(f'<rect x="{x}" y="50" width="{w-14}" height="350" fill="#C98A3B"/><rect x="{x+8}" y="58" width="{w-30}" height="334" fill="#8E5A32"/>')
        for r in range(5):
            yy = 120 + r * 66
            bx = x + 12
            k = 0
            while bx < x + w - 30:
                bw = 10 + (k * 7 + i * 3 + r) % 9
                bh = 44 + (k * 5 + r) % 14
                out.append(f'<rect x="{bx}" y="{yy-bh}" width="{bw}" height="{bh}" fill="{cols[(k + r + i) % 7]}"/>')
                bx += bw + 2
                k += 1
            out.append(f'<rect x="{x+8}" y="{yy}" width="{w-30}" height="6" fill="#C98A3B"/>')
    out.append(people)
    return "".join(out)


def wristwatch():
    return ('<rect width="640" height="480" fill="#F3EBD8"/><path d="M0,330 Q320,260 640,300 L640,480 L0,480 Z" fill="#E7D9C0"/>'
            '<path d="M120,480 Q200,300 420,260 L560,250 L600,330 L440,360 Q260,380 220,480 Z" fill="#C98E6B"/>'
            '<rect x="330" y="200" width="70" height="200" rx="14" fill="#3A3F4A" transform="rotate(-12,365,300)"/>'
            + clock(365, 300, 62, 10, 10) + '<path d="M560,250 L620,240 L640,330 L600,330 Z" fill="#FFFFFF"/>')


def break_room():
    return (SKY + PAVE + '<rect x="90" y="170" width="460" height="230" fill="#E8DCC4"/><rect x="70" y="130" width="500" height="60" rx="8" fill="#E2B85A"/>'
            + t(320, 172, "اِسْتِراحَة", 40, "#1E1A17") + "".join(f'<rect x="{x}" y="230" width="90" height="120" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="5"/>' for x in (120, 240, 430))
            + '<rect x="345" y="250" width="70" height="150" fill="#7A5534"/>'
            + "".join(f'<circle cx="{x}" cy="380" r="22" fill="#B8873A"/><rect x="{x-3}" y="380" width="6" height="22" fill="#5E3F25"/>' for x in (160, 520)))


def college(title, c="#E8DCC4", glass=False):
    if glass:
        body = '<rect x="140" y="120" width="360" height="280" fill="#6FA8DC"/>' + "".join(f'<line x1="{x}" y1="120" x2="{x}" y2="400" stroke="#FFFFFF" stroke-width="3"/>' for x in range(170, 500, 40)) + "".join(f'<line x1="140" y1="{y}" x2="500" y2="{y}" stroke="#FFFFFF" stroke-width="3"/>' for y in range(150, 400, 40))
    else:
        body = f'<rect x="120" y="140" width="400" height="260" fill="{c}"/>' + "".join(f'<rect x="{x}" y="{y}" width="50" height="46" fill="#BFDDEB" stroke="#FFFFFF" stroke-width="4"/>' for x in (150, 230, 360, 440) for y in (220, 300))
    return (SKY + PAVE + body + '<rect x="290" y="320" width="60" height="80" fill="#3A3F4A"/>'
            f'<rect x="170" y="150" width="300" height="56" rx="6" fill="#1E1A17"/>' + t(320, 190, title, 30 if len(title) < 16 else 24, "#F3EBD8") + palm(80, 400, 0.6) + palm(570, 400, 0.6))


def uni_gate(title="جامِعَة", hills=True):
    return ('<rect width="640" height="480" fill="#CFE6F2"/>' + ('<path d="M0,260 L120,170 L210,230 L320,150 L430,230 L520,170 L640,250 L640,400 L0,400 Z" fill="#B89B7A"/>' if hills else "")
            + '<rect x="40" y="200" width="90" height="200" fill="#F3EBD8"/><rect x="510" y="190" width="90" height="210" fill="#F3EBD8"/>'
            + PAVE + '<rect x="180" y="250" width="40" height="150" fill="#D8C29A"/><rect x="420" y="250" width="40" height="150" fill="#D8C29A"/>'
            '<path d="M170,260 Q320,180 470,260 L470,290 Q320,215 170,290 Z" fill="#B8873A"/><rect x="230" y="200" width="180" height="40" rx="6" fill="#1E1A17"/>'
            + t(320, 230, title, 24, "#F3EBD8") + palm(150, 400, 0.5) + palm(495, 400, 0.5))


def old_uni(title="جامِعَة"):
    return ('<rect width="640" height="480" fill="#CFE6F2"/><rect x="60" y="110" width="520" height="290" fill="#D8BE8C"/><rect x="50" y="100" width="540" height="22" fill="#BFA06A"/>'
            + "".join(f'<rect x="{x}" y="160" width="50" height="70" rx="22" fill="#8E6B3A"/>' for x in (90, 160, 430, 500))
            + '<path d="M240,400 L240,230 Q320,140 400,230 L400,400 Z" fill="#C9A86E"/><path d="M265,400 L265,250 Q320,180 375,250 L375,400 Z" fill="#6B4A2A"/>'
            '<rect x="250" y="170" width="140" height="34" rx="4" fill="#F3EBD8"/>' + t(320, 196, title, 22, "#6B4A2A") + PAVE)


def calendar(month, day="١", sel=False, x=320, y=250, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-130" y="-150" width="260" height="290" rx="16" fill="#FFFFFF" stroke="{GOLD if sel else "#9AA3AD"}" stroke-width="6"/>'
            '<rect x="-130" y="-150" width="260" height="70" rx="16" fill="#2E7D6B"/><rect x="-130" y="-100" width="260" height="20" fill="#2E7D6B"/>'
            + t(0, -100, month, 40, "#FFFFFF") + t(0, 70, day, 120, "#1E1A17")
            + '<circle cx="-70" cy="-152" r="10" fill="#5A6475"/><circle cx="70" cy="-152" r="10" fill="#5A6475"/></g>')


def months(n):
    names = ["رَجَب", "شَعْبان", "رَمَضان", "شَوّال"]
    return '<rect width="640" height="480" fill="#F3EBD8"/>' + "".join(calendar(names[i], "", False, 100 + i * 147 if n == 4 else 140 + i * 180, 240, 0.52 if n == 4 else 0.62) for i in range(n)) + t(320, 440, ar_num(n), 44, "#2E7D6B")


def days_icons(n):
    out = ['<rect width="640" height="480" fill="#F3EBD8"/>']
    for i in range(n):
        cx, cy = 130 + (i % 3) * 190, 150 + (i // 3) * 170
        out.append(f'<rect x="{cx-75}" y="{cy-60}" width="150" height="120" rx="16" fill="#2E7D6B"/>' + t(cx, cy + 14, DAYS[i % 5] if i < 5 else "الخَميس", 30, "#FFFFFF"))
    return "".join(out)


def tt_card(n):
    return '<rect width="640" height="480" fill="#F3EBD8"/>' + timetable(n, 2, 50, 120, 540, 200) + t(320, 420, f"{ar_num(n)} حِصَص", 44, "#2E5E8C")
