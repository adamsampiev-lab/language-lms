"""Level 2, Unit 7 (The Arabic language): one illustration for every picture id u7_* in public/content/b2/b2u07.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, person, room, sky, svg
from home import palm
from study import college, laptop, shelves
from travel import bag, terminal
from weather import sun
from b2unit1 import LONG
from b2unit2 import open_book
from b2unit5 import camel_at, words

CAST.update({
    "first7": dict(g="f", skin="m", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "second7": dict(g="f", skin="l", top="dress", cloth="#3F6E5B", hijab="#E9D5EE", book="#2E5E8C"),
    "learner7": dict(g="f", skin="m", top="dress", cloth="#5B4E7A", hijab="#EFE3CB"),
    "mother7": dict(g="f", skin="m", top="dress", cloth="#6B4A7A", hijab="#EFE3CB"),
    "nasir7": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="none"),
    "harun7": dict(g="m", skin="t", top="thobe", cloth="#E8DCC4", head="cap", beard="full"),
    "sharif7": dict(g="m", skin="m", top="shirt", cloth="#2E7D6B", hair="black", beard="short"),
    "caller7": dict(g="m", skin="m", top="jacket", cloth="#1F2A3D", inner="#FFFFFF", hair="black", beard="short"),
    "seeker7": dict(g="m", skin="t", top="thobe", cloth="#DDE6EA", head="cap", beard="none", book="#A0723C"),
    "rashida7": dict(g="f", skin="t", top="dress", cloth="#2E7D6B", hijab="#F3EBD8", book="#B8372E"),
    "scholar7": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", beard="full", book="#8C3B4E"),
    "scholar7b": dict(g="m", skin="t", top="thobe", cloth="#C9A66B", head="ghutra", ghutra="white", beard="full"),
    "nomad7": dict(g="m", skin="t", top="thobe", cloth="#C9A66B", head="ghutra", ghutra="white", beard="full"),
})
WOOD, WOOD_D = "#C98A3B", "#A8702C"


def table(y=392):
    return f'<rect x="0" y="{y}" width="640" height="22" fill="{WOOD}"/><rect x="0" y="{y + 22}" width="640" height="{458 - y}" fill="{WOOD_D}"/>'


def d1():
    return svg(college("مَعْهَدُ اللُّغَةِ") + person("first7", 160, 500, 1.0, "talk", 1, turn=1) + person("second7", 480, 500, 1.0, "hold", -1, turn=-1))


def lab():
    """A language laboratory: a student listens, a computer shows a sound wave."""
    g = '<rect width="640" height="480" fill="#E6EEF0"/><rect x="40" y="50" width="250" height="110" rx="6" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="6"/>' + T_(165, 128, "ق  ظ  ح", 56, "#2E5E8C")
    g += person("learner7", 180, 490, 1.0, "stand", 1, turn=1) + '<path d="M112,300 Q112,196 184,196 Q256,196 256,300" fill="none" stroke="#23272D" stroke-width="13" stroke-linecap="round"/><rect x="96" y="284" width="32" height="58" rx="14" fill="#B8372E"/><rect x="240" y="284" width="28" height="58" rx="13" fill="#B8372E"/>'
    g += table(400) + '<path d="M430,400 L444,356 L496,356 L510,400 Z" fill="#6B6B6B"/><rect x="330" y="170" width="280" height="190" rx="12" fill="#23272D"/><rect x="344" y="184" width="252" height="162" rx="4" fill="#1F5B73"/>'
    g += "".join(f'<rect x="{360 + i * 18}" y="{265 - h}" width="9" height="{2 * h}" rx="4" fill="{GOLD}"/>' for i, h in enumerate((8, 20, 42, 30, 58, 36, 16, 48, 64, 34, 22, 10, 6)))
    return svg(g)


def radio():
    g = '<rect width="640" height="480" fill="#EADFC8"/><rect y="390" width="640" height="90" fill="#B8873A"/><rect y="390" width="640" height="12" fill="#9A6E2C"/><path d="M470,170 L560,44" stroke="#8E959C" stroke-width="8" stroke-linecap="round"/><circle cx="562" cy="42" r="9" fill="#5E656C"/>'
    g += '<path d="M210,170 Q210,126 254,126 L386,126 Q430,126 430,170" fill="none" stroke="#7A2A22" stroke-width="16"/><rect x="110" y="164" width="420" height="230" rx="26" fill="#B8372E"/><rect x="130" y="184" width="380" height="190" rx="14" fill="#F3EBD8"/><circle cx="226" cy="280" r="76" fill="#4A3F36"/>'
    g += "".join(f'<circle cx="226" cy="280" r="{r}" fill="none" stroke="#8E7E6A" stroke-width="5"/>' for r in (60, 44, 28)) + '<circle cx="226" cy="280" r="12" fill="#8E7E6A"/>'
    g += '<rect x="326" y="204" width="166" height="60" rx="6" fill="#FFFDF6" stroke="#C9BFA8" stroke-width="4"/>' + "".join(f'<path d="M{x},216 L{x},{236 if i % 2 else 228}" stroke="#4A3F36" stroke-width="4"/>' for i, x in enumerate(range(342, 486, 17))) + f'<path d="M412,208 L412,260" stroke="{RED}" stroke-width="5"/>'
    g += '<circle cx="364" cy="318" r="28" fill="#4A3F36"/><path d="M364,318 L364,296" stroke="#F3EBD8" stroke-width="5"/><circle cx="452" cy="318" r="28" fill="#4A3F36"/><path d="M452,318 L468,304" stroke="#F3EBD8" stroke-width="5"/>'
    return svg(g + "".join(f'<path d="M{70 - i * 22},{240 - i * 18} Q{46 - i * 26},280 {70 - i * 22},{320 + i * 18}" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round"/>' for i in range(3)))


def listen():
    return svg(room("living") + person("mother7", 160, 500, 0.98, "talk", 1, turn=1) + person("nasir7", 480, 500, 1.0, "carry", -1, turn=-1)
               + '<g transform="translate(480,388)"><rect x="-46" y="-36" width="92" height="68" rx="5" fill="#2E5E8C"/><rect x="-36" y="-44" width="72" height="66" rx="3" fill="#FFFDF6"/>' + words(-26, -32, 50, 3, gap=14) + '</g>')


def quran():
    """An open Quran on a carved stand."""
    g = '<rect width="640" height="480" fill="#1F5B4C"/>' + "".join(f'<g transform="translate({x},{y})"><path d="M0,-26 L26,0 L0,26 L-26,0 Z" fill="none" stroke="#2F7562" stroke-width="4"/><path d="M-18,-18 L18,-18 L18,18 L-18,18 Z" fill="none" stroke="#2F7562" stroke-width="4"/></g>' for x in range(20, 660, 60) for y in range(20, 380, 60))
    g += '<rect y="390" width="640" height="90" fill="#7E2F2A"/><path d="M0,402 L640,402" stroke="#E8C266" stroke-width="5" stroke-dasharray="14 10"/><ellipse cx="320" cy="440" rx="200" ry="18" fill="#5E221E"/>'
    g += '<path d="M190,440 L402,250 L436,268 L240,446 Z" fill="#7E4E2B"/><path d="M450,440 L238,250 L204,268 L400,446 Z" fill="#A66E3C"/><path d="M320,322 l18,16 l-18,16 l-18,-16 Z" fill="#5E3A1E"/>'
    g += '<path d="M108,150 Q216,104 320,160 Q424,104 532,150 L548,300 Q430,256 320,312 Q210,256 92,300 Z" fill="#8E5A32"/><path d="M122,144 Q222,100 320,154 L320,300 Q214,246 108,286 Z" fill="#FFFDF6"/><path d="M518,144 Q418,100 320,154 L320,300 Q426,246 532,286 Z" fill="#FFF8E6"/><path d="M320,154 L320,300" stroke="#D8C9A6" stroke-width="5"/>'
    for sgn in (-1, 1):
        g += f'<g transform="translate({320 + sgn * 100},204) skewY({sgn * 8})"><rect x="-74" y="-52" width="148" height="112" rx="4" fill="none" stroke="{GOLD}" stroke-width="5"/>' + "".join(f'<path d="M-58,{y} L58,{y}" stroke="#4A3F36" stroke-width="5" stroke-dasharray="{26 + (y * 7) % 13} 7"/>' for y in range(-34, 52, 17)) + f'<circle cx="{sgn * 22}" cy="0" r="7" fill="{GOLD}"/></g>'
    return svg(g)


def tent(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-170,0 L-110,-110 L0,-150 L110,-110 L170,0 Z" fill="#3A3230"/>' + "".join(f'<path d="M{a},0 L{b},{h} L{b + 12},{h} L{a + 22},0 Z" fill="#EFE3CB"/>' for a, b, h in ((-120, -78, -122), (-24, -8, -146), (92, 66, -126)))
            + '<path d="M-36,0 L-14,-92 L14,-92 L36,0 Z" fill="#1E1815"/><path d="M-110,-110 L-190,-20 M110,-110 L190,-20" stroke="#8E7A5A" stroke-width="4"/></g>')


def tribe():
    """Tents of a tribe in the desert."""
    g = sky("#F2C98A", "#FBEBD0") + sun(540, 84, 38, False) + '<path d="M0,300 Q150,230 320,280 T640,250 L640,480 L0,480 Z" fill="#E2B56E"/>' + palm(60, 330, 0.6) + tent(480, 320, 0.5) + tent(170, 340, 0.75)
    g += '<path d="M0,370 Q200,330 420,366 T640,352 L640,480 L0,480 Z" fill="#D9A458"/>' + camel_at(500, 430, 0.62)
    return svg(g + person(LONG("nomad7"), 250, 470, 0.62, "stand", 1, turn=1))


def loan():
    """Arabic words that travelled into other languages."""
    g = '<rect width="640" height="480" fill="#F6E7C8"/>'
    for y, ar, en, c in ((44, "قَهْوَةٌ", "coffee", "#8C5A3C"), (184, "سُكَّرٌ", "sugar", "#2E7D6B"), (324, "قُطْنٌ", "cotton", "#2E5E8C")):
        g += f'<rect x="372" y="{y}" width="228" height="112" rx="16" fill="{c}"/>' + T_(486, y + 74, ar, 54, "#FFFFFF") + f'<path d="M352,{y + 56} L288,{y + 56} M310,{y + 38} L288,{y + 56} L310,{y + 74}" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="40" y="{y}" width="228" height="112" rx="16" fill="#FFFDF6" stroke="{c}" stroke-width="5"/><text x="154" y="{y + 72}" font-size="46" font-weight="700" text-anchor="middle" fill="{c}" font-family="DejaVu Sans, Arial, sans-serif">{en}</text>'
    return svg(g)


def d2():
    return svg(terminal() + person("sharif7", 176, 500, 1.0, "talk", 1, turn=1) + person("harun7", 480, 500, 1.0, "stand", -1, turn=-1) + bag(316, 472, 0.46, "#2E5E8C"))


def call():
    """The last call for a flight: a loudspeaker and a board."""
    g = '<rect width="640" height="480" fill="#E9EEF2"/><rect x="40" y="250" width="560" height="190" rx="12" fill="#1E1A17"/><path d="M60,316 L580,316" stroke="#3A3F4A" stroke-width="4"/>' + T_(320, 298, "النِّداءُ الأَخيرُ", 42, "#F0B43C") + T_(320, 386, "الرِّياضُ", 58, "#FFFFFF")
    g += '<path d="M200,96 L260,96 L370,40 L370,212 L260,156 L200,156 Z" fill="#C8323C"/><path d="M260,96 L370,40 L370,212 L260,156 Z" fill="#E04A50"/><rect x="180" y="104" width="26" height="44" rx="6" fill="#8E2820"/><path d="M222,156 L242,156 L256,212 L230,212 Z" fill="#8E2820"/>'
    return svg(g + "".join(f'<path d="M{400 + i * 30},{92 - i * 16} Q{424 + i * 36},126 {400 + i * 30},{160 + i * 16}" stroke="{GOLD}" stroke-width="10" fill="none" stroke-linecap="round"/>' for i in range(3)))


def seek():
    """A young man with a book on a road that leads to a mosque-university."""
    g = sky("#BFE0F2", "#F8EBCF") + sun(90, 80, 34, False) + '<path d="M0,300 Q180,262 360,292 T640,280 L640,480 L0,480 Z" fill="#8DBE62"/><path d="M400,300 L470,300 L420,480 L60,480 Z" fill="#E2CFA0"/>'
    g += '<rect x="330" y="200" width="220" height="104" fill="#F3EEE4"/><path d="M390,200 Q390,140 440,124 Q490,140 490,200 Z" fill="#2E7D6B"/><path d="M440,124 L440,100" stroke="#D4A437" stroke-width="6"/><circle cx="440" cy="98" r="6" fill="#D4A437"/>'
    g += "".join(f'<rect x="{x}" y="96" width="24" height="208" fill="#F3EEE4"/><rect x="{x - 6}" y="136" width="36" height="10" fill="#D8CFB8"/><path d="M{x},96 L{x + 12},58 L{x + 24},96 Z" fill="#2E7D6B"/>' for x in (300, 556)) + "".join(f'<path d="M{x},304 L{x},260 Q{x},240 {x + 15},232 Q{x + 30},240 {x + 30},260 L{x + 30},304 Z" fill="#8E5A32"/>' for x in (350, 424, 498))
    return svg(g + person(LONG("seeker7"), 190, 474, 0.92, "hold", 1, turn=1))


def letters():
    """The four letters of the present tense on wooden blocks."""
    g = '<rect width="640" height="480" fill="#E6EEF0"/><rect y="360" width="640" height="120" fill="#B8873A"/><rect y="360" width="640" height="12" fill="#9A6E2C"/>'
    for x, t, c, d in ((502, "أ", "#C8323C", "#96232B"), (354, "ن", "#2E7D6B", "#215C4F"), (206, "ي", "#2E5E8C", "#224767"), (58, "ت", "#D99A2B", "#A8741A")):
        g += f'<path d="M{x},236 L{x + 22},212 L{x + 142},212 L{x + 120},236 Z" fill="{c}" opacity=".75"/><path d="M{x + 120},236 L{x + 142},212 L{x + 142},348 L{x + 120},372 Z" fill="{d}"/><rect x="{x}" y="236" width="120" height="136" fill="{c}"/><rect x="{x + 10}" y="246" width="100" height="116" rx="6" fill="#FFFDF6"/>' + T_(x + 60, 326, t, 78, d)
    return svg(g + T_(320, 130, "حَضَرَ", 84, "#1E1A17"))


def rashida():
    return svg(college("جامِعَةُ أُمِّ القُرى") + person("rashida7", 320, 520, 1.06, "hold", 1))


def world():
    """A globe with the word for language in the middle of several scripts."""
    g = '<rect width="640" height="480" fill="#1F3A52"/>' + "".join(f'<circle cx="{(i * 97) % 640}" cy="{(i * 61) % 470 + 6}" r="{1.4 + i % 3}" fill="#F3EBD8" opacity=".6"/>' for i in range(44))
    g += '<circle cx="320" cy="240" r="176" fill="#4E9AC7"/><clipPath id="w7"><circle cx="320" cy="240" r="176"/></clipPath><g clip-path="url(#w7)">'
    g += '<path d="M250,190 Q250,150 300,158 L352,166 L392,176 L402,214 L426,238 L396,290 L380,344 L346,380 L318,344 L314,286 L262,276 L236,236 Z" fill="#8DBE62"/><path d="M404,176 L452,186 L470,214 L446,244 L426,232 Z" fill="#8DBE62"/><path d="M262,140 L286,96 L346,70 L420,76 L500,116 L520,170 L470,180 L410,160 L360,150 L316,146 Z" fill="#79AC52"/><path d="M140,120 L196,110 L214,160 L180,220 L196,270 L176,350 L130,300 Z" fill="#8DBE62"/></g>'
    g += '<circle cx="320" cy="240" r="176" fill="none" stroke="#BFE0F2" stroke-width="6"/>'
    return svg(g + f'<rect x="184" y="196" width="272" height="92" rx="20" fill="{GOLD}"/>' + T_(320, 260, "العَرَبِيَّةُ", 58, "#1E1A17"))


def scholars():
    """Two scholars of the Abbasid age among books."""
    g = shelves() + person("scholar7b", 170, 490, 1.0, "talk", 1, turn=1) + person("scholar7", 480, 490, 1.0, "hold", -1, turn=-1) + table(410)
    return svg(g + open_book(322, 408, 0.62))


M = {
    'u7_d1': d1(), 'u7_lab': lab(), 'u7_radio': radio(), 'u7_listen': listen(), 'u7_quran': quran(), 'u7_tribe': tribe(), 'u7_words': loan(), 'u7_d2': d2(), 'u7_call': call(),
    'u7_seek': seek(), 'u7_letters': letters(), 'u7_rashida': rashida(), 'u7_world': world(), 'u7_scholars': scholars(),
}
