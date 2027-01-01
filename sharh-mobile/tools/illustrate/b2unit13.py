"""Level 2, Unit 13 (The Islamic world): one illustration for every picture id u13_* in public/content/b2/b2u13.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, T_, card, person, room, sky, svg
from home import door, palm
from holiday import sack
from pray import kaaba_scene
from weather import ball, cloud
from b2unit7 import table
from b2unit9 import globe

CAST.update({
    "fatima13": dict(g="f", skin="m", top="dress", cloth="#2F7F8A", hijab="#F0DFC2"),
    "layla13": dict(g="f", skin="l", top="dress", cloth="#8C3B4E", hijab="#E7C9CF"),
    "salam13": dict(g="m", skin="m", top="thobe", cloth="#D9C8A6", hair="black", beard="short", head="cap"),
    "abdullah13": dict(g="m", skin="t", top="shirt", cloth="#2E5E8C", hair="black", beard="short"),
    "help13": dict(g="m", skin="l", top="shirt", cloth="#2E7D6B", hair="brown", beard="short"),
    "old13": dict(g="m", skin="d", top="thobe", cloth="#FFFFFF", hair="grey", beard="grey", head="cap"),
})
WOOD, WOOD_D = "#C98A3B", "#8E5A32"


def d1():
    """Two friends do a quiz: a globe and question cards on the table."""
    g = room("living") + person("fatima13", 126, 500, 1.0, "talk", 1, turn=1) + person("layla13", 514, 500, 1.0, "stand", -1, turn=-1) + table(420)
    g += '<path d="M292,420 L348,420 L336,402 L304,402 Z" fill="#7E5A2B"/>' + globe(320, 338, 66)
    return svg(g)


def island():
    g = sky("#8EC3EA", "#DDEFF9") + cloud(130, 90, 0.8) + cloud(500, 70, 0.6) + '<rect y="270" width="640" height="210" fill="#2E86B8"/><ellipse cx="320" cy="384" rx="226" ry="52" fill="#7FC4DD"/><path d="M120,384 Q200,318 320,322 Q450,318 520,384 Q320,424 120,384 Z" fill="#F1DDA8"/><path d="M176,366 Q250,326 330,330 Q420,328 466,366 Q320,386 176,366 Z" fill="#8DBE62"/>'
    return svg(g + palm(256, 366, 1.0) + palm(380, 366, 1.15) + "".join(f'<path d="M{x},{y} q18,-10 36,0 t36,0" stroke="#BFE3F5" stroke-width="5" fill="none"/>' for x, y in ((30, 320), (540, 330), (60, 450), (470, 450))))


def crate(x, y, s=1.0):
    """A closed wooden box standing on (x, y)."""
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-130" width="160" height="130" rx="6" fill="{WOOD}"/>'
            + "".join(f'<rect x="-80" y="{b}" width="160" height="6" fill="#A8702C"/>' for b in (-92, -48)) + f'<rect x="-80" y="-130" width="16" height="130" fill="{WOOD_D}"/><rect x="64" y="-130" width="16" height="130" fill="{WOOD_D}"/></g>')


def where(k):
    """A ball on the box, under the table, between two boxes, at the door."""
    g = '<rect width="640" height="480" fill="#F1E6CF"/><rect y="400" width="640" height="80" fill="#D3B98C"/>'
    if k == "on":
        g += crate(320, 430, 1.3) + ball(320, 206, 54)
    if k == "under":
        g += ball(320, 384, 50) + '<rect x="110" y="206" width="420" height="26" rx="8" fill="#A8702C"/><rect x="136" y="232" width="24" height="200" fill="#8E5A32"/><rect x="480" y="232" width="24" height="200" fill="#8E5A32"/>'
    if k == "between":
        g += crate(146, 430, 1.2) + crate(494, 430, 1.2) + ball(320, 380, 54)
    if k == "door":
        g += door(None, x=180) + ball(434, 386, 48)
    return svg(g)


def quiz():
    """A globe with question marks around it."""
    g = '<rect width="640" height="480" fill="#F3E9DE"/>' + globe(320, 226, 158) + '<path d="M176,86 A206,206 0 0 0 320,432 L320,432" fill="none" stroke="#8E5A32" stroke-width="14" stroke-linecap="round"/><path d="M316,430 L324,430 L326,452 L314,452 Z" fill="#8E5A32"/><rect x="230" y="446" width="180" height="18" rx="9" fill="#8E5A32"/>'
    for x, y, c in ((78, 120, "#2E7D6B"), (566, 110, "#C9783B"), (82, 340, "#8C3B4E"), (562, 336, "#2E5E8C")):
        g += f'<rect x="{x - 48}" y="{y - 48}" width="96" height="96" rx="20" fill="{c}"/><path d="M{x + 20},{y - 14} A20,20 0 1 0 {x - 16},{y - 4} Q{x - 8},{y + 4} {x},{y + 6} L{x},{y + 16}" fill="none" stroke="#FFFDF6" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{x}" cy="{y + 32}" r="6" fill="#FFFDF6"/>'
    return svg(g)


def listen():
    """A new magazine; behind it the things that were given: a well, medicine, grain."""
    g = card("#E9E4D8") + '<rect y="400" width="640" height="80" fill="#C9B18A"/>'
    g += '<rect x="42" y="330" width="150" height="90" rx="6" fill="#A9B3BA"/>' + "".join(f'<rect x="{42 + (j % 2) * 20 + i * 50 - 10}" y="{334 + j * 29}" width="44" height="23" rx="3" fill="#8A949C"/>' for j in range(3) for i in range(3)) + '<rect x="192" y="326" width="26" height="100" fill="#E9E4D8"/><rect x="192" y="400" width="26" height="26" fill="#C9B18A"/><rect x="22" y="326" width="20" height="74" fill="#E9E4D8"/><rect x="22" y="400" width="20" height="26" fill="#C9B18A"/><rect x="34" y="318" width="166" height="16" rx="5" fill="#8A949C"/><rect x="50" y="196" width="12" height="124" fill="#8E5A32"/><rect x="172" y="196" width="12" height="124" fill="#8E5A32"/><path d="M26,200 L117,140 L208,200 Z" fill="#B2453B"/><rect x="56" y="222" width="122" height="10" rx="5" fill="#5E3F25"/><path d="M117,232 L117,274" stroke="#5E3F25" stroke-width="4"/><path d="M98,274 L136,274 L130,308 L104,308 Z" fill="#C98A3B"/>'
    g += sack(540, 352, 0.86)
    g += '<g transform="translate(330,232) rotate(-5)"><rect x="-116" y="-160" width="232" height="316" rx="6" fill="#D8CFB8"/><rect x="-122" y="-166" width="232" height="316" rx="6" fill="#2E7D6B"/><rect x="-104" y="-148" width="196" height="64" rx="4" fill="#FFFDF6"/>' + T_(-6, -120, "المُسْلِمونَ", 28, "#1F5B4C") + T_(-6, -91, "يُساعِدونَ", 24, "#1F5B4C") + globe(-6, 30, 84, "m") + '</g>'
    return svg(g)


def world():
    """The Islamic call spreads from Arabia to the four sides of the world."""
    g = '<rect width="640" height="480" fill="#22395E"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#FFFFFF"/>' for x, y in ((60, 60), (140, 160), (60, 330), (580, 80), (606, 220), (590, 400), (40, 440)))
    g += globe(320, 240, 212).replace('<path d="M404,176 L452,186 L470,214 L446,244 L426,232 Z" fill="#8DBE62"/>', f'<path d="M404,176 L452,186 L470,214 L446,244 L426,232 Z" fill="{GOLD}"/>')
    for x1, y1, x2, y2 in ((396, 178, 330, 120), (460, 186, 508, 150), (400, 226, 280, 222), (430, 252, 400, 330)):
        import math
        a = math.atan2(y2 - y1, x2 - x1)
        p = [(x2 - 26 * math.cos(a + d), y2 - 26 * math.sin(a + d)) for d in (0.6, -0.6)]
        g += f'<path d="M{x1},{y1} L{x2},{y2} M{p[0][0]:.0f},{p[0][1]:.0f} L{x2},{y2} L{p[1][0]:.0f},{p[1][1]:.0f}" stroke="#FFFDF6" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def scales():
    g = card("#E9E4D8") + f'<rect x="312" y="120" width="16" height="270" fill="{GOLD}"/><path d="M230,412 Q320,360 410,412 Z" fill="#A8741A"/><rect x="214" y="408" width="212" height="20" rx="8" fill="#A8741A"/><circle cx="320" cy="112" r="20" fill="{GOLD}"/><rect x="130" y="138" width="380" height="14" rx="7" fill="{GOLD}"/>'
    for x in (140, 500):
        g += f'<path d="M{x},146 L{x - 62},286 M{x},146 L{x + 62},286" stroke="#A8741A" stroke-width="4"/><path d="M{x - 78},284 L{x + 78},284 Q{x},352 {x - 78},284 Z" fill="{GOLD}"/>'
    return svg(g)


def d2():
    return svg(library_bg() + person("salam13", 150, 500, 1.0, "talk", 1, turn=1) + person(dict(CAST["abdullah13"], sad=True), 490, 500, 1.0, "stand", -1, turn=-1))


def library_bg():
    from study import shelves
    return shelves()


def bundle():
    """One stick breaks; the tied bundle does not."""
    g = card("#E9E4D8") + '<rect y="390" width="640" height="90" fill="#D3B98C"/>'
    for i, (dy, c) in enumerate(((0, "#A8702C"), (24, "#C98A3B"), (48, "#8E5A32"), (72, "#B5743F"), (96, "#C98A3B"))):
        dx = (0, 14, -10, 8, -4)[i]
        g += f'<rect x="{90 + dx}" y="{128 + dy}" width="460" height="26" rx="13" fill="{c}"/><ellipse cx="{98 + dx}" cy="{141 + dy}" rx="7" ry="12" fill="#EBCB95"/>'
    for x in (220, 400):
        g += f'<rect x="{x}" y="120" width="28" height="142" rx="10" fill="#B2453B"/><path d="M{x},156 l28,-12 M{x},196 l28,-12 M{x},236 l28,-12" stroke="#7E2F2A" stroke-width="4"/>'
    g += '<g transform="translate(300,392) rotate(16)"><path d="M-200,-13 L-6,-13 L-16,-3 L-2,3 L-14,13 L-200,13 Q-212,0 -200,-13 Z" fill="#A8702C"/></g><g transform="translate(340,392) rotate(-16)"><path d="M200,-13 L8,-13 L18,-4 L4,4 L14,13 L200,13 Q212,0 200,-13 Z" fill="#A8702C"/></g>'
    return svg(g)


def aid():
    """A man gives a box of food to an old man."""
    g = sky("#CFE6F2", "#F3EBD8") + cloud(120, 80, 0.8) + cloud(520, 64, 0.6) + '<rect y="390" width="640" height="90" fill="#D8C29A"/><path d="M470,390 L540,250 L640,390 Z" fill="#F7F2E6"/><path d="M540,250 L520,390 L560,390 Z" fill="#D9C8A6"/><path d="M0,390 L70,270 L160,390 Z" fill="#F7F2E6"/><path d="M70,270 L54,390 L88,390 Z" fill="#D9C8A6"/>'
    g += person("help13", 146, 500, 1.0, "shake", 1, turn=1) + person("old13", 498, 500, 1.0, "shake", -1, turn=-1)
    g += '<rect x="254" y="330" width="136" height="94" rx="6" fill="#C98A3B"/><rect x="254" y="330" width="136" height="20" fill="#A8702C"/><rect x="312" y="330" width="20" height="94" fill="#EBCB95"/>'
    g += '<path d="M276,330 L276,306 Q284,296 292,306 L292,330 Z" fill="#FFFFFF"/><ellipse cx="350" cy="318" rx="26" ry="16" fill="#E3B468"/><circle cx="312" cy="318" r="14" fill="#C8323C"/>'
    return svg(g)


def saudi():
    return svg(kaaba_scene())


def oil():
    """An oil pump in the desert."""
    g = sky("#F6DDB0", "#FBEFD6") + '<circle cx="530" cy="90" r="40" fill="#F4C542"/><path d="M0,360 Q160,310 320,356 T640,346 L640,480 L0,480 Z" fill="#E0BC7C"/><rect x="110" y="404" width="400" height="18" rx="5" fill="#5E3F25"/>'
    g += '<path d="M270,404 L320,206 L370,404 M288,336 L352,336" stroke="#2E5E8C" stroke-width="16" fill="none" stroke-linejoin="round"/><g transform="rotate(-12 320 206)"><rect x="150" y="192" width="330" height="26" rx="6" fill="#B2453B"/><path d="M150,150 Q110,205 150,262 L174,250 L174,162 Z" fill="#7E2F2A"/><rect x="440" y="180" width="62" height="54" rx="8" fill="#7E2F2A"/></g><path d="M142,284 L142,404" stroke="#23272D" stroke-width="7"/><rect x="122" y="368" width="40" height="38" fill="#23272D"/><circle cx="452" cy="360" r="40" fill="#23272D"/><circle cx="452" cy="360" r="12" fill="#A9B3BA"/><path d="M474,164 L458,338" stroke="#23272D" stroke-width="9"/>'
    return svg(g + '<path d="M560,300 Q528,352 560,366 Q592,352 560,300 Z" fill="#23272D"/>')


def cocoa():
    """Cocoa pods, one open, and a cup of cocoa."""
    g = card("#E9E4D8") + '<path d="M60,404 L580,404 L560,440 L80,440 Z" fill="#B5743F"/>'
    g += '<g transform="translate(196,250) rotate(-24)"><ellipse rx="86" ry="140" fill="#D98A2B"/><path d="M0,-138 Q-30,0 0,138 M0,-138 Q30,0 0,138 M-16,-134 Q-88,0 -16,134 M16,-134 Q88,0 16,134" stroke="#A8601A" stroke-width="6" fill="none"/><rect x="-8" y="-172" width="16" height="40" rx="6" fill="#6E9B4A"/></g>'
    g += '<g transform="translate(360,316) rotate(66)"><ellipse rx="70" ry="118" fill="#A8601A"/><ellipse rx="52" ry="98" fill="#F3E3C6"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="22" fill="#FFFDF6"/><ellipse cx="{x}" cy="{y}" rx="10" ry="14" fill="#6B3E22"/>' for y in (-62, -20, 22, 62) for x in (-20, 20)) + '</g>'
    g += '<path d="M446,190 L566,190 L554,300 Q550,316 532,316 L480,316 Q462,316 458,300 Z" fill="#2E7D6B"/><ellipse cx="506" cy="190" rx="60" ry="14" fill="#6B3E22"/><path d="M562,216 q42,2 34,40 q-8,26 -40,22" fill="none" stroke="#2E7D6B" stroke-width="13"/><path d="M488,164 q-12,-18 0,-36 M522,164 q-12,-18 0,-36" stroke="#C9BFA8" stroke-width="7" fill="none" stroke-linecap="round"/>'
    return svg(g)


M = {'u13_d1': d1(), 'u13_island': island(), 'u13_on': where("on"), 'u13_under': where("under"), 'u13_between': where("between"), 'u13_door': where("door"), 'u13_quiz': quiz(), 'u13_listen': listen(), 'u13_world': world(),
     'u13_ball': svg(card("#E9E4D8") + ball(320, 240, 150)), 'u13_scales': scales(), 'u13_d2': d2(), 'u13_bundle': bundle(), 'u13_aid': aid(), 'u13_saudi': saudi(), 'u13_oil': oil(), 'u13_cocoa': cocoa()}
