"""The holiday for Unit 16: Eid, zakat al-fitr, travel by air/sea/land, river Nile, village, capital, mountains, museums, libraries, farm, scouts,
Hijri month cards, flags of India/Gambia/Ghana, dialogue scenes."""
import random
import sys; sys.path.insert(0, '.')
from health import *  # noqa
from health import T_, P, sparkle, split, two, tick_badge
from art import CAST, person, svg, room, landmark, GOLD, GOLD2, BLACK, SKIN, label, _shade
from kit import card
from places import village, sea, city_skyline, flagx
from weather import sky, cloud, sun, dunes, pine, desert as desert_scene
from hajj import lantern, sheep, mosque_v, tents, crowd
from study import classroom
from home import sofa, palm, living
from food import dates, rice
from daily import bus

CAST.update({
    "son16": dict(g="m", skin="l", top="shirt", cloth="#5A7FA8", hair="black", beard="none"),
    "father16": dict(g="m", skin="l", top="jacket", cloth="#2A2A2E", inner="#E8E2D2", hair="grey", beard="full"),
    "ahmad16": dict(g="m", skin="m", top="shirt", cloth="#2E7D6B", hair="black", beard="none"),
    "nada": dict(g="f", skin="m", top="dress", cloth="#7B2D3B", hijab="#2A2A2E"),
    "dad16": dict(g="m", skin="m", top="shirt", cloth="#F3EBD8", hair="black", beard="short", glasses=True),
    "poor1": dict(g="m", skin="t", top="kameez", cloth="#A89A80", hair="grey", beard="full"),
    "poor2": dict(g="f", skin="t", top="dress", cloth="#8C7356", hijab="#6B5E4A"),
    "scout": dict(g="m", skin="m", top="shirt", cloth="#6B7F3A", hair="black", beard="none", bag=True),
    "farmer": dict(g="m", skin="t", top="thobe", cloth="#E8E2D2", head="ghutra", ghutra="white", beard="full"),
})


def ship(x=320, y=330, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-260,-20 L260,-20 L220,60 L-230,60 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="4"/>'
            f'<rect x="-260" y="20" width="520" height="14" fill="#2E5E8C"/><rect x="-180" y="-80" width="330" height="60" rx="6" fill="#F3F3F0" stroke="#9AA3AD" stroke-width="3"/>'
            f'<rect x="-120" y="-130" width="200" height="50" rx="6" fill="#F3F3F0" stroke="#9AA3AD" stroke-width="3"/><rect x="0" y="-180" width="40" height="50" fill="{RED}"/>'
            + "".join(f'<circle cx="{xx}" cy="-50" r="8" fill="#2E5E8C"/>' for xx in range(-160, 140, 30)) + '</g>')


def sea_ship():
    return svg(sky("#8EC3EA", "#DDEFF9") + '<rect y="300" width="640" height="180" fill="#2E86B8"/>' + ship(320, 330, 0.95)
               + "".join(f'<path d="M{x},{y} q20,-12 40,0 t40,0" stroke="#BFE3F5" stroke-width="5" fill="none"/>' for x, y in ((40, 420), (420, 440), (230, 460))))


def plane_sky():
    from pray import plane
    return svg(sky("#7FB8E6", "#D7ECF8") + cloud(120, 380, 1.2) + cloud(520, 120, 0.9) + plane(320, 230, 0.95))


def river_scene(nile=True):
    g = sky("#BFE0F2", "#F3E7CE") + sun(540, 80, 40, False) + '<rect y="250" width="640" height="230" fill="#D9C8A0"/>'
    g += '<path d="M260,250 Q300,320 230,380 Q170,440 260,480 L440,480 Q350,430 410,370 Q470,310 380,250 Z" fill="#3E8EC4"/>'
    g += palm(140, 340, 0.6) + palm(90, 300, 0.45) + palm(520, 330, 0.6) + palm(570, 290, 0.45)
    if nile:
        g += '<g transform="translate(560,250) scale(.35)">' + '<path d="M-150,0 L0,-160 L150,0 Z" fill="#D9B46A"/><path d="M0,-160 L150,0 L60,0 Z" fill="#B99550"/></g>'
    g += '<path d="M300,330 L360,330 L350,345 L310,345 Z" fill="#8C5A3C"/><path d="M328,330 L328,290 L352,326 Z" fill="#FFFFFF"/>'
    return svg(g)


def mountains_scene(people=""):
    g = sky("#9FD0EA", "#E3F1F8") + '<path d="M0,330 L110,170 L190,260 L300,110 L410,240 L500,150 L640,320 L640,480 L0,480 Z" fill="#7E8C99"/>'
    g += '<path d="M270,150 L300,110 L330,150 L312,142 L300,156 L288,144 Z M475,185 L500,150 L525,185 L508,178 Z M90,200 L110,170 L130,200 Z" fill="#FFFFFF"/>'
    g += '<path d="M0,360 Q160,320 320,350 T640,340 L640,480 L0,480 Z" fill="#7FA85A"/>' + pine(80, 390, 0.6) + pine(560, 400, 0.7) + pine(600, 380, 0.5)
    return svg(g + people)


def museum():
    g = sky("#CFE6F2") + '<rect y="400" width="640" height="80" fill="#D8D2C4"/>'
    g += '<path d="M120,170 L320,90 L520,170 Z" fill="#E8E2D2" stroke="#B9AE9C" stroke-width="4"/><rect x="120" y="170" width="400" height="20" fill="#D8D2C4"/>'
    g += "".join(f'<rect x="{x}" y="190" width="26" height="190" fill="#F3EEE4" stroke="#C9BFA8" stroke-width="2"/>' for x in range(145, 500, 62))
    g += '<rect x="110" y="380" width="420" height="20" fill="#C9BFA8"/>' + T_(320, 152, "مُتْحَفٌ", 30, "#5A4E3A")
    return svg(g)


def library():
    g = '<rect width="640" height="480" fill="#EFE6D4"/><rect y="400" width="640" height="80" fill="#B9A588"/>'
    cols = ["#7B2D3B", "#2F3B4C", "#2E5E8C", "#8C3B2E", "#2E7D6B", "#D4A437"]
    for sx in (40, 340):
        g += f'<rect x="{sx}" y="60" width="260" height="340" fill="#8E5A32"/>'
        for r in range(5):
            y = 80 + r * 64
            g += f'<rect x="{sx+10}" y="{y+50}" width="240" height="8" fill="#6A3E22"/>'
            x = sx + 14
            rnd = random.Random(sx + r)
            while x < sx + 240:
                w = rnd.choice((12, 14, 16, 18))
                h = rnd.choice((38, 42, 46))
                g += f'<rect x="{x}" y="{y+50-h}" width="{w}" height="{h}" fill="{rnd.choice(cols)}"/>'
                x += w + 2
    return svg(g)


def farm():
    g = sky("#BFE0F2", "#EAF4FA") + '<rect y="280" width="640" height="200" fill="#8DBE62"/>'
    g += "".join(f'<path d="M{-40 + i*90},480 L{200 + i*30},280" stroke="#6E9B4A" stroke-width="10"/>' for i in range(9))
    g += '<rect x="400" y="190" width="170" height="110" fill="#A0523C"/><polygon points="390,195 485,130 580,195" fill="#7A3B2E"/><rect x="460" y="240" width="50" height="60" fill="#F3EBD8"/>'
    g += person("farmer", 200, 470, 0.75, "wave", -1) + sheep(560, 420, 0.4, -1)
    return svg(g)


def scouts():
    body = ('<rect width="640" height="480" fill="#9FD0EA"/><path d="M0,330 L110,170 L190,260 L300,110 L410,240 L500,150 L640,320 L640,480 L0,480 Z" fill="#7E8C99"/>'
            '<path d="M0,380 Q320,340 640,390 L640,480 L0,480 Z" fill="#A38B6C"/>')
    body += person("scout", 220, 520, 0.85, "point", 1, turn=1) + person("ahmad16", 420, 520, 0.85, "stand", -1, turn=-1)
    body += f'<path d="M150,120 L150,40 L200,60 L150,80" fill="{RED}" stroke="#6E6258" stroke-width="4"/>'
    return svg(body)


def team():
    g = sky("#CFE6F2") + '<rect y="400" width="640" height="80" fill="#8DBE62"/>'
    for i, (p, x) in enumerate((("scout", 120), ("ahmad16", 250), ("son16", 390), ("scout", 520))):
        g += person(p, x, 500, 0.75, "wave" if i % 2 else "stand", 1 if i < 2 else -1)
    return svg(g)


def capital():
    g = sky("#BFE0F2", "#EAF4FA") + city_skyline(1.1, 420) + '<rect y="420" width="640" height="60" fill="#9AA3AD"/>'
    g += '<rect x="300" y="60" width="40" height="360" fill="#D8D2C4"/><path d="M300,60 L320,20 L340,60 Z" fill="#D8D2C4"/><ellipse cx="320" cy="120" rx="34" ry="14" fill="#9FC3D8"/>'
    return svg(g)


def helps():
    g = sky("#BFE0F2") + '<rect y="330" width="640" height="150" fill="#8DBE62"/>'
    g += person("farmer", 200, 520, 1.0, "shake", 1, turn=1) + person("ahmad16", 440, 520, 0.95, "shake", -1, turn=-1)
    g += '<path d="M290,410 L350,410 L360,470 L280,470 Z" fill="#C98A3B"/>' + "".join(f'<circle cx="{x}" cy="405" r="14" fill="#C8323C"/>' for x in (300, 322, 344))
    return svg(g)


def sons():
    g = room("living")
    for p, x in (("son16", 140), ("ahmad16", 270), ("boy", 400), ("scout", 520)):
        g += person(p, x, 520, 0.75, "stand", 1)
    return svg(g)


def poor():
    return svg(room("street") + person("poor1", 230, 520, 1.0, "stand", 1, turn=1) + person("poor2", 420, 520, 0.95, "stand", -1, turn=-1))


def sack(x, y, s=1.0, c="#E2D3A8"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,-100 Q0,-120 60,-100 L80,60 Q0,80 -80,60 Z" fill="{c}" stroke="#B9A57A" stroke-width="4"/>'
            f'<path d="M-50,-100 Q0,-80 50,-100" stroke="#8C7356" stroke-width="8" fill="none"/></g>')


def saa_measure(x=320, y=300, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})"><path d="M-110,-90 L110,-90 L90,90 L-90,90 Z" fill="#C98A3B"/><ellipse cx="0" cy="-90" rx="110" ry="26" fill="#A8692A"/>'
    rnd = random.Random(3)
    g += "".join(f'<ellipse cx="{rnd.uniform(-90, 90):.0f}" cy="{rnd.uniform(-100, -84):.0f}" rx="7" ry="4" fill="#F3EEE2"/>' for _ in range(60))
    return g + '</g>'


def saa_card():
    return svg(card("#E9E4D8") + '<ellipse cx="320" cy="420" rx="170" ry="22" fill="#00000018"/>' + saa_measure(320, 300, 1.15))


def zakat():
    g = room("street") + saa_measure(250, 350, 0.85) + sack(90, 430, 0.7) + sack(400, 430, 0.7, "#D9C8A0")
    return svg(g + person("dad16", 545, 470, 0.72, "point", -1, turn=-1))


def gives():
    g = room("street") + person("dad16", 190, 520, 1.0, "shake", 1, turn=1) + person("poor1", 470, 520, 1.0, "shake", -1, turn=-1)
    g += sack(320, 400, 0.45)
    return svg(g)


def family_visit():
    g = room("living") + sofa(320, 420, 1.4)
    for p, x, sc in (("grandpa", 190, 0.85), ("grandma", 330, 0.8), ("dad16", 470, 0.85)):
        g += person(p, x, 500, sc, "stand", 1 if x < 320 else -1)
    return svg(g)


def eid_card():
    g = '<rect width="640" height="480" fill="#F3EBD8"/><rect x="40" y="40" width="560" height="400" rx="20" fill="#FFFFFF" stroke="' + GOLD + '" stroke-width="10"/>'
    g += lantern(140, 180, 0.9) + lantern(500, 170, 0.9, RED)
    g += '<path d="M300,110 A60,60 0 1 0 352,206 A48,48 0 1 1 300,110 Z" fill="' + GOLD + '"/>'
    g += T_(320, 330, "عيدٌ مُبارَكٌ", 64, "#15120D") + sparkle(200, 380, 14) + sparkle(450, 380, 14)
    return svg(g)


def person_one():
    return svg(room("living") + person("ahmad16", 320, 520, 1.15, "stand", 1) + '<path d="M450,180 L400,220" stroke="' + GOLD + '" stroke-width="0"/>')


def travels():
    from travel import bag, terminal
    return svg(terminal() + person("dad16", 280, 520, 1.0, "stand", 1, turn=1) + bag(400, 470, 0.55, "#2E5E8C")
               + f'<path d="M520,420 L600,420 M580,404 L600,420 L580,436" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def sees():
    body = sky("#BFE0F2", "#F3E7CE") + '<rect y="300" width="640" height="180" fill="#D9C8A0"/>'
    body += '<g transform="translate(470,300) scale(.6)"><path d="M-180,0 L0,-200 L180,0 Z" fill="#D9B46A"/><path d="M0,-200 L180,0 L70,0 Z" fill="#B99550"/></g>'
    body += person("ahmad16", 200, 520, 1.0, "point", 1, turn=1)
    return svg(body)


def near():
    g = room("office") + person("son16", 160, 520, 0.95, "stand", 1, turn=1) + person("father16", 470, 520, 0.95, "wave", -1, turn=-1)
    g += f'<path d="M250,300 L360,300 M340,282 L360,300 L340,318" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def month_card(i, name):
    g = card("#E9E4D8") + '<rect x="150" y="80" width="340" height="320" rx="20" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/>'
    g += f'<rect x="150" y="80" width="340" height="110" rx="20" fill="{BLACK}"/><rect x="150" y="160" width="340" height="30" fill="{BLACK}"/>'
    g += "".join(f'<rect x="{x}" y="62" width="14" height="40" rx="7" fill="#9AA3AD"/>' for x in (230, 396))
    g += T_(320, 160, "".join("٠١٢٣٤٥٦٧٨٩"[int(c)] for c in str(i)), 60, GOLD2) + T_(320, 320, name, 46, "#15120D")
    if i == 9:
        g += '<path d="M440,230 A26,26 0 1 0 462,270 A21,21 0 1 1 440,230 Z" fill="' + GOLD + '"/>'
    if i == 12:
        g += '<g transform="translate(450,260) scale(.25)">' + kaaba3d(0, 100, 1) + '</g>'
    return svg(g)


def big_number(n):
    return svg('<rect width="640" height="480" fill="#7FB8E6"/>' + T_(320, 320, "٠١٢٣٤٥٦٧٨٩"[n], 220, "#15120D"))


def flag3(c, x, y, w):
    h = w * 2 / 3
    cid = f"f3{c}"
    g = f'<g transform="translate({x},{y})"><clipPath id="{cid}"><rect width="{w}" height="{h}" rx="{w*0.05}"/></clipPath><g clip-path="url(#{cid})">'
    if c == "india":
        g += f'<rect width="{w}" height="{h/3}" fill="#FF9933"/><rect y="{h/3}" width="{w}" height="{h/3}" fill="#FFFFFF"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#138808"/>'
        g += f'<circle cx="{w/2}" cy="{h/2}" r="{h*0.12}" fill="none" stroke="#000080" stroke-width="4"/>'
    elif c == "gambia":
        g += f'<rect width="{w}" height="{h}" fill="#3A7728"/><rect width="{w}" height="{h*0.4}" fill="#CE1126"/><rect y="{h*0.4}" width="{w}" height="{h*0.2}" fill="#FFFFFF"/><rect y="{h*0.44}" width="{w}" height="{h*0.12}" fill="#0C1C8C"/>'
    elif c == "ghana":
        g += f'<rect width="{w}" height="{h/3}" fill="#CE1126"/><rect y="{h/3}" width="{w}" height="{h/3}" fill="#FCD116"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#006B3F"/>' + _star(w / 2, h / 2, h * 0.15, "#000000")
    elif c == "ethiopia":
        g += f'<rect width="{w}" height="{h/3}" fill="#078930"/><rect y="{h/3}" width="{w}" height="{h/3}" fill="#FCDD09"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#DA121A"/><circle cx="{w/2}" cy="{h/2}" r="{h*0.2}" fill="#0F47AF"/>' + _star(w / 2, h / 2, h * 0.13, "#FCDD09")
    elif c == "comoros":
        g += "".join(f'<rect y="{h*i/4}" width="{w}" height="{h/4+1}" fill="{c_}"/>' for i, c_ in enumerate(["#FFC61E", "#FFFFFF", "#CE1126", "#3A75C4"]))
        g += f'<polygon points="0,0 {w*0.45},{h/2} 0,{h}" fill="#3D8E33"/><circle cx="{w*0.13}" cy="{h/2}" r="{h*0.15}" fill="#FFFFFF"/><circle cx="{w*0.17}" cy="{h/2}" r="{h*0.13}" fill="#3D8E33"/>'
    elif c == "jordan":
        g += f'<rect width="{w}" height="{h/3}" fill="#000000"/><rect y="{h/3}" width="{w}" height="{h/3}" fill="#FFFFFF"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#007A3D"/><polygon points="0,0 {w*0.5},{h/2} 0,{h}" fill="#CE1126"/>' + _star(w * 0.16, h / 2, h * 0.08, "#FFFFFF")
    return g + f'</g><rect width="{w}" height="{h}" rx="{w*0.05}" fill="none" stroke="#1E1A17" stroke-opacity=".25" stroke-width="2"/></g>'


AR16 = {"india": "الهِنْدُ", "gambia": "غامْبِيا", "ghana": "غانا", "ethiopia": "أَثْيوبْيا", "comoros": "جُزُرُ القَمَرِ", "jordan": "الأُرْدُنُّ"}


def flag_card(c):
    from art import _star as _s  # noqa
    g = sky("#BFE0F2", "#EAF4FA") + '<path d="M0,330 Q160,300 320,330 T640,320 L640,480 L0,480 Z" fill="#A9C97A"/>'
    g += '<rect x="226" y="70" width="10" height="300" rx="5" fill="#6E6258"/><circle cx="231" cy="66" r="10" fill="' + GOLD + '"/>' + flag3(c, 236, 80, 210)
    return svg(g + label(AR16[c], 320, 440))


from art import _star  # noqa: E402


def desert_trip():
    from weather import tent
    return svg(sky("#9FD2F0", "#EAF4FA") + dunes() + tent(420, 400, 0.9) + person("ahmad16", 200, 500, 0.7, "wave", 1))


def d1():
    g = room("living") + sofa(320, 430, 1.5) + person("son16", 210, 510, 1.0, "talk", 1, turn=1) + person("father16", 440, 510, 1.0, "stand", -1, turn=-1)
    g += lantern(560, 150, 0.6)
    return svg(g)


def d2():
    g = room("living") + person("father16", 130, 520, 0.95, "talk", 1, turn=1) + person("ahmad16", 330, 520, 0.9, "stand", -1, turn=-1) + person("nada", 500, 520, 0.88, "stand", -1, turn=-1)
    g += '<rect x="220" y="50" width="200" height="120" rx="8" fill="#FFFFFF" stroke="' + GOLD + '" stroke-width="6"/>'
    g += '<g transform="translate(320,150) scale(.3)"><path d="M-180,0 L0,-200 L180,0 Z" fill="#D9B46A"/><path d="M0,-200 L180,0 L70,0 Z" fill="#B99550"/></g>'
    return svg(g)


def d3():
    g = classroom("") + person("teacher", 120, 520, 0.9, "talk", 1, turn=1)
    for p, x in (("son16", 290), ("ahmad16", 400), ("boy", 510)):
        g += person(p, x, 520, 0.7, "stand", -1, turn=-1)
    return svg(g)


def r_trips():
    a = svg(sky("#BFE0F2") + '<rect y="330" width="640" height="150" fill="#8DBE62"/>' + person("farmer", 220, 520, 1.0, "stand", 1, turn=1) + person("ahmad16", 440, 520, 0.95, "stand", -1, turn=-1))
    b = river_scene()
    return split(a, b, "القَرْيَةُ", "القاهِرَةُ")


def r_cairo():
    g = sky("#BFE0F2", "#F3E7CE") + '<rect y="330" width="640" height="150" fill="#D9C8A0"/>'
    g += '<g transform="translate(470,330) scale(.7)"><path d="M-180,0 L0,-200 L180,0 Z" fill="#D9B46A"/><path d="M0,-200 L180,0 L70,0 Z" fill="#B99550"/></g>'
    g += '<g transform="translate(250,330) scale(.4)"><path d="M-180,0 L0,-200 L180,0 Z" fill="#D9B46A"/><path d="M0,-200 L180,0 L70,0 Z" fill="#B99550"/></g>'
    from pray import plane
    g += plane(160, 110, 0.35) + person("student15", 330, 520, 0.85, "wave", -1)
    return svg(g)
