"""Level 2, Unit 6 (Professions): one illustration for every picture id u6_* in public/content/b2/b2u06.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, person, room, sky, svg, stethoscope_on
from home import palm
from daily import car
from food import bread
from places import city_skyline
from shop import clothes_shop, note
from study import classroom, laptop
from travel import bag, tail, terminal
from weather import cloud, leafy_tree, sun
from work import clinic_bg, office
from b2unit1 import LONG
from b2unit5 import sheet, words

CAST.update({
    "father6": dict(g="m", skin="m", top="thobe", cloth="#E8DCC4", head="cap", beard="full"),
    "son6": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "boss6": dict(g="m", skin="t", top="jacket", cloth="#2A2620", inner="#FFFFFF", hair="gray", beard="short"),
    "builder6": dict(g="m", skin="t", top="shirt", cloth="#C98A2E", head="helmet", beard="short"),
    "umar6": dict(g="m", skin="t", top="shirt", cloth="#2E7D6B", hair="black", beard="short"),
    "tariq6": dict(g="m", skin="m", top="coat", cloth="#9FC3D8", hair="black", beard="short"),
    "doctor6": dict(g="f", skin="m", top="coat", cloth="#8C3B4E", hijab="#EFE3CB"),
    "teacher6": dict(g="f", skin="l", top="dress", cloth="#3F6E5B", hijab="#F0DFC2", book="#B8372E"),
    "salah6": dict(g="m", skin="m", top="jacket", cloth="#8A6A44", inner="#FFFFFF", hair="black", beard="short"),
    "imad6": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="full"),
    "merchant6": dict(g="m", skin="m", top="vest", cloth="#5B4E7A", hair="black", beard="full"),
    "client6": dict(g="m", skin="t", top="shirt", cloth="#C98A2E", hair="black", beard="none"),
    "baker6": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="cap", beard="short"),
    "poor6": dict(g="m", skin="t", top="thobe", cloth="#9A8B7C", head="cap", beard="full"),
    "giver6": dict(g="m", skin="m", top="shirt", cloth="#2E7D6B", hair="black", beard="none"),
    "wood6": dict(g="m", skin="t", top="thobe", cloth="#C9A66B", head="ghutra", ghutra="white", beard="full"),
    "patient6": dict(g="m", skin="t", top="shirt", cloth="#C98A2E", hair="black", beard="none"),
    "mudarris6": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "farmer6": dict(g="m", skin="t", top="thobe", cloth="#7FA9C9", head="cap", beard="full"),
})
WOOD, WOOD_D = "#C98A3B", "#A8702C"


def table(y=392):
    return f'<rect x="0" y="{y}" width="640" height="22" fill="{WOOD}"/><rect x="0" y="{y + 22}" width="640" height="{458 - y}" fill="{WOOD_D}"/>'


def d1():
    return svg(room("living") + person("father6", 160, 500, 1.0, "talk", 1, turn=1) + person(dict(CAST["son6"], sad=True), 480, 500, 1.0, "stand", -1, turn=-1))


def interview():
    """The manager reads the certificates of a young engineer."""
    g = office() + person("son6", 150, 490, 0.98, "stand", 1, turn=1) + person("boss6", 480, 490, 0.98, "stand", -1, turn=-1) + table(400)
    g += f'<g transform="translate(320,398)"><path d="M-80,0 L-60,-30 L60,-30 L80,0 Z" fill="#FFFDF6" stroke="#C9BFA8" stroke-width="3"/><path d="M-50,-20 L46,-20 M-56,-10 L30,-10" stroke="#9AA3AD" stroke-width="4"/></g>'
    return svg(g)


def engineer():
    """An engineer with a drawing in front of a building under construction."""
    g = sky("#BFE0F2", "#F7EFE0") + cloud(120, 80, 0.7)
    g += '<path d="M470,60 L470,420 M452,60 L452,420" stroke="#D9A02E" stroke-width="7"/>' + "".join(f'<path d="M452,{y} L470,{y + 24} M470,{y} L452,{y + 24}" stroke="#D9A02E" stroke-width="4"/>' for y in range(70, 410, 26))
    g += '<path d="M330,66 L610,66 L610,80 L330,80 Z" fill="#D9A02E"/><path d="M360,80 L360,150" stroke="#3A3F4A" stroke-width="4"/><rect x="336" y="150" width="48" height="26" fill="#B5743F"/>'
    for y in (200, 270, 340):
        g += f'<rect x="60" y="{y}" width="350" height="16" fill="#B9B2A6"/>' + "".join(f'<rect x="{x}" y="{y + 16}" width="18" height="56" fill="#A29A8C"/>' for x in (70, 176, 282, 384))
    g += '<rect y="410" width="640" height="70" fill="#D9C08F"/>'
    g += person("builder6", 320, 520, 1.04, "carry", 1)
    return svg(g + '<g transform="translate(320,404)"><rect x="-76" y="-46" width="152" height="80" rx="4" fill="#2E5E8C" stroke="#FFFFFF" stroke-width="4"/><path d="M-50,18 L-50,-12 L0,-34 L50,-12 L50,18 Z M-14,18 L-14,-6 L14,-6 L14,18" fill="none" stroke="#FFFFFF" stroke-width="4"/></g>')


def jobless():
    """A man holds up a sign: I am looking for work."""
    g = sky("#C9DDEA", "#EFF4F6") + city_skyline(1.0, 400) + '<rect y="396" width="640" height="84" fill="#C9C1B0"/>' + person(dict(CAST["son6"], sad=True), 320, 540, 1.12, "carry", 1)
    return svg(g + '<g transform="translate(320,400)"><rect x="-128" y="-62" width="256" height="122" rx="8" fill="#FFFDF6" stroke="#C9BFA8" stroke-width="4"/>' + T_(0, -8, "أَبْحَثُ", 44, "#1E1A17") + T_(0, 42, "عَنْ عَمَلٍ", 44, "#1E1A17") + '</g>')


def listen():
    return svg(room("living") + person("umar6", 160, 500, 1.0, "talk", 1, turn=1) + person(dict(CAST["tariq6"], sad=True), 480, 500, 1.0, "head", -1, turn=-1))


def women():
    """A doctor and a teacher."""
    g = '<rect width="320" height="480" fill="#EAF1F2"/><rect y="400" width="320" height="80" fill="#C5D3D6"/><rect x="34" y="66" width="96" height="96" rx="10" fill="#FFFFFF" stroke="#C5D3D6" stroke-width="4"/><path d="M82,84 L82,144 M52,114 L112,114" stroke="#C8323C" stroke-width="20"/>'
    g += '<rect x="320" width="320" height="480" fill="#F1E6CF"/><rect x="320" y="400" width="320" height="80" fill="#B9A588"/><rect x="350" y="56" width="260" height="120" rx="6" fill="#2F5B4C" stroke="#8E5A32" stroke-width="10"/>' + T_(480, 134, "أ ب ت", 54, "#FFFFFF")
    g += person("doctor6", 160, 500, 1.0, "stand", 1) + person("teacher6", 480, 500, 1.0, "hold", -1)
    return svg(g + '<rect x="316" width="8" height="480" fill="#FFFFFF"/>')


def salary():
    """An envelope with banknotes."""
    g = '<rect width="640" height="480" fill="#E9DCC3"/><rect y="370" width="640" height="110" fill="#B8873A"/><rect y="370" width="640" height="12" fill="#9A6E2C"/>'
    g += note(100, 300, 190, 1.0, -10) + note(100, 340, 176, 1.0, 4)
    g += '<path d="M130,216 L510,216 L510,410 Q510,420 500,420 L140,420 Q130,420 130,410 Z" fill="#F7F1E3" stroke="#C9BFA8" stroke-width="4"/><path d="M130,410 L290,310 M510,410 L350,310" stroke="#C9BFA8" stroke-width="4"/><path d="M130,216 L300,326 Q320,338 340,326 L510,216" fill="#EFE6D0" stroke="#C9BFA8" stroke-width="4"/>'
    return svg(g + T_(320, 396, "الرّاتِبُ", 46, "#2E7D3E"))


def d2():
    return svg(terminal() + person("salah6", 176, 500, 1.0, "talk", 1, turn=1) + person("imad6", 480, 500, 1.0, "stand", -1, turn=-1) + bag(52, 470, 0.5, "#B8372E"))


def suitcase():
    """A traveller with a suitcase; a plane waits outside."""
    g = '<rect width="640" height="480" fill="#E9EEF2"/><rect x="30" y="40" width="580" height="300" fill="#BFE0F2" stroke="#9AB2C2" stroke-width="8"/><path d="M34,280 L606,280 L606,336 L34,336 Z" fill="#B5BCC2"/>'
    g += '<g transform="translate(424,236)"><path d="M-180,20 Q-190,-14 -150,-24 L120,-30 L160,-104 L196,-104 L184,-22 Q186,14 150,24 L-150,34 Q-172,34 -180,20 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="4"/>' + f'<path d="M120,-30 L160,-104 L196,-104 L184,-22 Z" fill="{GOLD}"/><path d="M-30,10 L70,66 L104,66 L50,4 Z" fill="#C5CDD4" stroke="#9AA3AD" stroke-width="3"/>' + "".join(f'<circle cx="{x}" cy="-6" r="6" fill="#4E7FA3"/>' for x in range(-120, 110, 24)) + '<path d="M-168,-12 L-140,-16 L-140,0 L-176,4 Z" fill="#4E7FA3"/><circle cx="-110" cy="44" r="10" fill="#2A2620"/><circle cx="20" cy="44" r="10" fill="#2A2620"/></g>'
    g += '<rect y="372" width="640" height="108" fill="#D6DDE3"/><path d="M320,40 L320,340" stroke="#9AB2C2" stroke-width="8"/>'
    return svg(g + person("salah6", 190, 520, 1.08, "stand", 1, turn=1) + bag(330, 472, 0.62, "#B8372E"))


def shop():
    g = clothes_shop("shirt", "مَلابِسُ") + person("client6", 170, 500, 0.98, "stand", 1, turn=1) + person("merchant6", 470, 500, 0.98, "talk", -1, turn=-1) + table(410)
    return svg(g + '<rect x="270" y="380" width="110" height="16" rx="5" fill="#2E5E8C"/><rect x="276" y="364" width="100" height="16" rx="5" fill="#E8B92E"/><rect x="272" y="394" width="106" height="16" rx="5" fill="#F3EBD8"/>')


def baker():
    """A baker behind the counter; a brick oven with fire."""
    g = '<rect width="640" height="480" fill="#EAD9BC"/><path d="M340,410 L340,210 Q340,70 480,70 Q620,70 620,210 L620,410 Z" fill="#A8563C"/>' + "".join(f'<path d="M{350 + (r % 2) * 22},{y} L{612},{y}" stroke="#8E442E" stroke-width="3" stroke-dasharray="40 4"/>' for r, y in enumerate(range(130, 400, 26)))
    g += '<path d="M400,330 L400,250 Q400,170 480,170 Q560,170 560,250 L560,330 Z" fill="#2A1C16"/><path d="M420,330 Q410,290 440,262 Q444,286 458,290 Q456,246 490,218 Q490,262 512,282 Q520,268 520,254 Q548,290 540,330 Z" fill="#E8752A"/><path d="M446,330 Q442,306 462,300 Q472,284 482,264 Q488,300 506,308 Q512,318 508,330 Z" fill="#F6C544"/>'
    g += person("baker6", 180, 500, 1.04, "stand", 1) + table(396)
    return svg(g + bread(330, 372, 0.42) + bread(470, 372, 0.42) + bread(590, 372, 0.36) + '<ellipse cx="80" cy="392" rx="56" ry="10" fill="#FFFDF6"/><ellipse cx="80" cy="378" rx="34" ry="18" fill="#F3E4C4"/>')


def log(x, y, w=130, r=16):
    return f'<rect x="{x}" y="{y - r}" width="{w}" height="{2 * r}" rx="{r}" fill="#8E5A32"/><path d="M{x + 24},{y - 5} l{w * .5:.0f},0 M{x + 40},{y + 6} l{w * .4:.0f},0" stroke="#6E4222" stroke-width="3"/><circle cx="{x + r}" cy="{y}" r="{r}" fill="#E3B981"/><circle cx="{x + r}" cy="{y}" r="{r * .55:.0f}" fill="none" stroke="#B5803F" stroke-width="3"/>'


def wood():
    """Firewood tied with a rope, an axe in a stump, a mountain behind."""
    g = sky("#BFE0F2", "#F8EBCF") + '<path d="M0,330 L150,150 L240,250 L380,90 L560,290 L640,220 L640,480 L0,480 Z" fill="#B9A78A"/><path d="M380,90 L560,290 L470,300 L390,190 Z" fill="#A08D6E"/><path d="M0,340 Q200,300 400,330 T640,320 L640,480 L0,480 Z" fill="#D9C08F"/>' + leafy_tree(80, 350, 0.8) + leafy_tree(580, 345, 0.7)
    g += "".join(log(x, y, 210, 19) for x, y in ((60, 440), (74, 404), (56, 368), (80, 334))) + '<path d="M196,308 Q182,384 196,464 M212,308 Q198,384 212,464" stroke="#EAD7A8" stroke-width="7" fill="none"/>'
    g += '<path d="M392,452 L402,364 L520,364 L532,452 Q462,470 392,452 Z" fill="#7E4E2B"/><ellipse cx="461" cy="364" rx="59" ry="18" fill="#E3B981"/><ellipse cx="461" cy="364" rx="36" ry="10" fill="none" stroke="#B5803F" stroke-width="3"/>'
    return svg(g + '<path d="M478,330 L590,214" stroke="#B5803F" stroke-width="15" stroke-linecap="round"/><path d="M462,310 L500,346 L474,372 Q438,366 434,330 Z" fill="#9AA3AD"/><path d="M474,372 Q438,366 434,330 L442,324 Q448,356 482,364 Z" fill="#DCE2E6"/>')


def beggar():
    """A poor man holds out a bowl; a passer-by stops."""
    g = sky("#C9DDEA", "#EFF4F6") + '<rect x="0" y="110" width="640" height="290" fill="#D9C7A3"/>' + "".join(f'<path d="M0,{y} L640,{y}" stroke="#C4B08A" stroke-width="4"/>' for y in range(150, 400, 42)) + '<rect x="250" y="190" width="130" height="210" rx="64" fill="#7E5A2E"/><rect y="396" width="640" height="84" fill="#B9AE9A"/>'
    g += person("giver6", 480, 500, 1.0, "stand", -1, turn=-1) + person(dict(CAST["poor6"], sad=True), 170, 540, 1.0, "carry", 1, turn=1)
    return svg(g + '<path d="M118,420 L222,420 Q216,462 170,462 Q124,462 118,420 Z" fill="#8E5A32"/><ellipse cx="170" cy="420" rx="52" ry="11" fill="#5E3A1E"/>' + f'<circle cx="156" cy="418" r="8" fill="{GOLD}"/><circle cx="180" cy="420" r="8" fill="{GOLD}"/>')


def doctor():
    return svg(clinic_bg() + person("patient6", 170, 500, 0.98, "stand", 1, turn=1) + person("tariq6", 470, 500, 0.98, "talk", -1, turn=-1))


def teacher():
    return svg(classroom("الدَّرْسُ الأَوَّلُ") + person("mudarris6", 520, 500, 1.0, "talk", -1, turn=-1))


def farmer():
    """A farmer in a field with a crate of vegetables."""
    g = sky("#BFE0F2", "#F8EBCF") + sun(540, 90, 40) + '<path d="M0,260 Q160,220 330,250 T640,236 L640,480 L0,480 Z" fill="#8DBE62"/>'
    for i in range(7):
        g += f'<path d="M{300 + i * 7},262 L{-60 + i * 130},480 L{0 + i * 130},480 L{308 + i * 7},262 Z" fill="{"#7A5230" if i % 2 else "#6E9B4A"}"/>'
    g += '<path d="M40,250 L40,190 L90,156 L140,190 L140,250 Z" fill="#F0E2C4"/><path d="M28,196 L90,150 L152,196 Z" fill="#A0523C"/>' + leafy_tree(210, 262, 0.6)
    g += person("farmer6", 320, 520, 1.06, "carry", 1)
    g += '<path d="M232,404 Q240,372 270,384 Q286,360 312,380 Q338,358 358,382 Q392,366 406,404 Z" fill="#5F9B45"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>' for x, y, c in ((262, 396, "#D8432E"), (300, 392, "#E8882A"), (340, 394, "#D8432E"), (378, 396, "#E8B92E")))
    return svg(g + f'<rect x="224" y="402" width="192" height="66" rx="5" fill="{WOOD}"/><path d="M224,424 L416,424 M224,446 L416,446" stroke="{WOOD_D}" stroke-width="5"/>')


M = {
    'u6_d1': d1(), 'u6_interview': interview(), 'u6_engineer': engineer(), 'u6_jobless': jobless(), 'u6_listen': listen(), 'u6_women': women(), 'u6_salary': salary(), 'u6_d2': d2(),
    'u6_suitcase': suitcase(), 'u6_shop': shop(), 'u6_baker': baker(), 'u6_wood': wood(), 'u6_beggar': beggar(), 'u6_doctor': doctor(), 'u6_teacher': teacher(), 'u6_farmer': farmer(),
}
