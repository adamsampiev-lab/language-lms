"""Level 2, Unit 3 (Married life): one illustration for every picture id u3_* in public/content/b2/b2u03.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, SKIN, card, person, room, sky, svg
from home import palm
from weather import cloud, leafy_tree, sun

CAST.update({
    "mother3": dict(g="f", skin="m", top="dress", cloth="#3F6E5B", hijab="#EFE3CB"),
    "bilal3": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "ahmad3": dict(g="m", skin="t", top="shirt", cloth="#A8543A", hair="black", beard="short"),
    "abdullah3": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="full"),
    "nasir3": dict(g="m", skin="m", top="shirt", cloth="#6B7A3A", hair="black", beard="short"),
    "faysal3": dict(g="m", skin="t", top="thobe", cloth="#E8DCC4", head="cap", beard="full"),
    "husband3": dict(g="m", skin="m", top="shirt", cloth="#4A5B7A", hair="black", beard="short"),
    "wife3": dict(g="f", skin="l", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "granddad3": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="full"),
    "boy3a": dict(g="m", skin="m", top="shirt", cloth="#2E7D6B", hair="black", beard="none"),
    "boy3b": dict(g="m", skin="m", top="shirt", cloth="#C98A2E", hair="brown", beard="none"),
    "boy3c": dict(g="m", skin="m", top="shirt", cloth="#B8372E", hair="black", beard="none"),
    "girl3a": dict(g="f", skin="m", top="dress", cloth="#5B4E7A", hijab="#E9D5EE"),
    "girl3b": dict(g="f", skin="m", top="dress", cloth="#C9783B", hijab="#F7E7B8"),
    "dad3": dict(g="m", skin="t", top="shirt", cloth="#F3EEE2", hair="black", beard="short"),
    "sad3": dict(g="f", skin="t", top="dress", cloth="#D98AA0", hijab="#FBE9EE"),
})


def SAD(who):
    return dict(CAST[who], sad=True)


def two(a, b, pa="talk", pb="stand"):
    return svg(room("living") + person(a, 166, 500, 1.0, pa, 1, turn=1) + person(b, 474, 500, 1.0, pb, -1, turn=-1))


def heart():
    """A red heart torn in two."""
    g = '<rect width="640" height="480" fill="#F6DFC8"/><circle cx="320" cy="240" r="230" fill="#FBEBD8"/><circle cx="320" cy="240" r="170" fill="#FFF6E8"/>'
    left = "M320,150 C290,80 160,70 150,180 C144,270 240,330 320,410 L300,356 L336,312 L292,262 L334,210 Z"
    right = "M320,150 C350,80 480,70 490,180 C496,270 400,330 320,410 L300,356 L336,312 L292,262 L334,210 Z"
    shine = '<path d="M186,186 Q190,136 232,124" stroke="#F2A59E" stroke-width="14" fill="none" stroke-linecap="round"/>'
    return svg(g + f'<g transform="translate(-26,6) rotate(-7 320 400)"><path d="{left}" fill="#C8323C"/>{shine}</g><g transform="translate(26,6) rotate(7 320 400)"><path d="{right}" fill="#A8262F"/></g>')


def apart():
    """A couple who have quarrelled: each looks away from the other."""
    bolt = f'<path d="M334,70 L296,150 L322,150 L304,214 L356,126 L328,126 L350,70 Z" transform="translate(0,120)" fill="{GOLD}"/>'
    return svg(room("living") + person(SAD("husband3"), 156, 500, 1.0, "stand", -1, turn=-1) + person(SAD("wife3"), 484, 500, 1.0, "stand", 1, turn=1) + bolt)


def family():
    """Father, mother, three sons and two daughters."""
    g = room("living") + person("husband3", 150, 500, 0.96, "stand", 1) + person("wife3", 500, 500, 0.96, "stand", -1)
    for who, x, s in (("boy3a", 258, 0.62), ("girl3a", 392, 0.6)):
        g += person(who, x, 470, s, "stand", 1)
    for who, x, s in (("boy3b", 72, 0.54), ("boy3c", 326, 0.5), ("girl3b", 580, 0.5)):
        g += person(who, x, 500, s, "stand", 1)
    return svg(g)


def now():
    """Relatives in a modern sitting room."""
    g = room("living") + person("granddad3", 320, 470, 0.86, "stand", 1) + person("husband3", 480, 480, 0.86, "stand", -1, turn=-1) + person("boy3a", 160, 480, 0.8, "talk", 1, turn=1)
    return svg(g + '<rect x="190" y="424" width="260" height="22" rx="10" fill="#8E5A32"/><rect x="214" y="446" width="16" height="34" fill="#6B4226"/><rect x="410" y="446" width="16" height="34" fill="#6B4226"/>'
               '<ellipse cx="320" cy="420" rx="60" ry="9" fill="#EFE3CB"/><path d="M282,386 L306,386 L302,416 L286,416 Z M334,386 L358,386 L354,416 L338,416 Z" fill="#C98A2E"/>')


def past():
    """An old stone house with an arched gate."""
    g = sky("#9CCBEA", "#F6EBD2") + sun(560, 80, 38, False) + '<rect y="370" width="640" height="110" fill="#DCC08C"/>'
    g += '<path d="M250,170 L400,96 L550,170 L550,400 L250,400 Z" fill="#CFA56C"/><path d="M550,170 L600,196 L600,400 L550,400 Z" fill="#A97F4B"/><path d="M240,174 L400,92 L560,174" stroke="#8E6638" stroke-width="12" fill="none" stroke-linejoin="round"/>'
    for r, y in enumerate(range(190, 400, 26)):
        g += f'<path d="M250,{y} L550,{y}" stroke="#B88D55" stroke-width="3"/>' + "".join(f'<path d="M{x},{y} L{x},{min(y + 26, 400)}" stroke="#B88D55" stroke-width="3"/>' for x in range(276 + (r % 2) * 25, 550, 50))
    g += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#5A3E22"/>' for x, y, w, h in ((376, 134, 22, 28), (408, 134, 22, 28), (420, 250, 40, 50), (490, 250, 40, 50)))
    g += '<path d="M300,400 L300,290 Q332,250 364,290 L364,400 Z" fill="#6B4226"/><path d="M332,272 L332,400" stroke="#4A2D18" stroke-width="4"/>'
    g += '<path d="M40,400 L40,240 Q60,220 120,232 L250,214 L250,400 Z" fill="#E2C290"/><path d="M130,400 L130,316 Q166,266 202,316 L202,400 Z" fill="#7A5534"/><rect x="66" y="290" width="26" height="30" rx="3" fill="#7A5534"/>'
    g += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="8" fill="#C9A36A" stroke="#A97F4B" stroke-width="3"/>' for x, y, w in ((40, 430, 70), (118, 436, 54), (470, 432, 74), (552, 438, 56)))
    return svg(g + palm(610, 420, 0.8))


def walk():
    """A family seen from behind, on the way to the mosque."""
    g = sky("#BFE0F2", "#FBEFD8") + cloud(90, 90, 0.7) + '<rect y="330" width="640" height="150" fill="#DCC9A0"/><path d="M270,330 L370,330 L560,480 L80,480 Z" fill="#EFE2C2"/>'
    g += '<rect x="210" y="220" width="220" height="112" fill="#F6EFDF"/><path d="M256,222 Q258,140 320,126 Q382,140 384,222 Z" fill="#3E8E7E"/>' + f'<path d="M320,128 L320,96" stroke="{GOLD}" stroke-width="6"/><path d="M328,76 A13,13 0 1 0 328,100 A10,10 0 1 1 328,76 Z" fill="{GOLD}"/>'
    g += "".join(f'<rect x="{x}" y="96" width="30" height="236" fill="#F6EFDF"/><rect x="{x - 7}" y="160" width="44" height="10" fill="#D9CCAC"/><path d="M{x - 2},98 L{x + 15},48 L{x + 32},98 Z" fill="#3E8E7E"/>' for x in (160, 450)) + '<path d="M296,332 L296,276 Q320,244 344,276 L344,332 Z" fill="#8E5A32"/>'
    g += leafy_tree(60, 350, 0.7) + leafy_tree(590, 350, 0.7)
    sk = SKIN["m"]
    # hands held, then the three backs
    g += f'<path d="M250,350 Q276,404 300,412 M404,350 Q376,404 344,412" stroke="{sk}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    g += '<path d="M150,300 Q156,246 200,240 Q246,246 252,300 L270,480 L132,480 Z" fill="#3A2F4A"/><path d="M226,262 L262,374" stroke="#3A2F4A" stroke-width="32" stroke-linecap="round"/>'
    g += '<path d="M200,140 Q246,142 248,196 Q250,246 262,292 Q202,320 142,292 Q152,246 152,196 Q154,142 200,140 Z" fill="#C9A6B8"/><path d="M200,152 Q208,230 202,304" stroke="#AE8A9D" stroke-width="5" fill="none"/>'
    g += '<path d="M396,290 Q402,226 452,220 Q504,226 510,290 L524,480 L382,480 Z" fill="#FFFFFF"/><path d="M424,246 L392,370" stroke="#FFFFFF" stroke-width="34" stroke-linecap="round"/><path d="M412,262 L394,360 M452,300 L452,480" stroke="#DAD5C8" stroke-width="4" stroke-linecap="round"/>'
    g += '<path d="M452,108 Q500,110 502,166 L516,270 Q452,302 390,270 L402,166 Q404,110 452,108 Z" fill="#F4F1E8"/><path d="M402,152 Q452,170 502,152" stroke="#2B2622" stroke-width="11" fill="none"/><path d="M430,186 L424,276 M474,186 L480,276" stroke="#D5CFBE" stroke-width="4"/>'
    g += '<path d="M282,412 Q286,378 322,376 Q358,378 362,412 L366,480 L278,480 Z" fill="#2E7D6B"/>' + f'<rect x="310" y="352" width="24" height="30" fill="{sk}"/><circle cx="286" cy="326" r="8" fill="{sk}"/><circle cx="358" cy="326" r="8" fill="{sk}"/><path d="M286,330 Q284,282 322,280 Q360,282 358,330 Q354,360 322,362 Q290,360 286,330 Z" fill="#3A2A28"/>'
    return svg(g + f'<circle cx="286" cy="408" r="11" fill="{sk}"/><circle cx="358" cy="408" r="11" fill="{sk}"/>')


def upset():
    """A father and his cross daughter on a park bench."""
    g = sky("#BFE0F2", "#EAF4FA") + '<rect y="300" width="640" height="180" fill="#8DBE62"/>' + "".join(leafy_tree(x, y, s) for x, y, s in ((90, 330, 1.0), (330, 310, 0.8), (570, 330, 1.05)))
    g += '<rect x="40" y="300" width="560" height="26" rx="8" fill="#A8713F"/><rect x="40" y="340" width="560" height="26" rx="8" fill="#A8713F"/>'
    g += person(SAD("dad3"), 440, 500, 1.0, "stand", 1, turn=1) + person(SAD("sad3"), 190, 490, 0.72, "stand", -1, turn=-1)
    g += '<rect x="24" y="444" width="592" height="28" rx="8" fill="#8E5A32"/><rect x="70" y="470" width="20" height="10" fill="#5D3A1E"/><rect x="550" y="470" width="20" height="10" fill="#5D3A1E"/>'
    return svg(g)


M = {
    'u3_d1': two("mother3", SAD("bilal3")), 'u3_d2': two(SAD("nasir3"), "faysal3"), 'u3_listen': two("ahmad3", "abdullah3", "wave"), 'u3_heart': heart(), 'u3_talk': apart(), 'u3_family': family(),
    'u3_now': now(), 'u3_past': past(), 'u3_walk': walk(), 'u3_upset': upset(),
}
