"""Prayer and travel (Unit 6 onward): prayer-time skies, holy mosques, map, plane, travel, ordinals."""
from food import *  # noqa: F401,F403
from food import person, svg, room, floor, card, GOLD, GOLD2, CREAM, BLACK, WALL, SKY, PAVE, CAST
from daily import mosque_variant, clock, corner_clock, sleeper, bus, car, ar
from home import palm, house, building, sofa, bed
from kit import musalla, quran
from art import landmark, label, flag

CAST.update({
    "mustafa": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", beard="short"),
    "qusay": dict(g="m", skin="l", top="shirt", cloth="#3E6E9E", hair="black", beard="none"),
    "isam": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="none"),
    "salih": dict(g="m", skin="t", top="thobe", cloth="#F3EBD8", hair="black", beard="short"),
    "sadiq": dict(g="m", skin="l", top="shirt", cloth="#FFFFFF", hair="black", beard="full"),
    "sabir": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
    "salman": dict(g="m", skin="l", top="jacket", cloth="#6B2E2E", inner="#FFFFFF", hair="brown", beard="short"),
    "sick": dict(g="m", skin="m", top="shirt", cloth="#D8CFB8", hair="grey", beard="short"),
})

MOSQUES = [("#CFE6F2", "#D4A437", "#F3EBD8"), ("#F5D6A8", "#2E6FB0", "#F3EBD8"), ("#2A3550", "#E2B85A", "#F1D9A0"),
           ("#CFE6F2", "#2E8B57", "#E9DCC0"), ("#F2B48A", "#8C2F39", "#F3EBD8"), ("#1F2A3D", "#9FC3D8", "#E8E2D2")]


def mosque_v(k):
    sky, dome, wall = MOSQUES[k % 6]
    g = f'<rect width="640" height="480" fill="{sky}"/>' + PAVE
    if k in (2, 5):
        g += "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((60, 50), (160, 90), (300, 40), (420, 70), (560, 40), (600, 120), (250, 110)))
    g += f'<rect x="170" y="240" width="300" height="160" fill="{wall}"/><path d="M200,245 Q320,{90 + (k % 3) * 20} 440,245 Z" fill="{dome}"/>'
    if k % 2:
        g += f'<path d="M180,250 Q215,200 250,250 Z M390,250 Q425,200 460,250 Z" fill="{dome}"/>'
    xs = (110, 500) if k != 3 else (500,)
    for x in xs:
        g += f'<rect x="{x}" y="140" width="30" height="260" fill="{wall}"/><rect x="{x-6}" y="210" width="42" height="12" fill="{dome}"/><path d="M{x-5},145 L{x+15},100 L{x+35},145 Z" fill="{dome}"/>'
    g += '<path d="M290,400 L290,330 Q320,295 350,330 L350,400 Z" fill="#7A5534"/>'
    g += "".join(f'<path d="M{x},310 L{x},280 Q{x+15},264 {x+30},280 L{x+30},310 Z" fill="{"#FBE7A8" if k in (2, 5) else "#BFDDEB"}"/>' for x in (200, 410))
    if k in (0, 3, 4):
        g += palm(60, 410, 0.9) + palm(590, 410, 0.8)
    return g


def kaaba_scene(night=False):
    sky = "#2A3550" if night else "#CFE6F2"
    g = f'<rect width="640" height="480" fill="{sky}"/>'
    # arcades + minarets in the back
    g += '<rect x="0" y="210" width="640" height="90" fill="#E8E2D2"/>' + "".join(
        f'<path d="M{x},300 L{x},250 Q{x+20},226 {x+40},250 L{x+40},300 Z" fill="#B9AE9C"/>' for x in range(10, 640, 52))
    for x in (60, 170, 470, 580):
        g += f'<rect x="{x-12}" y="70" width="24" height="150" fill="#F3EBD8"/><rect x="{x-16}" y="120" width="32" height="10" fill="#D4A437"/><path d="M{x-12},72 L{x},40 L{x+12},72 Z" fill="#D4A437"/>'
    g += '<rect y="300" width="640" height="180" fill="#FBF8EE"/>'
    # Kaaba
    g += '<path d="M240,190 L400,190 L420,210 L420,380 L260,380 L240,360 Z" fill="#15120D"/><path d="M400,190 L420,210 L420,380 L400,360 Z" fill="#2A2620"/>'
    g += '<rect x="240" y="236" width="160" height="16" fill="#D4A437"/><rect x="400" y="252" width="20" height="14" fill="#B58A2A" transform="skewY(45) translate(0,-400)" opacity="0"/>'
    g += '<path d="M400,236 L420,256 L420,272 L400,252 Z" fill="#B58A2A"/><rect x="335" y="290" width="40" height="60" fill="#D4A437"/>'
    # crowd dots
    import random
    rnd = random.Random(7)
    for _ in range(140):
        x, y = rnd.uniform(0, 640), rnd.uniform(395, 470)
        if 230 < x < 430 and y < 400:
            continue
        g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(4, 7):.1f}" fill="{rnd.choice(["#FFFFFF", "#E8E2D2", "#2A2620", "#FFFFFF"])}"/>'
    if night:
        g += "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((100, 30), (300, 50), (520, 30), (620, 90), (250, 120)))
    return g


def nabawi_scene(night=False):
    sky = "#2A3550" if night else "#CFE6F2"
    g = f'<rect width="640" height="480" fill="{sky}"/><rect y="380" width="640" height="100" fill="#E8E2D2"/>'
    g += '<rect x="60" y="250" width="520" height="130" fill="#F3EBD8"/>' + "".join(
        f'<path d="M{x},380 L{x},320 Q{x+18},296 {x+36},320 L{x+36},380 Z" fill="#B9AE9C"/>' for x in range(80, 560, 56))
    g += '<rect x="250" y="210" width="140" height="44" fill="#E9DCC0"/><path d="M262,214 Q320,120 378,214 Z" fill="#2E8B57"/><path d="M318,130 L320,104 L322,130 Z" fill="#D4A437"/><circle cx="320" cy="108" r="6" fill="#D4A437"/>'
    for x in (90, 180, 460, 550):
        g += f'<rect x="{x-13}" y="70" width="26" height="190" fill="#F3EBD8"/><rect x="{x-17}" y="120" width="34" height="10" fill="#D4A437"/><rect x="{x-17}" y="175" width="34" height="10" fill="#D4A437"/><path d="M{x-13},72 L{x},40 L{x+13},72 Z" fill="#E8E2D2"/>'
    for x in range(30, 640, 90):
        g += f'<path d="M{x},440 L{x},400 M{x-36},400 Q{x},372 {x+36},400 Z" stroke="#F3EBD8" stroke-width="4" fill="#FFFFFF"/>'
    if night:
        g += "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((140, 30), (300, 40), (520, 30), (620, 90), (240, 100)))
    return g


def arabia(city):
    """Simplified Arabian Peninsula map with a marker on Makkah or Madinah."""
    g = '<rect width="640" height="480" fill="#BFDDEB"/>'
    g += '<path d="M120,40 L520,40 L560,120 L600,200 L620,300 L560,360 L470,420 L380,440 L300,470 L260,440 L230,360 L190,280 L150,190 L120,120 Z" fill="#E9D8AE" stroke="#C9B48A" stroke-width="4"/>'
    g += '<path d="M120,40 L80,40 L60,120 L90,200 L130,290 L190,400 L240,470 L0,480 L0,0 L120,0 Z" fill="#D9C8A0"/>'
    x, y, lab = {"makkah": (225, 330, "مَكَّةُ"), "madinah": (210, 220, "المَدينَةُ")}[city]
    other = {"makkah": (210, 220), "madinah": (225, 330)}[city]
    g += f'<circle cx="{other[0]}" cy="{other[1]}" r="8" fill="#8A7A66"/>'
    g += f'<path d="M{x},{y} C{x-26},{y-30} {x-26},{y-62} {x},{y-62} C{x+26},{y-62} {x+26},{y-30} {x},{y} Z" fill="#C8323C"/><circle cx="{x}" cy="{y-42}" r="9" fill="#FFFFFF"/>'
    g += (f'<rect x="{x+30}" y="{y-58}" width="190" height="56" rx="14" fill="{BLACK}"/>'
          f'<text x="{x+125}" y="{y-18}" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="32" fill="{GOLD2}">{lab}</text>')
    return g


def prayer_sky(kind):
    """Sky for each prayer time with a sun / moon position."""
    if kind == "fajr":
        return '<rect width="640" height="480" fill="#2A3550"/><rect y="300" width="640" height="180" fill="#E8A05A" opacity=".6"/>' + _ground("#3A332B")
    if kind == "dhuhr":
        return '<rect width="640" height="480" fill="#9FD0EA"/>' + _sun(320, 90) + _ground()
    if kind == "asr":
        return '<rect width="640" height="480" fill="#BFDDEB"/>' + _sun(500, 190) + _ground()
    if kind == "maghrib":
        return ('<rect width="640" height="480" fill="#F2A35A"/><rect y="0" width="640" height="200" fill="#B5543A" opacity=".5"/>'
                '<circle cx="320" cy="340" r="70" fill="#F8D25A"/>' + _ground("#5E3F25"))
    # isha
    return ('<rect width="640" height="480" fill="#141A2E"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((80, 60), (200, 120), (330, 50), (460, 140), (580, 70), (140, 220), (520, 230)))
            + '<path d="M430,70 A50,50 0 1 0 470,150 A40,40 0 1 1 430,70 Z" fill="#F3EBD8"/>' + _ground("#2A2620"))


def _sun(x, y):
    return f'<circle cx="{x}" cy="{y}" r="46" fill="#F8D25A"/>' + "".join(
        f'<line x1="{x}" y1="{y-60}" x2="{x}" y2="{y-80}" stroke="#F8D25A" stroke-width="8" stroke-linecap="round" transform="rotate({a},{x},{y})"/>' for a in range(0, 360, 30))


def _ground(c="#C9B18A"):
    return f'<rect y="400" width="640" height="80" fill="{c}"/>' + f'<g opacity=".9"><rect x="250" y="330" width="140" height="70" fill="{c}"/><path d="M262,334 Q320,270 378,334 Z" fill="{c}"/><rect x="420" y="270" width="16" height="130" fill="{c}"/><path d="M416,272 L428,250 L440,272 Z" fill="{c}"/></g>'


def plane(x=320, y=240, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<path d="M-220,0 Q-200,-30 -120,-30 L180,-30 Q230,-30 240,0 Q230,30 180,30 L-120,30 Q-200,30 -220,0 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="4"/>'
    g += '<path d="M-14,-24 L-104,-150 L-64,-150 L72,-24 Z M-14,24 L-104,150 L-64,150 L72,24 Z" fill="#D5DEE5" stroke="#9AA3AD" stroke-width="4"/>'
    g += '<path d="M-200,-10 L-240,-90 L-200,-90 L-150,-24 Z" fill="#C8323C"/>'
    g += "".join(f'<circle cx="{xx}" cy="-6" r="7" fill="#2E5E8C"/>' for xx in range(-110, 170, 28))
    g += '<path d="M200,-20 Q226,-16 232,-2 L200,-2 Z" fill="#2E5E8C"/>'
    return g + '</g>'


def suitcase(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-90" width="80" height="110" rx="12" fill="#C8323C"/>'
            '<path d="M-14,-90 L-14,-120 L14,-120 L14,-90" stroke="#2A2620" stroke-width="7" fill="none"/>'
            '<line x1="-20" y1="-80" x2="-20" y2="10" stroke="#9C2A30" stroke-width="5"/><line x1="20" y1="-80" x2="20" y2="10" stroke="#9C2A30" stroke-width="5"/>'
            '<circle cx="-26" cy="28" r="8" fill="#2A2620"/><circle cx="26" cy="28" r="8" fill="#2A2620"/></g>')


def ear_waves(x, y, flip=1):
    return "".join(f'<path d="M{x + flip*r},{y-r} Q{x + flip*(r+14)},{y} {x + flip*r},{y+r}" stroke="#D4A437" stroke-width="6" fill="none" stroke-linecap="round"/>' for r in (20, 38, 56))


def thermometer(x, y):
    return f'<g transform="translate({x},{y}) rotate(30)"><rect x="-6" y="-50" width="12" height="60" rx="6" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="2"/><rect x="-3" y="-20" width="6" height="30" fill="#C8323C"/><circle cx="0" cy="12" r="9" fill="#C8323C"/></g>'


def big_tick():
    return card() + '<path d="M180,250 L280,340 L470,140" stroke="#2E7D6B" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def bus_stop():
    return (SKY + PAVE + '<rect x="470" y="150" width="10" height="250" fill="#5A5A5A"/><rect x="430" y="110" width="90" height="60" rx="10" fill="#2E5E8C"/>'
            f'<text x="475" y="152" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="26" fill="#FFFFFF">حافِلَة</text>'
            '<rect x="80" y="340" width="300" height="16" rx="6" fill="#7A5534"/><rect x="100" y="356" width="12" height="44" fill="#5E3F25"/><rect x="350" y="356" width="12" height="44" fill="#5E3F25"/>')


def runners10(hl):
    g = ['<rect width="640" height="480" fill="#EBD9AE"/><rect y="290" width="640" height="190" fill="#D9C08E"/>']
    for i in range(10):
        x = 600 - i * 62
        on = (i + 1) == hl
        c = "#C8323C" if on else "#8A7A66"
        g.append(f'<g opacity="{"1" if on else ".5"}" transform="translate({x},{290 - (i % 2) * 6}) scale(.7)">'
                 f'<circle cx="0" cy="-150" r="20" fill="#D9A47A"/><path d="M-4,-128 L-10,-60" stroke="{c}" stroke-width="22" stroke-linecap="round"/>'
                 f'<path d="M-10,-60 L-40,-10 M-10,-60 L20,-20 L30,0" stroke="#2A2620" stroke-width="12" stroke-linecap="round" fill="none"/>'
                 f'<path d="M-4,-118 L-36,-90 M-4,-118 L26,-100" stroke="#D9A47A" stroke-width="9" stroke-linecap="round"/></g>')
        g.append(f'<rect x="{x-24}" y="320" width="48" height="40" rx="6" fill="{"#15120D" if on else "#FFFFFF"}"/><text x="{x}" y="351" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="{26 if i < 9 else 22}" fill="{GOLD2 if on else "#15120D"}">{ar(i+1)}</text>')
    return "".join(g)


def runner_bib(n):
    g = '<rect width="640" height="480" fill="#EBD9AE"/><rect y="380" width="640" height="100" fill="#D9C08E"/>'
    g += ('<g transform="translate(320,400) scale(1.7)"><circle cx="0" cy="-200" r="24" fill="#D9A47A"/><path d="M-6,-176 L-14,-90" stroke="#E98A2B" stroke-width="34" stroke-linecap="round"/>'
          '<path d="M-14,-90 L-60,-20 M-14,-90 L34,-40 L46,0" stroke="#2A2620" stroke-width="16" stroke-linecap="round" fill="none"/>'
          '<path d="M-6,-166 L-56,-200 M-6,-166 L44,-196" stroke="#D9A47A" stroke-width="12" stroke-linecap="round"/></g>')
    g += f'<rect x="268" y="150" width="78" height="66" rx="8" fill="#FFFFFF" stroke="#2A2620" stroke-width="3"/><text x="307" y="200" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="44" fill="#15120D">{ar(n)}</text>'
    return g
