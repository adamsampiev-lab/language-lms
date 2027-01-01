"""Level 2, Unit 8 (Prizes): one illustration for every picture id u8_* in public/content/b2/b2u08.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, T_, person, room, svg
from study import classroom, shelves
from work import office
from b2unit1 import LONG
from b2unit5 import sheet, star
from b2unit7 import table

CAST.update({
    "mother8": dict(g="f", skin="m", top="dress", cloth="#6B4A7A", hijab="#EFE3CB"),
    "father8": dict(g="m", skin="m", top="thobe", cloth="#E8DCC4", head="cap", beard="full"),
    "son8": dict(g="m", skin="m", top="shirt", cloth="#2E7D6B", hair="black", beard="none"),
    "speaker8": dict(g="m", skin="t", top="jacket", cloth="#2F3B4C", inner="#FFFFFF", hair="black", beard="short"),
    "zaynab8": dict(g="f", skin="m", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "radiya8": dict(g="f", skin="t", top="dress", cloth="#3F6E5B", hijab="#E9D5EE"),
    "head8": dict(g="m", skin="m", top="jacket", cloth="#2A2620", inner="#FFFFFF", hair="gray", beard="short"),
    "teacher8": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="cap", beard="full"),
    "teacher8b": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "model8": dict(g="m", skin="t", top="shirt", cloth="#2F5D8A", hair="black", beard="none", book="#B8372E"),
    "winner8": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="short"),
})


def cup(x, y, s=1.0, c=GOLD, d="#A8741A", base="#5E3A1E"):
    """A trophy; (x, y) is the middle of its foot."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-46,-172 Q-92,-172 -84,-128 Q-76,-96 -34,-92 M46,-172 Q92,-172 84,-128 Q76,-96 34,-92" fill="none" stroke="{d}" stroke-width="11"/>'
            f'<path d="M-54,-196 L54,-196 Q54,-92 0,-78 Q-54,-92 -54,-196 Z" fill="{c}"/><path d="M-38,-186 Q-38,-116 -14,-96" fill="none" stroke="#FFF3CF" stroke-width="9" stroke-linecap="round"/><rect x="-60" y="-204" width="120" height="13" rx="6" fill="{d}"/>'
            f'<path d="M-9,-82 L9,-82 L15,-44 L-15,-44 Z" fill="{d}"/><ellipse cx="0" cy="-60" rx="17" ry="7" fill="{c}"/><path d="M-34,-32 Q-28,-48 0,-48 Q28,-48 34,-32 Z" fill="{c}"/><rect x="-44" y="-34" width="88" height="34" rx="4" fill="{base}"/><rect x="-24" y="-25" width="48" height="15" rx="2" fill="{c}"/></g>')


def gift(x, y, w, h, c, r):
    """A wrapped box standing on (x, y)."""
    return (f'<g transform="translate({x},{y})"><rect x="{-w / 2}" y="{-h}" width="{w}" height="{h}" rx="5" fill="{c}"/><rect x="-7" y="{-h}" width="14" height="{h}" fill="{r}"/><rect x="{-w / 2}" y="{-h / 2 - 6}" width="{w}" height="12" fill="{r}"/>'
            f'<path d="M0,{-h} Q-34,{-h - 32} -30,{-h - 6} Q-26,{-h + 4} 0,{-h} Q34,{-h - 32} 30,{-h - 6} Q26,{-h + 4} 0,{-h} Z" fill="{r}"/></g>')


def medal(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-64,-190 L-22,-190 L22,-84 L-14,-62 Z" fill="#2E7D6B"/><path d="M64,-190 L22,-190 L-22,-84 L14,-62 Z" fill="#3A9680"/><circle r="84" fill="#A8741A"/><circle r="74" fill="{GOLD}"/><circle r="58" fill="none" stroke="#A8741A" stroke-width="4"/></g>' + star(x, y, 40 * s, "#FFF3CF"))


def stage(c="#7E2F2A"):
    """A hall with a curtain and a wooden stage."""
    g = f'<rect width="640" height="480" fill="{c}"/>' + "".join(f'<path d="M{x},0 L{x + 26},0 L{x + 20},400 L{x + 6},400 Z" fill="#000" opacity=".12"/>' for x in range(0, 640, 52))
    return g + '<rect y="396" width="640" height="84" fill="#B8873A"/><rect y="396" width="640" height="12" fill="#9A6E2C"/>'


def d1():
    return svg(room("living") + person(LONG("father8"), 90, 490, 0.9, "stand", 1, turn=1) + person("mother8", 250, 500, 0.95, "talk", 1, turn=1) + person("son8", 490, 500, 0.98, "carry", -1, turn=-1)
               + gift(490, 440, 124, 62, "#B8372E", GOLD) + gift(560, 470, 74, 60, "#2E5E8C", "#F3EBD8"))


def prize():
    return svg('<rect width="640" height="480" fill="#1F5B4C"/><circle cx="320" cy="230" r="190" fill="#2F7562"/>' + table(400) + cup(320, 402, 1.6) + star(112, 120, 26, GOLD) + star(530, 110, 30, GOLD) + star(88, 290, 18, GOLD) + star(560, 280, 20, GOLD))


def speech():
    g = stage("#1F3A52") + person("speaker8", 320, 440, 1.0, "talk", 1)
    g += '<path d="M200,330 L440,330 L420,480 L220,480 Z" fill="#8E5A32"/><rect x="188" y="318" width="264" height="20" rx="5" fill="#A8702C"/>' + star(320, 404, 28, GOLD)
    return svg(g + '<path d="M262,320 Q256,270 284,250" fill="none" stroke="#23272D" stroke-width="7"/><rect x="274" y="226" width="22" height="34" rx="11" fill="#23272D" transform="rotate(30 285 243)"/>')


def listen():
    return svg(room("living") + person("zaynab8", 160, 500, 1.0, "talk", 1, turn=1) + person("radiya8", 480, 500, 1.0, "stand", -1, turn=-1))


def cups():
    return svg('<rect width="640" height="480" fill="#E6EEF0"/><rect x="60" y="40" width="520" height="352" rx="14" fill="#F6E7C8"/>' + table(392)
               + cup(150, 396, 1.15, "#C7CDD3", "#8E959C") + cup(320, 396, 1.5) + cup(490, 396, 1.02, "#CF8A52", "#96592B"))


def shield():
    g = '<rect width="640" height="480" fill="#E9EEF2"/>' + table(410) + '<path d="M196,412 L444,412 L424,372 L216,372 Z" fill="#5E3A1E"/><path d="M176,72 Q250,88 320,48 Q390,88 464,72 L464,214 Q456,324 320,378 Q184,324 176,214 Z" fill="#7E4E2B"/>'
    g += f'<path d="M200,98 Q262,108 320,78 Q378,108 440,98 L440,212 Q432,302 320,350 Q208,302 200,212 Z" fill="{GOLD}"/><path d="M216,114 Q268,122 320,96 Q372,122 424,114 L424,210 Q416,290 320,332 Q224,290 216,210 Z" fill="#F7DFA0"/>'
    return svg(g + star(320, 160, 32, "#A8741A") + T_(320, 256, "تَقْديرٌ", 60, "#5E3A1E"))


def jury():
    """A committee at a table chooses a winner."""
    g = office() + person(LONG("teacher8"), 130, 480, 0.86, "stand", 1, turn=1) + person(LONG("head8"), 320, 480, 0.86, "stand", 1) + person(LONG("teacher8b"), 510, 480, 0.86, "stand", -1, turn=-1) + table(392)
    for x, c in ((130, "#2E7D6B"), (320, "#B8372E"), (510, "#2E5E8C")):
        g += f'<path d="M{x - 52},414 L{x - 38},382 L{x + 38},382 L{x + 52},414 Z" fill="#FFFDF6" stroke="#C9BFA8" stroke-width="3"/><path d="M{x - 26},392 L{x + 26},392 M{x - 32},402 L{x + 14},402" stroke="{c}" stroke-width="4"/>'
    return svg(g)


def d2():
    return svg(office() + person(LONG("teacher8b"), 320, 470, 0.84, "stand", 1) + person("head8", 130, 500, 1.0, "talk", 1, turn=1) + person("teacher8", 510, 500, 1.0, "stand", -1, turn=-1))


def model():
    return svg(classroom("١٠٠ / ١٠٠") + person("model8", 320, 510, 1.05, "hold", 1))


def party():
    """A school hall decorated for a ceremony."""
    g = stage() + '<path d="M0,52 Q160,116 320,60 T640,52" fill="none" stroke="#F3EBD8" stroke-width="4"/>'
    for i, (x, y) in enumerate(((48, 68), (112, 86), (178, 88), (244, 76), (396, 48), (462, 34), (528, 32), (594, 42))):
        g += f'<path d="M{x - 22},{y} L{x + 22},{y} L{x},{y + 46} Z" fill="{(GOLD, "#3A9680", "#4E9AC7", "#F3EBD8")[i % 4]}"/>'
    g += '<rect x="150" y="150" width="340" height="104" rx="14" fill="#FFFDF6"/>' + T_(320, 222, "مُبارَكٌ!", 64, "#7E2F2A")
    g += '<rect x="200" y="360" width="240" height="90" rx="6" fill="#F3EBD8"/><rect x="190" y="350" width="260" height="16" rx="5" fill="#D8C9A6"/>' + cup(320, 352, 0.44) + gift(240, 352, 56, 44, "#2E5E8C", GOLD) + gift(400, 352, 56, 44, "#2E7D6B", GOLD)
    for x, c in ((64, "#4E9AC7"), (112, GOLD), (536, "#3A9680"), (584, "#E04A50")):
        y = 250 if x in (64, 584) else 210
        g += f'<path d="M{x},{y + 40} Q{x + 10},{y + 100} {x},{y + 180}" fill="none" stroke="#F3EBD8" stroke-width="3"/><ellipse cx="{x}" cy="{y}" rx="32" ry="40" fill="{c}"/><path d="M{x - 7},{y + 48} L{x},{y + 38} L{x + 7},{y + 48} Z" fill="{c}"/>'
    return svg(g)


def shati():
    """The desk of a scholar: her books, a pen and a lamp. No portrait of the real person."""
    g = shelves() + table(392)
    for i, (w, c) in enumerate(((190, "#8C3B4E"), (170, "#2E7D6B"), (184, "#2E5E8C"), (156, "#C98A2E"))):
        y = 392 - 34 * (i + 1)
        g += f'<rect x="{140 - w / 2}" y="{y}" width="{w}" height="32" rx="4" fill="{c}"/><rect x="{140 - w / 2 + 14}" y="{y + 7}" width="6" height="18" fill="{GOLD}"/><rect x="{140 + w / 2 - 22}" y="{y + 7}" width="6" height="18" fill="{GOLD}"/>'
    g += '<path d="M236,398 Q306,366 372,396 Q438,366 508,398 L508,412 Q438,384 372,412 Q306,384 236,412 Z" fill="#FFFDF6" stroke="#C9BFA8" stroke-width="3"/><path d="M430,400 L500,320" stroke="#23272D" stroke-width="9" stroke-linecap="round"/><path d="M430,400 L438,384 L444,390 Z" fill="#D4A437"/>'
    return svg(g + '<path d="M576,392 L576,270 L520,226" fill="none" stroke="#5E656C" stroke-width="10" stroke-linejoin="round"/><path d="M476,250 L520,196 L548,218 L540,262 Z" fill="#B8372E"/><rect x="538" y="380" width="76" height="16" rx="7" fill="#5E656C"/>')


def medal_pic():
    """What a winner gets: a certificate, a gold medal."""
    return svg('<rect width="640" height="480" fill="#1F3A52"/><rect x="36" y="70" width="350" height="270" rx="8" fill="#A8741A"/><rect x="50" y="84" width="322" height="242" rx="4" fill="#FFFDF6"/>' + T_(211, 158, "شَهادَةٌ", 54, "#2E5E8C")
               + "".join(f'<path d="M{211 - w / 2},{y} L{211 + w / 2},{y}" stroke="#C9BFA8" stroke-width="7" stroke-linecap="round"/>' for y, w in ((200, 230), (226, 190), (252, 214))) + '<circle cx="106" cy="292" r="20" fill="#C8323C"/>' + medal(486, 296, 1.25))


def winner():
    return svg(stage("#1F5B4C") + star(110, 110, 28, GOLD) + star(530, 110, 28, GOLD) + star(80, 230, 18, GOLD) + star(562, 230, 18, GOLD) + person("winner8", 320, 510, 1.05, "carry", 1) + sheet(320, 408))


M = {
    'u8_d1': d1(), 'u8_prize': prize(), 'u8_speech': speech(), 'u8_listen': listen(), 'u8_cups': cups(), 'u8_shield': shield(), 'u8_jury': jury(), 'u8_d2': d2(),
    'u8_model': model(), 'u8_party': party(), 'u8_shati': shati(), 'u8_medal': medal_pic(), 'u8_winner': winner(),
}
