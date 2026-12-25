"""Level 2, Unit 10 (Cleanliness): one illustration for every picture id u10_* in public/content/b2/b2u10.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, T_, ambulance, card, pain_marks, person, room, sky, sparkle, svg
from study import college
from weather import cloud, leafy_tree, sun
from b2unit1 import LONG, burger
from b2unit4 import tower

CAST.update({
    "john10": dict(g="m", skin="l", top="shirt", cloth="#5E8C6A", hair="brown", beard="none"),
    "imad10": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="short"),
    "amir10": dict(g="m", skin="t", top="shirt", cloth="#C9783B", hair="black", beard="short"),
    "mahmud10": dict(g="m", skin="m", top="thobe", cloth="#D9C8A6", hair="black", beard="full"),
    "hind10": dict(g="f", skin="m", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "badr10": dict(g="m", skin="m", top="shirt", cloth="#2F7F8A", hair="black", beard="none"),
    "father10": dict(g="m", skin="m", top="shirt", cloth="#4D5B6A", hair="black", beard="full"),
    "mother10": dict(g="f", skin="m", top="dress", cloth="#3F6E5B", hijab="#EFE3CB"),
    "ala10": dict(g="m", skin="m", top="shirt", cloth="#8A7A5E", hair="black", beard="none"),
    "neat10": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="none"),
    "cleaner10": dict(g="m", skin="t", top="shirt", cloth="#E07B28", hair="black", beard="short"),
    "boy10": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="none"),
})
WATER = "#7FC4E8"


def bin_(x, y, s=1.0, c="#2E7D5B", d="#235F46"):
    """A rubbish bin on wheels; (x, y) is the ground under its middle."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-62,-150 L62,-150 L48,-14 L-48,-14 Z" fill="{c}"/><path d="M-26,-134 L-20,-30 M0,-134 L0,-30 M26,-134 L20,-30" stroke="{d}" stroke-width="8" stroke-linecap="round"/><rect x="-74" y="-172" width="148" height="26" rx="10" fill="{d}"/>'
            f'<rect x="-24" y="-186" width="48" height="16" rx="7" fill="{d}"/><circle cx="-36" cy="-12" r="13" fill="#2A2620"/><circle cx="36" cy="-12" r="13" fill="#2A2620"/></g>')


def bag(x, y, s=1.0, c="#3A3F46"):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-14,-84 Q-70,-58 -56,-8 Q-50,2 0,2 Q50,2 56,-8 Q70,-58 14,-84 Z" fill="{c}"/><path d="M-20,-108 L-6,-84 L6,-84 L20,-108 Q0,-98 -20,-108 Z" fill="{c}"/><path d="M-16,-84 L16,-84" stroke="#C9A45C" stroke-width="8" stroke-linecap="round"/><path d="M-30,-52 Q-38,-30 -32,-14" stroke="#6B727A" stroke-width="5" fill="none" stroke-linecap="round"/></g>'


def litter(x, y):
    """Things thrown on the ground: a can, a crumpled paper, a banana skin."""
    return (f'<g transform="translate({x},{y})"><rect x="-70" y="-20" width="40" height="22" rx="5" fill="#C8323C"/><path d="M-62,-20 L-62,2 M-38,-20 L-38,2" stroke="#8E959C" stroke-width="4"/><path d="M-8,0 L-14,-18 L4,-28 L20,-20 L18,0 Z" fill="#FFFDF6" stroke="#C9BFA8" stroke-width="3"/><path d="M-4,-10 L8,-18 L12,-4" stroke="#C9BFA8" stroke-width="3" fill="none"/>'
            '<path d="M40,2 Q52,-22 62,-26 Q70,-20 86,2 Q72,-6 64,-10 Q54,-4 40,2 Z" fill="#E8B92E"/></g>')


def tap(x, y, s=1.0, long=90):
    """A tap that runs; (x, y) is where the water leaves it."""
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-10" y="0" width="20" height="{long}" rx="9" fill="{WATER}"/><path d="M-3,8 L-3,{long - 10}" stroke="#D5EEFA" stroke-width="5" stroke-linecap="round"/><path d="M-18,2 L-18,-30 Q-18,-60 14,-60 L96,-60 L96,-28 L24,-28 Q18,-28 18,-20 L18,2 Z" fill="#B4BEC6"/><rect x="92" y="-72" width="18" height="56" rx="6" fill="#8E9AA4"/><path d="M44,-60 L44,-82 M20,-84 L68,-84" stroke="#8E9AA4" stroke-width="13" stroke-linecap="round"/></g>')


def tiles(c="#DCE9EA", l="#C3D6D8", h=400):
    return f'<rect width="640" height="480" fill="{c}"/>' + "".join(f'<path d="M0,{y} L640,{y}" stroke="{l}" stroke-width="3"/>' for y in range(40, h, 60)) + "".join(f'<path d="M{x},0 L{x},{h}" stroke="{l}" stroke-width="3"/>' for x in range(40, 640, 80))


def dirt(x, y, s=1.0, c="#6B5334"):
    return f'<g transform="translate({x},{y}) scale({s})" fill="{c}" opacity=".75"><path d="M-22,0 Q-20,-16 -4,-14 Q10,-22 18,-6 Q26,8 8,12 Q-14,18 -22,0 Z"/><circle cx="30" cy="16" r="5"/><circle cx="-28" cy="20" r="4"/></g>'


def flacon(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-84,-150 Q-84,-176 -58,-176 L58,-176 Q84,-176 84,-150 L84,-22 Q84,0 62,0 L-62,0 Q-84,0 -84,-22 Z" fill="#F6E3B4" stroke="#C9973A" stroke-width="7"/><path d="M-76,-104 L76,-104 L76,-24 Q76,-8 60,-8 L-60,-8 Q-76,-8 -76,-24 Z" fill="#E2A93C"/><path d="M-58,-150 L-58,-36" stroke="#FFFDF6" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
            f'<rect x="-28" y="-206" width="56" height="32" rx="5" fill="#C9973A"/><path d="M-36,-262 L36,-262 L44,-206 L-44,-206 Z" fill="#8C6420"/><path d="M-30,-250 L-34,-214" stroke="#D9B25C" stroke-width="7" stroke-linecap="round"/><rect x="-44" y="-86" width="88" height="54" rx="6" fill="#FFFDF6"/>' + T_(0, -48, "عِطْر", 34, "#8C6420") + '</g>')


def d1():
    return svg(college("الجامِعَةُ") + person("john10", 156, 500, 1.0, "talk", 1, turn=1) + person("imad10", 480, 500, 1.0, "stand", -1, turn=-1))


def perfume():
    g = card("#F1E6CF") + '<ellipse cx="320" cy="414" rx="170" ry="20" fill="#D9C49A"/>' + flacon(320, 410, 1.15)
    return svg(g + "".join(sparkle(x, y, r) for x, y, r in ((150, 150, 22), (500, 120, 26), (520, 270, 16), (120, 280, 14))))


def street(dirty=False):
    g = sky("#CFE6F2", "#F3EBD8") + cloud(120, 74, 0.7) + tower(20, 330, 130, 210, "#D9C08A", "#B59A62") + tower(480, 330, 140, 230, "#D9A98A", "#B5806A") + tower(250, 330, 120, 160, "#C7B8D0", "#A594B0")
    return g + '<rect y="326" width="640" height="154" fill="#B9B4A8"/><path d="M0,330 L640,330" stroke="#8E8A80" stroke-width="7"/>'


def listen():
    """Two neighbours in a street with rubbish on the ground."""
    g = street() + bag(300, 380, 0.9) + bag(352, 392, 0.7, "#5E656C") + litter(320, 440)
    return svg(g + person("amir10", 120, 500, 1.0, "talk", 1, turn=1) + person("mahmud10", 520, 500, 1.0, "stand", -1, turn=-1))


def wudu():
    """A man makes ablution at a row of taps."""
    g = tiles() + '<path d="M0,40 L640,40" stroke="#2E7D6B" stroke-width="26"/>' + '<rect y="400" width="640" height="80" fill="#A9BFC2"/>'
    g += "".join(f'<g transform="translate({x},0)">' + tap(0, 250, 0.8, 0 if x > 460 else 190) + '</g>' for x in (400, 540))
    g += person("imad10", 196, 500, 1.06, "shake", 1, turn=1)
    return svg(g + '<rect x="330" y="394" width="310" height="86" rx="10" fill="#EEF4F5"/><rect x="330" y="394" width="310" height="22" rx="10" fill="#FFFFFF"/><ellipse cx="400" cy="405" rx="34" ry="8" fill="' + WATER + '"/>')


def wash():
    g = tiles("#E4EEF0", "#CCDCDF") + tap(330, 150, 1.25, 110) + '<path d="M150,330 L510,330 Q500,440 420,446 L240,446 Q160,440 150,330 Z" fill="#FFFFFF" stroke="#B9C6CC" stroke-width="6"/><ellipse cx="330" cy="332" rx="180" ry="26" fill="#F4F8F9" stroke="#B9C6CC" stroke-width="6"/><ellipse cx="330" cy="336" rx="140" ry="15" fill="' + WATER + '"/>'
    return svg(g + "".join(f'<path d="M{x},{y} q-13,20 0,28 q13,-8 0,-28 Z" fill="{WATER}"/>' for x, y in ((270, 236), (392, 250), (250, 286), (412, 206))) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="#BFE0F2" stroke-width="4"/>' for x, y, r in ((140, 230, 24), (180, 190, 14), (500, 270, 20), (530, 232, 12))) + '<rect x="42" y="372" width="104" height="52" rx="22" fill="#8DC9A0"/><path d="M66,392 L120,392" stroke="#FFFDF6" stroke-width="7" stroke-linecap="round"/>')


def d2():
    """The family talks about dinner at home."""
    g = room("living")
    for who, x, b, s, p, t in (("father10", 92, 452, 0.86, "stand", 1), ("mother10", 240, 452, 0.84, "stand", 1), ("hind10", 412, 470, 0.72, "talk", -1), ("badr10", 556, 470, 0.72, "wave", -1)):
        g += person(LONG(who), x, b, s, p, t, turn=t)
    return svg(g)


def ill():
    """Two children and the father hold their stomachs, the mother calls for help."""
    g = room("living") + person(dict(LONG("father10"), sad=True), 84, 446, 0.8, "belly", 1, turn=1) + person(dict(LONG("hind10"), sad=True), 238, 466, 0.72, "belly", 1, turn=1) + person(dict(LONG("badr10"), sad=True), 392, 466, 0.72, "belly", 1, turn=1)
    return svg(g + pain_marks(84, 466, 44, n=5) + pain_marks(238, 484, 40, n=5) + pain_marks(392, 484, 40, n=5) + person(LONG("mother10"), 550, 446, 0.84, "phone", 1, turn=-1))


def meal():
    fries = "".join(f'<rect x="{x}" y="{y}" width="13" height="90" rx="3" fill="{c}" transform="rotate({r} {x} {y + 90})"/>' for x, y, c, r in ((452, 214, "#F4C64F", -12), (470, 200, "#E8B338", -5), (488, 208, "#F4C64F", 0), (506, 198, "#E8B338", 5), (524, 212, "#F4C64F", 12)))
    g = card("#E9E4D8") + '<path d="M66,400 L574,400 L548,438 L92,438 Z" fill="#B5743F"/>' + burger(246, 316, 1.05) + fries + '<path d="M436,278 Q492,304 550,278 L536,402 L450,402 Z" fill="#C8323C"/><path d="M462,330 L524,330" stroke="#FFFDF6" stroke-width="10" stroke-linecap="round"/>'
    return svg(g)


def amb():
    g = sky("#CFE6F2", "#F3EBD8") + cloud(520, 80, 0.7) + tower(40, 370, 120, 250, "#D9C08A", "#B59A62") + tower(500, 370, 130, 200, "#C7B8D0", "#A594B0") + '<rect y="370" width="640" height="110" fill="#6B7178"/><path d="M0,456 L640,456" stroke="#FFFDF6" stroke-width="7" stroke-dasharray="34 24"/>'
    return svg(g + ambulance(320, 440, 1.1))


def bro():
    """Two brothers: a tidy one and one in stained clothes."""
    g = room("living") + person("neat10", 164, 500, 1.02, "stand", 1, turn=1) + person("ala10", 476, 500, 1.02, "wave", -1, turn=-1)
    return svg(g + sparkle(56, 330, 18) + sparkle(272, 372, 14) + dirt(452, 440, 0.8) + dirt(500, 462, 0.6))


def park():
    g = sky("#BFE0F2", "#F3EBD8") + sun(84, 80, 36, False) + cloud(330, 70, 0.7) + tower(430, 300, 80, 170, "#D9C08A", "#B59A62") + tower(530, 300, 90, 210, "#7FA9C9", "#5E87A8") + '<rect y="296" width="640" height="100" fill="#8DBE62"/>' + leafy_tree(110, 340, 0.9) + leafy_tree(350, 326, 0.7)
    return g + '<rect y="392" width="640" height="88" fill="#D8CFB8"/><path d="M0,396 L640,396" stroke="#B9AE92" stroke-width="7"/>'


def clean():
    """A boy puts rubbish into a bin, a street cleaner stands on the other side."""
    g = park() + person(LONG("cleaner10"), 540, 456, 0.9, "stand", -1, turn=-1) + person(LONG("boy10"), 140, 456, 0.9, "shake", 1, turn=1) + bin_(352, 466, 1.0)
    return svg(g)


def bin_pic():
    return svg(park() + bin_(320, 446, 1.75) + bag(500, 446, 0.8))


def broom():
    """A boy sweeps the floor at home."""
    g = room("living") + person(LONG("neat10"), 250, 440, 0.98, "grip", 1, turn=1)
    stick = '<g transform="translate(333,307) rotate(-14)"><path d="M0,-150 L0,-18 M0,20 L0,96" stroke="#C99A5B" stroke-width="13" stroke-linecap="round"/><rect x="-34" y="90" width="68" height="20" rx="7" fill="#C8323C"/><path d="M-34,108 L34,108 L50,160 L-50,160 Z" fill="#E8B92E"/><path d="M-20,114 L-28,156 M0,114 L0,156 M20,114 L28,156" stroke="#B98A1E" stroke-width="5" stroke-linecap="round"/></g>'
    return svg(g + stick + dirt(470, 458, 0.7, "#A08A66") + dirt(530, 446, 0.45, "#A08A66"))


M = {
    'u10_d1': d1(), 'u10_perfume': perfume(), 'u10_listen': listen(), 'u10_wudu': wudu(), 'u10_wash': wash(), 'u10_d2': d2(), 'u10_ill': ill(), 'u10_burger': meal(), 'u10_ambulance': amb(),
    'u10_bro': bro(), 'u10_clean': clean(), 'u10_bin': bin_pic(), 'u10_broom': broom(),
}
