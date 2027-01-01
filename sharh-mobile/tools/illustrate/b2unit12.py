"""Level 2, Unit 12 (Youth): one illustration for every picture id u12_* in public/content/b2/b2u12.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, person, room, sky, svg
from home import palm, sofa
from daily import clock
from study import college
from weather import cloud, leafy_tree, sun
from b2unit1 import LONG
from b2unit5 import sheet
from b2unit7 import table

CAST.update({
    "father12": dict(g="m", skin="l", top="shirt", cloth="#2E7D6B", hair="grey", beard="short"),
    "uncle12": dict(g="m", skin="m", top="thobe", cloth="#D9C8A6", hair="black", beard="full", head="cap"),
    "umar12": dict(g="m", skin="m", top="shirt", cloth="#C9783B", hair="black", beard="none"),
    "grandpa12": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", hair="grey", beard="grey", head="cap"),
    "khalid12": dict(g="m", skin="t", top="shirt", cloth="#2F5D8A", hair="black", beard="none"),
    "hasan12": dict(g="m", skin="d", top="shirt", cloth="#C7A13A", hair="black", beard="none"),
    "yusuf12": dict(g="m", skin="l", top="shirt", cloth="#5B4E7A", hair="brown", beard="none"),
})


def d1():
    """A worried father talks to the boy's uncle; the boy walks away outside the window."""
    g = room("living") + '<rect x="420" y="30" width="200" height="190" fill="#F3E9DE"/><rect x="216" y="60" width="208" height="236" rx="6" fill="#8A5A34"/><rect x="230" y="74" width="180" height="208" fill="#CFE6F2"/><rect x="230" y="236" width="180" height="46" fill="#A9C48B"/>'
    g += '<clipPath id="win12"><rect x="230" y="74" width="180" height="208"/></clipPath><g clip-path="url(#win12)">' + person(LONG("umar12"), 366, 268, 0.44, "stand", 1, turn=1) + '</g><path d="M320,74 L320,282" stroke="#8A5A34" stroke-width="8"/>'
    return svg(g + person(dict(CAST["father12"], sad=True), 130, 500, 1.0, "talk", 1, turn=1) + person("uncle12", 512, 500, 1.0, "stand", -1, turn=-1))


def listen():
    return svg(room("living") + sofa(320, 420, 1.15) + person("grandpa12", 160, 500, 1.0, "talk", 1, turn=1) + person("umar12", 484, 500, 1.0, "stand", -1, turn=-1))


def youth():
    """Young and old side by side: strength and experience."""
    g = sky("#CFE6F2", "#F3EBD8") + sun(90, 84, 0.6) + cloud(470, 74, 0.8) + '<rect y="380" width="640" height="100" fill="#A9C48B"/>' + leafy_tree(600, 400, 0.9) + palm(50, 400, 0.9)
    return svg(g + person("khalid12", 178, 500, 1.0, "stand", 1, turn=1) + person("grandpa12", 330, 500, 1.0, "stand", 1) + person("yusuf12", 480, 500, 1.0, "stand", -1, turn=-1))


def lazy():
    """A young man is still in bed at noon."""
    g = '<rect width="640" height="480" fill="#E9DCCB"/><rect y="400" width="640" height="80" fill="#B89A74"/><rect x="236" y="36" width="168" height="120" rx="6" fill="#8A5A34"/><rect x="246" y="46" width="148" height="100" fill="#BFE0F2"/><circle cx="352" cy="82" r="22" fill="#F4C542"/>'
    g += '<rect x="24" y="196" width="26" height="230" rx="10" fill="#5E3F25"/><rect x="40" y="318" width="450" height="84" rx="10" fill="#FFFFFF"/><rect x="40" y="396" width="462" height="20" rx="6" fill="#5E3F25"/><rect x="484" y="300" width="22" height="126" rx="8" fill="#5E3F25"/><rect x="58" y="284" width="170" height="54" rx="26" fill="#F3EBD8"/>'
    g += '<circle cx="146" cy="262" r="38" fill="#F8C68C"/><path d="M-38,-6 Q-34,-44 0,-40 Q34,-44 38,-6 Q24,-26 0,-28 Q-24,-26 -38,-6 Z" fill="#3A2A28" transform="translate(146,262) rotate(-60)"/><path d="M128,256 q7,7 14,0 M154,252 q7,7 14,0 M142,280 q8,7 16,0" fill="none" stroke="#3A2A28" stroke-width="4" stroke-linecap="round"/>'
    g += '<path d="M196,402 L196,300 Q214,262 268,268 Q330,250 390,272 Q470,276 488,318 L488,402 Z" fill="#2E5E8C"/><path d="M196,318 Q208,268 268,268 L262,300 Q226,302 220,402 L196,402 Z" fill="#6F97BD"/><path d="M310,286 Q330,330 318,392 M400,290 Q414,336 404,392" stroke="#23496E" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += "".join(f'<path d="M{x},{y} h{w} l{-w},{w} h{w}" fill="none" stroke="#5E3F25" stroke-width="{w / 5}" stroke-linecap="round" stroke-linejoin="round"/>' for x, y, w in ((196, 196, 18), (182, 140, 26)))
    g += '<rect x="528" y="336" width="100" height="16" rx="4" fill="#8A5A34"/><rect x="538" y="352" width="12" height="74" fill="#5E3F25"/><rect x="606" y="352" width="12" height="74" fill="#5E3F25"/><circle cx="552" cy="252" r="16" fill="' + RED + '"/><circle cx="604" cy="252" r="16" fill="' + RED + '"/><path d="M548,336 L556,322 M608,336 L600,322" stroke="#7E2F2A" stroke-width="8" stroke-linecap="round"/><circle cx="578" cy="290" r="44" fill="' + RED + '"/>' + clock(578, 290, 36, 12, 0)
    return svg(g)


def d2():
    return svg(college("الجامِعَةُ") + person("hasan12", 322, 470, 0.86, "stand", 1) + person("khalid12", 122, 505, 1.0, "talk", 1, turn=1) + person("yusuf12", 520, 505, 1.0, "stand", -1, turn=-1))


def father():
    """A father listens to his grown-up son at the table."""
    g = room("living") + person("umar12", 160, 470, 1.0, "talk", 1, turn=1) + person("father12", 484, 470, 1.0, "stand", -1, turn=-1) + table(404)
    for x in (286, 360):
        g += f'<ellipse cx="{x}" cy="410" rx="30" ry="7" fill="#EFE7D6"/><path d="M{x - 18},374 L{x + 18},374 L{x + 14},408 L{x - 14},408 Z" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="2"/><path d="M{x + 17},380 q14,2 12,12 q-2,8 -14,8" fill="none" stroke="#FFFFFF" stroke-width="6"/><path d="M{x - 6},362 q-6,-10 0,-20 M{x + 7},362 q-6,-10 0,-20" stroke="#FFFFFF" stroke-width="4" fill="none" opacity=".8" stroke-linecap="round"/>'
    return svg(g)


def survey():
    """A student with a questionnaire: three questions, boxes ticked and empty."""
    g = college("الجامِعَةُ") + person("khalid12", 150, 500, 1.0, "stand", 1, turn=1) + '<rect x="318" y="96" width="270" height="340" rx="16" fill="#8A5A34"/><rect x="334" y="122" width="238" height="298" rx="6" fill="#FFFDF6"/><rect x="408" y="80" width="90" height="34" rx="10" fill="#A9B3BA"/>'
    for i in range(4):
        y = 156 + i * 64
        g += f'<rect x="522" y="{y}" width="32" height="32" rx="6" fill="#FFFFFF" stroke="#2E7D6B" stroke-width="5"/><path d="M500,{y + 8} L{370 + i % 2 * 24},{y + 8} M500,{y + 25} L{400 - i % 2 * 24},{y + 25}" stroke="#B9B2A2" stroke-width="7" stroke-linecap="round"/>'
        if i != 2:
            g += f'<path d="M528,{y + 16} L536,{y + 25} L552,{y + 2}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def media():
    """A young man in the middle of screens: television, telephone, radio waves."""
    g = '<rect width="640" height="480" fill="#2C2F4A"/><rect y="416" width="640" height="64" fill="#23263D"/>'
    for x, y, w, h, c in ((28, 60, 176, 118, "#C9783B"), (436, 60, 176, 118, "#2F7F8A"), (28, 214, 150, 100, "#5B4E7A"), (462, 214, 150, 100, "#8C3B4E")):
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#14151F"/><rect x="{x + 9}" y="{y + 9}" width="{w - 18}" height="{h - 18}" rx="4" fill="{c}"/>'
    g += '<path d="M100,92 L142,119 L100,146 Z" fill="#FFFDF6"/>'                                                  # film
    g += '<circle cx="524" cy="119" r="34" fill="#7FC4CC"/><path d="M490,119 L558,119 M524,85 Q500,119 524,153 Q548,119 524,85" stroke="#FFFDF6" stroke-width="4" fill="none"/>'      # internet
    g += '<path d="M88,286 L88,244 L124,238 L124,280" stroke="#FFFDF6" stroke-width="7" fill="none"/><ellipse cx="80" cy="287" rx="11" ry="8" fill="#FFFDF6"/><ellipse cx="116" cy="281" rx="11" ry="8" fill="#FFFDF6"/>'      # music
    g += '<path d="M492,238 h90 M492,256 h90 M492,274 h52" stroke="#FFFDF6" stroke-width="7" stroke-linecap="round"/>'     # news
    return svg(g + person("umar12", 320, 500, 1.06, "phone", 1, turn=1))


def grad():
    """A graduate with his cap and degree."""
    g = college("الجامِعَةُ") + person("yusuf12", 320, 520, 1.06, "carry", 1) + sheet(320, 404)
    return svg(g)


M = {'u12_d1': d1(), 'u12_listen': listen(), 'u12_youth': youth(), 'u12_lazy': lazy(), 'u12_d2': d2(), 'u12_father': father(), 'u12_survey': survey(), 'u12_media': media(), 'u12_grad': grad()}
