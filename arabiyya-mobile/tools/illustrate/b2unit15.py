"""Level 2, Unit 15 (Pollution): one illustration for every picture id u15_* in public/content/b2/b2u15.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, person, room, sky, svg
from home import palm
from weather import cloud, leafy_tree, sun
from b2unit1 import LONG
from b2unit4 import light, tower
from b2unit9 import globe, plane
from b2unit10 import bag, bin_, litter, street, tap

CAST.update({
    "ahmad15": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "abdullah15": dict(g="m", skin="t", top="thobe", cloth="#D9C8A6", hair="black", beard="full", head="cap"),
    "badr15": dict(g="m", skin="l", top="shirt", cloth="#2E7D6B", hair="brown", beard="short"),
    "amir15": dict(g="m", skin="d", top="shirt", cloth="#C9783B", hair="black", beard="none"),
    "boy15": dict(g="m", skin="m", top="shirt", cloth="#C7A13A", hair="black", beard="none"),
    "boy15b": dict(g="m", skin="t", top="shirt", cloth="#5B4E7A", hair="black", beard="none"),
})


def d1():
    """Two friends meet outside the hospital."""
    g = sky("#CFE6F2", "#F3EBD8") + cloud(90, 80, 0.7) + '<rect x="150" y="90" width="340" height="290" fill="#F7F3EA"/><rect x="150" y="90" width="340" height="26" fill="#2F7F8A"/>' + T_(320, 160, "المُسْتَشْفى", 34, "#2F5D7A") + f'<rect x="302" y="176" width="36" height="12" fill="{RED}"/><rect x="314" y="164" width="12" height="36" fill="{RED}"/>'
    g += "".join(f'<rect x="{x}" y="{y}" width="44" height="40" rx="4" fill="#BFDDEB"/>' for x in (176, 420) for y in (190, 256, 322)) + '<rect x="276" y="270" width="88" height="110" fill="#7FB8DC"/><path d="M320,270 L320,380" stroke="#FFFFFF" stroke-width="5"/><rect y="378" width="640" height="102" fill="#C9C1B0"/>'
    return svg(g + person(dict(CAST["ahmad15"], sad=True), 130, 500, 1.0, "talk", 1, turn=1) + person("abdullah15", 512, 500, 1.0, "stand", -1, turn=-1))


def chimney(x, base, h, w=52):
    g = f'<path d="M{x},{base} L{x + 8},{base - h} L{x + w - 8},{base - h} L{x + w},{base} Z" fill="#A89E8C"/><rect x="{x + 7}" y="{base - h + 14}" width="{w - 14}" height="16" fill="#B5543F"/><rect x="{x + 6}" y="{base - h + 46}" width="{w - 12}" height="16" fill="#B5543F"/>'
    return g + "".join(f'<circle cx="{x + w / 2 + k * 30}" cy="{base - h - 20 - k * 22}" r="{20 + k * 9}" fill="#4A4F57" opacity="{.85 - k * .12}"/>' for k in range(5))


def smoke():
    """A grey city: factories and smoke."""
    g = sky("#9A968C", "#D9CDB6") + tower(20, 390, 80, 170, "#8E8A80", "#767268", "#C9C1B0") + tower(112, 390, 66, 120, "#A89E8C", "#8E8674", "#D9CDB6")
    g += chimney(240, 390, 210) + chimney(420, 390, 170) + '<path d="M200,390 L200,290 L270,250 L270,290 L340,250 L340,290 L410,250 L410,290 L480,250 L480,290 L620,290 L620,390 Z" fill="#7E6E5C"/>' + "".join(f'<rect x="{x}" y="316" width="40" height="34" fill="#F4C542" opacity=".75"/>' for x in (222, 292, 362, 432, 502, 562))
    g += '<rect y="386" width="640" height="94" fill="#6E6A60"/><path d="M0,436 L640,436" stroke="#D9CDB6" stroke-width="6" stroke-dasharray="40 28"/>'
    for x, c in ((130, "#C8323C"), (330, "#2F5D8A"), (520, "#C7A13A")):
        g += f'<g transform="translate({x},430)"><path d="M-60,-16 L-60,-34 Q-58,-40 -44,-42 L-26,-62 L22,-62 L40,-42 L56,-38 Q62,-34 62,-16 Z" fill="{c}"/><path d="M-30,-42 L-18,-56 L-2,-56 L-2,-42 Z M4,-42 L4,-56 L18,-56 L30,-42 Z" fill="#BFDDEB"/><circle cx="-34" cy="-14" r="13" fill="#2A2620"/><circle cx="36" cy="-14" r="13" fill="#2A2620"/><circle cx="-76" cy="-20" r="9" fill="#4A4F57" opacity=".7"/><circle cx="-92" cy="-28" r="12" fill="#4A4F57" opacity=".45"/></g>'
    return svg(g)


def barrel(x, y, s=1.0, r=0, c="#B5543F"):
    return (f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><path d="M-56,-150 L-56,-10 Q0,16 56,-10 L56,-150 Z" fill="{c}"/><ellipse cy="-150" rx="56" ry="18" fill="#4A4F57"/><path d="M-56,-104 Q0,-80 56,-104 M-56,-56 Q0,-32 56,-56" stroke="#7E3A2B" stroke-width="7" fill="none"/>'
            '<path d="M0,-92 L26,-46 L-26,-46 Z" fill="#F4C542" stroke="#2A2620" stroke-width="4" stroke-linejoin="round"/><path d="M0,-78 L0,-62" stroke="#2A2620" stroke-width="5"/><circle cy="-54" r="3" fill="#2A2620"/></g>')


def barrels():
    """Barrels of waste half buried in the ground."""
    g = sky("#C9D3DC", "#EFE3C8") + '<path d="M0,250 Q180,210 360,250 T640,236 L640,480 L0,480 Z" fill="#B59A62"/>' + barrel(170, 340, 1.0, -10) + barrel(330, 330, 1.1, 6, "#2F7F8A") + barrel(500, 346, 1.0, 14, "#C7A13A")
    return svg(g + '<path d="M0,330 Q90,300 170,322 Q250,344 330,316 Q420,300 500,326 Q580,346 640,316 L640,480 L0,480 Z" fill="#8E7446"/><path d="M60,400 l40,-6 M220,420 l50,4 M420,404 l46,-6 M540,440 l40,2" stroke="#6E5834" stroke-width="7" stroke-linecap="round"/><path d="M392,330 Q420,360 404,392 Q440,404 470,390" stroke="#7FA83C" stroke-width="16" fill="none" stroke-linecap="round" opacity=".85"/>')


def bus():
    """A clean green bus in the city."""
    g = street() + leafy_tree(60, 360, 0.6) + leafy_tree(610, 360, 0.6) + '<g transform="translate(320,440)"><rect x="-240" y="-210" width="480" height="180" rx="24" fill="#2E8B57"/><rect x="-240" y="-92" width="480" height="24" fill="#FFFDF6"/>'
    g += "".join(f'<rect x="{x}" y="-184" width="66" height="74" rx="8" fill="#CFE6F2"/>' for x in (-222, -146, -70, 82)) + '<rect x="8" y="-184" width="62" height="150" rx="6" fill="#BFDDEB"/><path d="M39,-184 L39,-34" stroke="#2E8B57" stroke-width="5"/><path d="M160,-184 L214,-184 Q232,-184 232,-160 L232,-110 L160,-110 Z" fill="#CFE6F2"/><rect x="222" y="-62" width="18" height="16" rx="5" fill="#F4C542"/>'
    g += "".join(f'<circle cx="{x}" cy="-28" r="34" fill="#2A2620"/><circle cx="{x}" cy="-28" r="14" fill="#9AA3AD"/>' for x in (-150, 150)) + '<path d="M-110,-50 Q-104,-84 -70,-86 Q-72,-54 -110,-50 Z" fill="#8DBE62"/></g>'
    return svg(g)


def house(x, y, c="#E8D7B4"):
    return f'<rect x="{x - 48}" y="{y - 60}" width="96" height="70" fill="{c}"/><path d="M{x - 62},{y - 56} L{x},{y - 104} L{x + 62},{y - 56} Z" fill="#A0523C"/><rect x="{x - 12}" y="{y - 28}" width="24" height="38" fill="#7A5534"/>'


def village():
    g = sky("#6FB4E0", "#D6ECF8") + sun(560, 80, 38, False) + cloud(150, 80, 0.8) + '<path d="M0,280 Q160,200 330,262 T640,236 L640,480 L0,480 Z" fill="#8DBE62"/><path d="M0,340 Q220,300 640,350 L640,480 L0,480 Z" fill="#79AC52"/><path d="M0,430 Q200,390 380,430 T640,420 L640,460 Q500,470 380,464 T0,470 Z" fill="#6FB4E0"/>'
    return svg(g + house(150, 310) + house(330, 324, "#F0E2C4") + house(520, 306) + leafy_tree(240, 340, 0.45) + leafy_tree(424, 346, 0.5) + leafy_tree(50, 340, 0.5) + leafy_tree(612, 340, 0.45))


def water():
    """A pipe pours dirty water into a river."""
    g = sky("#C9D3DC", "#EFE9DC") + '<rect y="220" width="640" height="260" fill="#5E9FBE"/><path d="M0,170 L200,170 Q250,220 230,300 Q210,380 120,480 L0,480 Z" fill="#8E7446"/><path d="M0,170 L200,170 Q216,184 224,200 L0,200 Z" fill="#8DBE62"/>'
    g += '<path d="M260,254 Q360,270 372,370 Q420,350 470,376 Q540,372 560,420 Q520,480 380,480 L240,480 Q240,400 290,372 Q290,320 256,310 Z" fill="#6B5334"/><rect x="120" y="222" width="130" height="92" rx="8" fill="#7E8C99"/><ellipse cx="252" cy="268" rx="22" ry="48" fill="#4A4F57"/><rect x="104" y="212" width="30" height="112" rx="6" fill="#5E656C"/>'
    fish = lambda x, y: f'<g transform="translate({x},{y}) rotate(180)"><path d="M-34,0 Q0,-24 34,0 Q0,24 -34,0 Z M30,0 L54,-16 L54,16 Z" fill="#C7CDD3"/><path d="M-22,-6 l8,8 M-14,-6 l-8,8" stroke="#2A2620" stroke-width="3"/></g>'
    return svg(g + fish(500, 330) + fish(590, 390) + "".join(f'<path d="M{x},{y} q18,-10 36,0 t36,0" stroke="#BFE3F5" stroke-width="5" fill="none"/>' for x, y in ((420, 260), (540, 280), (330, 240))))


def noise():
    """A crossroads full of noise: horns, an aeroplane, a man covers his ears."""
    g = street() + plane(470, 80, 0.7)
    for x, y in ((60, 430), (590, 420)):
        g += f'<g transform="translate({x},{y})"><path d="M-70,-20 L-70,-50 L-40,-88 L44,-88 L70,-50 L70,-20 Z" fill="{RED if x < 99 else "#C7A13A"}"/><path d="M-50,-52 L-34,-78 L38,-78 L52,-52 Z" fill="#BFDDEB"/><circle cx="-38" cy="-18" r="18" fill="#2A2620"/><circle cx="38" cy="-18" r="18" fill="#2A2620"/></g>'
    g += "".join(f'<path d="M{x},{y - r} Q{x + d * r},{y} {x},{y + r}" stroke="{GOLD}" stroke-width="9" fill="none" stroke-linecap="round"/>' for x, y, d, r in ((150, 380, 1, 22), (176, 380, 1, 38), (500, 370, -1, 22), (474, 370, -1, 38)))
    return svg(g + person(dict(CAST["ahmad15"], sad=True), 320, 500, 1.0, "ears", 1))


def plant():
    """A boy plants a small palm."""
    g = sky("#BFE0F2", "#F3EBD8") + sun(560, 80, 36, False) + cloud(140, 80, 0.7) + '<path d="M0,330 Q320,300 640,336 L640,480 L0,480 Z" fill="#8DBE62"/>' + leafy_tree(560, 370, 0.8) + person("boy15", 170, 500, 1.0, "talk", 1, turn=1)
    g += '<path d="M330,452 Q400,404 480,452 Z" fill="#7E5A38"/><path d="M404,430 L404,372" stroke="#5E9A4A" stroke-width="10" stroke-linecap="round"/>' + "".join(f'<path d="M404,376 Q{404 + a},{376 - b} {404 + c},{376 - d}" stroke="#4E8240" stroke-width="10" fill="none" stroke-linecap="round"/>' for a, b, c, d in ((-34, 60, -66, 34), (34, 60, 66, 34), (-16, 70, -30, 88), (16, 70, 30, 88), (0, 50, 0, 100)))
    return svg(g)


def well():
    g = sky("#BFE0F2", "#F3EBD8") + '<path d="M0,330 Q320,300 640,336 L640,480 L0,480 Z" fill="#D9C08F"/>' + palm(90, 370, 0.9) + palm(560, 370, 1.0)
    g += '<rect x="206" y="130" width="16" height="230" fill="#7E4E2B"/><rect x="418" y="130" width="16" height="230" fill="#7E4E2B"/><path d="M176,140 L320,70 L464,140 Z" fill="#A0523C"/><rect x="200" y="190" width="240" height="14" rx="7" fill="#5E3A1E"/><path d="M320,200 L320,286" stroke="#D9C8A6" stroke-width="6"/><path d="M292,284 L348,284 L340,330 L300,330 Z" fill="#8E959C"/>'
    g += '<path d="M190,340 L200,440 Q320,470 440,440 L450,340 Z" fill="#A89E8C"/><ellipse cx="320" cy="340" rx="130" ry="26" fill="#8E8674"/><ellipse cx="320" cy="342" rx="104" ry="18" fill="#2E5E7A"/><path d="M300,330 L340,330 L336,344 L304,344 Z" fill="#8E959C"/><path d="M196,390 Q320,420 444,390 M250,366 L252,402 M390,366 L388,402 M320,410 L320,450" stroke="#7E7664" stroke-width="5" fill="none"/>'
    return svg(g)


def d2():
    """Two friends talk about the new organisation; a poster of the Earth on the wall."""
    g = room("living") + '<rect x="226" y="36" width="188" height="200" rx="8" fill="#FFFDF6" stroke="#2E7D6B" stroke-width="8"/>' + globe(320, 122, 60) + T_(320, 218, "البيئَةُ", 32, "#2E7D6B")
    return svg(g + person("badr15", 146, 500, 1.0, "talk", 1, turn=1) + person("amir15", 500, 500, 1.0, "stand", -1, turn=-1))


def air():
    """The plane over the land: smoke from a forest on one side, a green field on the other."""
    g = sky("#8EC3EA", "#EAF4FA") + '<path d="M0,300 Q160,250 330,290 T640,270 L640,480 L0,480 Z" fill="#8DBE62"/><path d="M0,300 Q160,250 300,284 L250,480 L0,480 Z" fill="#A38B5C"/>'
    g += "".join(f'<path d="M{x},{y} L{x},{y - 56} M{x},{y - 30} l16,-16 M{x},{y - 40} l-14,-12" stroke="#4A3A2A" stroke-width="7" stroke-linecap="round"/><path d="M{x - 20},{y + 4} Q{x - 24},{y - 24} {x - 6},{y - 40} Q{x},{y - 18} {x + 12},{y - 30} Q{x + 24},{y - 8} {x + 16},{y + 4} Z" fill="#E07B2A"/><path d="M{x - 9},{y + 4} Q{x - 8},{y - 14} {x},{y - 20} Q{x + 9},{y - 8} {x + 7},{y + 4} Z" fill="#F4C542"/>' for x, y in ((60, 360), (150, 390), (90, 450), (220, 340)))
    g += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5E656C" opacity=".5"/>' for x, y, r in ((90, 270, 26), (120, 232, 34), (160, 190, 40)))
    g += "".join(leafy_tree(x, y, s) for x, y, s in ((420, 370, 0.7), (520, 360, 0.6), (600, 400, 0.8), (460, 460, 0.8), (350, 440, 0.6)))
    return svg(g + plane(380, 110, 0.95))


def desert():
    g = sky("#F0D3A0", "#F7EFE0") + sun(520, 90, 44, False) + '<path d="M0,290 Q150,230 330,290 T640,270 L640,480 L0,480 Z" fill="#E0B978"/><path d="M0,380 Q200,310 420,380 T640,360 L640,480 L0,480 Z" fill="#C99A5B"/>'
    g += '<path d="M200,410 L200,290 M200,340 L150,290 M200,326 L254,270 M150,290 L132,256 M150,290 L170,262 M254,270 L250,236 M254,270 L284,250" stroke="#6E4E2E" stroke-width="13" fill="none" stroke-linecap="round"/>'
    return svg(g + "".join(f'<path d="M{x},{y} l24,-12 l26,10 l22,-14 M{x + 24},{y - 12} l-4,-20 M{x + 50},{y - 2} l6,22" stroke="#8E6A3A" stroke-width="5" fill="none"/>' for x, y in ((340, 430), (470, 420), (60, 450), (250, 460))))


def hot():
    """The Earth with a thermometer."""
    g = '<rect width="640" height="480" fill="#5E2A2E"/><circle cx="270" cy="244" r="216" fill="#A8402E" opacity=".55"/><circle cx="270" cy="244" r="194" fill="#E07B2A" opacity=".5"/>' + globe(270, 244, 166)
    g += '<rect x="500" y="50" width="56" height="320" rx="28" fill="#FFFDF6"/><circle cx="528" cy="386" r="48" fill="#FFFDF6"/><circle cx="528" cy="386" r="34" fill="#D8322E"/><rect x="516" y="104" width="24" height="270" rx="12" fill="#D8322E"/>' + "".join(f'<path d="M560,{y} L{584 if k % 2 else 596},{y}" stroke="#FFFDF6" stroke-width="6" stroke-linecap="round"/>' for k, y in enumerate(range(90, 340, 36)))
    return svg(g)


def field():
    return sky("#BFE0F2", "#F3EBD8") + cloud(480, 70, 0.7) + '<path d="M0,290 Q320,260 640,296 L640,480 L0,480 Z" fill="#8DBE62"/>' + leafy_tree(110, 330, 0.9) + leafy_tree(560, 320, 0.7)


def litter_pic():
    g = field() + "".join(bag(x, y, s, c) for x, y, s, c in ((220, 390, 1.0, "#3A3F46"), (420, 380, 0.9, "#5E656C"), (300, 370, 0.7, "#2F5D8A")))
    return svg(g + litter(150, 440) + litter(330, 446) + litter(520, 436))


def clean():
    """Two young men collect rubbish."""
    return svg(field() + person("boy15b", 500, 500, 1.0, "carry", -1, turn=-1) + bag(500, 480, 1.0) + person("badr15", 150, 500, 1.0, "talk", 1, turn=1) + bin_(330, 460, 1.0))


def tap_pic():
    """A tap left running."""
    g = '<rect width="640" height="480" fill="#DCE9EA"/>' + "".join(f'<path d="M0,{y} L640,{y}" stroke="#C3D6D8" stroke-width="4"/>' for y in range(60, 400, 60)) + "".join(f'<path d="M{x},0 L{x},400" stroke="#C3D6D8" stroke-width="4"/>' for x in range(40, 640, 80))
    g += tap(320, 190, 1.5, 120) + '<path d="M130,352 L510,352 Q500,450 420,456 L220,456 Q140,450 130,352 Z" fill="#FFFFFF" stroke="#B4C6CA" stroke-width="5"/><ellipse cx="320" cy="354" rx="184" ry="20" fill="#7FC4DD"/><path d="M130,356 Q112,390 120,440 M510,356 Q530,400 520,446" stroke="#7FC4DD" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="320" cy="466" rx="260" ry="14" fill="#7FC4DD"/>'
    return svg(g)


M = {
    'u15_d1': d1(), 'u15_smoke': smoke(), 'u15_barrels': barrels(), 'u15_bus': bus(), 'u15_village': village(), 'u15_water': water(), 'u15_noise': noise(), 'u15_plant': plant(), 'u15_well': well(),
    'u15_d2': d2(), 'u15_air': air(), 'u15_desert': desert(), 'u15_hot': hot(), 'u15_litter': litter_pic(), 'u15_clean': clean(), 'u15_tap': tap_pic(),
}
