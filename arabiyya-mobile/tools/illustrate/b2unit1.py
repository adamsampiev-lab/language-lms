"""Level 2, Unit 1 (Health care): one illustration for every picture id u1_* in public/content/b2/b2u01.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, SKIN, T_, card, clinic_bg, gauge, pain_marks, person, pills, room, sky, sparkle, svg, tick_badge
from food import DISH, bread, meat, plate, rice, scale_dial
from art import _shade
from shop import counter_front

CAST.update({
    "hazim": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="short"),
    "amir": dict(g="m", skin="t", top="shirt", cloth="#2E7D6B", hair="black", beard="none"),
    "patient2": dict(g="m", skin="l", top="shirt", cloth="#6E7FA3", hair="grey", beard="short", wide=22),
    "zaynab2": dict(g="f", skin="m", top="dress", cloth="#2E7D6B", hijab="#F3EBD8", wide=-24),
    "maryam2": dict(g="f", skin="l", top="dress", cloth="#7B2D3B", hijab="#D9C8A6", wide=46),
    "fatima2": dict(g="f", skin="m", top="dress", cloth="#5B4E7A", hijab="#E7D9C0"),
    "honeyman": dict(g="m", skin="t", top="shirt", cloth="#B8873A", hair="black", beard="full"),
    "old2": dict(g="m", skin="t", top="thobe", cloth="#E8DCC4", head="cap", beard="full", wide=30),
})
HONEY = "#E8A317"


def LONG(who):
    """Someone standing further back: the body goes on below `base` (not cut as behind a table)."""
    return dict(CAST[who], long=True)


def honey_jar(x, y, s=1.0, label=True):
    """A glass jar of honey standing on (x, y)."""
    g = (f'<g transform="translate({x},{y}) scale({s})"><path d="M-84,-190 L84,-190 Q104,-176 104,-150 L104,-26 Q104,0 78,0 L-78,0 Q-104,0 -104,-26 L-104,-150 Q-104,-176 -84,-190 Z" fill="{HONEY}"/>'
         f'<path d="M-84,-190 L84,-190 Q98,-180 102,-162 L-102,-162 Q-98,-180 -84,-190 Z" fill="#F7D27A"/><path d="M-88,-140 L-88,-34" stroke="#FFFFFF" stroke-width="10" opacity=".45" stroke-linecap="round"/>'
         f'<rect x="-92" y="-232" width="184" height="46" rx="12" fill="#8E5A32"/><rect x="-92" y="-206" width="184" height="8" fill="#6B4226"/>')
    if label:
        g += '<rect x="-66" y="-126" width="132" height="76" rx="12" fill="#FFF8E6"/>' + T_(0, -74, "عَسَل", 44, "#6B4226")
    return g + "</g>"


def dipper(x, y, s=1.0, r=24):
    rings = "".join(f'<ellipse cx="0" cy="{yy}" rx="{w}" ry="11" fill="#C98F4E" stroke="#8E5A32" stroke-width="3"/>' for yy, w in ((0, 24), (18, 31), (36, 34), (54, 31), (72, 23)))
    drip = f'<path d="M-12,78 Q-14,120 -6,150 Q0,166 6,150 Q12,118 12,78 Z" fill="{HONEY}"/>'
    return f'<g transform="translate({x},{y}) scale({s}) rotate({r})"><rect x="-7" y="-200" width="14" height="200" rx="7" fill="#C98F4E"/>{rings}</g><g transform="translate({x - 30 * s},{y + 6 * s}) scale({s})">{drip}</g>'


def honey_shelves():
    g = '<rect width="640" height="480" fill="#F1E6CF"/>'
    for y in (120, 230):
        g += "".join(honey_jar(x, y, 0.3, False) for x in range(60, 640, 74)) + f'<rect y="{y}" width="640" height="14" fill="#8E5A32"/>'
    return g


def scales(kg_a, kg_b):
    g = card("#E9E4D8")
    for x, kg in ((170, kg_a), (470, kg_b)):
        g += scale_dial(kg, x, 230, 0.8) + f'<rect x="{x - 62}" y="386" width="124" height="54" rx="14" fill="#FFFFFF" stroke="{GOLD}" stroke-width="4"/>' + T_(x, 424, "".join("٠١٢٣٤٥٦٧٨٩"[int(c)] for c in str(kg)) + " كجم", 28, "#1E1A17")
    return svg(g)


def cheese(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,0 L70,-46 L96,0 L96,54 L-90,54 Z" fill="#F2C94C"/><path d="M-90,0 L96,0 L96,54 L-90,54 Z" fill="#E8B92E"/>'
            '<circle cx="-40" cy="28" r="10" fill="#C99414"/><circle cx="20" cy="20" r="8" fill="#C99414"/><circle cx="58" cy="36" r="11" fill="#C99414"/></g>')


def egg(x, y, s=1.0):
    return f'<ellipse cx="{x}" cy="{y}" rx="{24 * s}" ry="{31 * s}" fill="#FBF3E4" stroke="#D8C9AC" stroke-width="3"/>'


def grain_bowl(x, y, s=1.0):
    dots = "".join(f'<ellipse cx="{-62 + (i * 29) % 126}" cy="{-8 - (i * 7) % 26}" rx="7" ry="4.5" fill="{c}"/>' for i, c in enumerate(["#D9A441", "#B87408", "#E8C266"] * 7))
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-84,0 Q0,-66 84,0 Z" fill="#D9A441"/>{dots}<path d="M-94,-4 L94,-4 Q84,72 0,74 Q-84,72 -94,-4 Z" fill="#8E5A32"/><rect x="-96" y="-10" width="192" height="14" rx="7" fill="#6B4226"/></g>'


def pizza(x, y, s=1.0):
    tops = "".join(f'<circle cx="{a}" cy="{b}" r="17" fill="#B8372E"/>' for a, b in ((-70, -34), (10, -58), (74, -16), (-30, 24), (48, 44), (-84, 28)))
    leaves = "".join(f'<ellipse cx="{a}" cy="{b}" rx="13" ry="7" fill="#3F7F3A" transform="rotate({r} {a} {b})"/>' for a, b, r in ((-28, -40, 30), (44, -40, -40), (16, 2, 20), (-56, 60, -20), (96, 24, 50)))
    cuts = '<path d="M-120,-70 L120,70 M120,-70 L-120,70 M0,-120 L0,120" stroke="#C98F2E" stroke-width="4"/>'
    return f'<g transform="translate({x},{y}) scale({s},{s * .72})"><circle r="150" fill="#FFFFFF"/><circle r="136" fill="#D99A4A"/><circle r="116" fill="#F4C64F"/>{cuts}{tops}{leaves}</g>'


def burger(x, y, s=1.0):
    seeds = "".join(f'<ellipse cx="{a}" cy="{b}" rx="7" ry="4" fill="#FBE7C0"/>' for a, b in ((-60, -76), (-20, -98), (24, -92), (62, -72), (0, -72)))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-120,-30 Q-116,-124 0,-124 Q116,-124 120,-30 Z" fill="#D08A3C"/>{seeds}'
            '<path d="M-128,-30 Q-104,-6 -80,-26 Q-56,-4 -32,-26 Q-8,-4 16,-26 Q40,-4 64,-26 Q90,-4 128,-30 L128,-36 L-128,-36 Z" fill="#6FAA3C"/><path d="M-116,-14 L116,-14 L74,16 L40,-6 L-10,18 L-50,-6 L-90,10 Z" fill="#F4C64F"/>'
            '<rect x="-120" y="-4" width="240" height="36" rx="17" fill="#6B3A22"/><path d="M-116,34 L116,34 Q118,74 86,76 L-86,76 Q-118,74 -116,34 Z" fill="#D08A3C"/></g>')


def tea_glass(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="110" ry="24" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/><path d="M-52,-130 L52,-130 Q34,-70 48,-4 L-48,-4 Q-34,-70 -52,-130 Z" fill="#B5511E"/>'
            '<path d="M-58,-154 L58,-154 L52,-130 L-52,-130 Z" fill="#EAF3F7"/><path d="M-40,-120 Q-26,-70 -36,-16" stroke="#FFFFFF" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/></g>')


def cube(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-26,-14 L0,-28 L26,-14 L26,16 L0,30 L-26,16 Z" fill="#FFFFFF" stroke="#C9C2B4" stroke-width="3" stroke-linejoin="round"/><path d="M-26,-14 L0,0 L26,-14 M0,0 L0,30" stroke="#C9C2B4" stroke-width="3" fill="none"/></g>'


def salad_bowl():
    bits = ""
    cols = ("#C8323C", "#F2C230", "#7FB04A", "#E98A2B", "#7B2D6B", "#FBE7A8")
    for i in range(44):
        x, y = 178 + (i * 53) % 288, 232 - (i * 31) % 74
        bits += f'<circle cx="{x}" cy="{y}" r="{17 + i % 3 * 3}" fill="{cols[i % 6]}"/><path d="M{x - 8},{y - 6} Q{x},{y - 12} {x + 8},{y - 6}" stroke="#FFFFFF" stroke-width="3" fill="none" opacity=".5"/>'
    return svg(card("#E9E4D8") + '<ellipse cx="320" cy="404" rx="190" ry="24" fill="#CDBF9F"/>' + bits
               + '<path d="M140,232 L500,232 Q484,396 320,400 Q156,396 140,232 Z" fill="#DCEBF2" opacity=".6"/><path d="M168,256 Q186,350 250,380" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/><rect x="132" y="224" width="376" height="16" rx="8" fill="#BFD6E0"/>')


def palm_hand(x, y, s=1.0, skin=SKIN["m"]):
    """An open hand, palm up, seen from the side."""
    d = _shade(skin, 0.84)
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-250,40 L-250,-34 Q-150,-40 -90,-24 Q-30,-8 40,-20 Q110,-34 180,-30 Q206,-26 202,-10 Q190,4 130,8 Q196,10 192,26 Q186,40 122,38 Q170,44 160,58 Q148,70 60,72 Q-40,88 -120,66 Q-180,46 -250,40 Z" fill="{skin}"/>'
            f'<path d="M40,8 L130,8 M44,38 L122,38 M-90,-24 Q-60,4 -10,6" stroke="{d}" stroke-width="5" fill="none" stroke-linecap="round"/><rect x="-268" y="-48" width="44" height="102" rx="8" fill="#FFFFFF"/></g>')


def d1():
    g = room("living") + person(LONG("hazim"), 170, 430, 0.92, "talk", 1, turn=1) + person(LONG("amir"), 474, 430, 0.92, "belly", -1, turn=-1)
    return svg(g + pain_marks(474, 446, 58, n=5))


def d2():
    g = clinic_bg() + person("doctor_m", 166, 500, 1.02, "talk", 1, turn=1) + person("patient2", 474, 500, 1.02, "self", -1, turn=-1)
    return svg(g + gauge(320, 92, 0.5, 0.95) + f'<path d="M412,132 L412,56 M392,78 L412,52 L432,78" stroke="{RED}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def d3():
    g = clinic_bg() + person("doctor_m", 166, 500, 1.02, "talk", 1, turn=1) + person("patient2", 474, 500, 1.02, "wave", -1, turn=-1)
    return svg(g + gauge(320, 92, 0.5, 0.42) + tick_badge(410, 92, 30))


def shop():
    g = honey_shelves() + person("honeyman", 456, 500, 1.0, "stand", -1, turn=-1) + person("amir", 166, 500, 1.0, "talk", 1, turn=1) + counter_front(404)
    return svg(g + honey_jar(318, 420, 0.5) + honey_jar(420, 420, 0.4, False))


def belly():
    return svg(room("living") + person(LONG("amir"), 310, 420, 1.0, "belly", 1) + pain_marks(310, 446, 64, n=6))


def honey():
    return svg(card("#F1E6CF") + '<ellipse cx="290" cy="420" rx="170" ry="22" fill="#D9C49A"/>' + honey_jar(280, 416, 1.4) + dipper(492, 210, 1.05))


def pills_hand():
    return svg(card("#E9E4D8") + palm_hand(330, 360, 1.15) + pills(330, 318, 1.35)
               + '<g transform="translate(392,150) rotate(118)"><rect x="-54" y="-86" width="108" height="150" rx="18" fill="#C46A2C"/><rect x="-44" y="-52" width="88" height="66" rx="6" fill="#FFFFFF"/><rect x="-14" y="-38" width="28" height="38" rx="4" fill="#C8323C"/></g>'
               + pills(300, 236, 0.7))


def well(p="amir"):
    return svg(sky("#CFE6F2") + '<rect y="380" width="640" height="100" fill="#8DBE62"/>' + person(p, 300, 510, 1.14, "wave", -1) + sparkle(500, 110, 22) + sparkle(120, 170, 14) + tick_badge(520, 220, 34))


def doctor_f():
    return svg(clinic_bg() + person("doctor_f", 166, 500, 1.02, "talk", 1, turn=1) + person("fatima2", 474, 500, 1.02, "head", -1, turn=-1) + pain_marks(470, 190, 78, n=5))


def fatima():
    paper = '<g transform="translate(322,330) rotate(-6)"><rect x="-44" y="-58" width="88" height="116" rx="6" fill="#FFFFFF" stroke="#C9C2B4" stroke-width="3"/>' + "".join(f'<rect x="-30" y="{yy}" width="{w}" height="7" rx="3" fill="{c}"/>' for yy, w, c in ((-40, 60, "#2E8B57"), (-22, 48, "#2E8B57"), (-4, 56, "#2E8B57"), (18, 60, RED), (36, 44, RED))) + "</g>"
    return svg(clinic_bg() + person("fatima2", 478, 500, 1.02, "stand", -1, turn=-1) + person("doctor_f", 162, 500, 1.02, "shake", 1, turn=1) + paper)


def friends():
    return svg(room("living") + person("zaynab2", 176, 500, 1.04, "stand", 1, turn=1) + person("maryam2", 464, 500, 1.04, "stand", -1, turn=-1))


def compare():
    return svg(sky("#CFE6F2") + '<rect y="380" width="640" height="100" fill="#8DBE62"/>' + person("fatman", 176, 500, 1.04, "stand", 1) + person("thinman", 474, 500, 1.04, "wave", 1))


def table_scene():
    return svg('<rect width="640" height="480" fill="#EFE6D4"/><rect y="210" width="640" height="270" fill="#FBF8EE"/><rect y="210" width="640" height="10" fill="#E3DCCD"/>'
               + DISH["fish"](170, 330, 0.62) + DISH["chicken"](470, 330, 0.62) + DISH["meat"](320, 420, 0.62) + DISH["fruit"](320, 250, 0.5))


def past():
    g = room("living") + person("old2", 176, 500, 1.02, "talk", 1, turn=1) + person("amir", 474, 500, 1.02, "stand", -1, turn=-1)
    return svg(g + f'<rect x="206" y="20" width="228" height="86" rx="20" fill="#FFFFFF" stroke="{GOLD}" stroke-width="4"/>' + bread(262, 66, 0.24) + DISH["meat"](376, 74, 0.26))


def food_past():
    g = card("#F1E6CF") + '<rect y="330" width="640" height="150" fill="#A8713F"/><rect y="330" width="640" height="12" fill="#8E5A32"/>'
    return svg(g + bread(160, 290, 0.8) + cheese(420, 270, 1.0) + grain_bowl(220, 390, 0.95) + egg(400, 400) + egg(452, 408) + egg(504, 398) + egg(428, 366) + egg(478, 366))


def food_now():
    g = card("#E9E4D8") + '<rect y="330" width="640" height="150" fill="#5D6B78"/><rect y="330" width="640" height="12" fill="#46525C"/>'
    return svg(g + pizza(250, 320, 1.25) + '<g transform="translate(530,400)"><path d="M-48,-190 L48,-190 L36,0 L-36,0 Z" fill="#C8323C"/><rect x="-56" y="-206" width="112" height="20" rx="8" fill="#FFFFFF"/><path d="M8,-206 L22,-270 L52,-276" stroke="#FFFFFF" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def tea_sugar():
    return svg(card("#E9E4D8") + tea_glass(250, 390, 1.6) + cube(470, 380) + cube(524, 392) + cube(496, 340) + cube(300, 104, 0.9) + '<path d="M300,60 L300,20" stroke="#9AA3AD" stroke-width="6" stroke-linecap="round" stroke-dasharray="4 14"/>')


M = {
    'u1_d1': d1(), 'u1_d2': d2(), 'u1_d3': d3(), 'u1_shop': shop(), 'u1_belly': belly(), 'u1_honey': honey(), 'u1_pills': pills_hand(), 'u1_well': well(), 'u1_well_f': well("fatima2"),
    'u1_doctor_f': doctor_f(), 'u1_fatima': fatima(), 'u1_friends': friends(), 'u1_scales': scales(55, 90), 'u1_compare': compare(), 'u1_table': table_scene(), 'u1_past': past(),
    'u1_food_past': food_past(), 'u1_food_now': food_now(), 'u1_tea_sugar': tea_sugar(), 'u1_burger': svg(card("#E9E4D8") + plate(320, 366, 1.9) + burger(320, 290, 1.25)),
    'u1_fish': svg(card("#E9E4D8") + DISH["fish"](320, 300, 1.5)), 'u1_rice_meat': svg(card("#E9E4D8") + rice(320, 350, 1.35) + meat(320, 250, 0.72)), 'u1_fruit_salad': salad_bowl(),
}
