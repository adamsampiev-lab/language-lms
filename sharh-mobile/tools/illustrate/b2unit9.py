"""Level 2, Unit 9 (The world is a small village): one illustration for every picture id u9_* in public/content/b2/b2u09.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, T_, person, room, sky, svg
from home import palm
from study import college
from weather import cloud, sun
from b2unit1 import LONG
from b2unit4 import tower
from b2unit5 import camel_at, words
from b2unit7 import table

CAST.update({
    "ahmad9": dict(g="m", skin="m", top="shirt", cloth="#C9783B", hair="black", beard="none"),
    "mahmud9": dict(g="m", skin="t", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "amina9": dict(g="f", skin="m", top="dress", cloth="#5B4E7A", hijab="#EFE3CB"),
    "zaynab9": dict(g="f", skin="t", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "student9": dict(g="f", skin="m", top="dress", cloth="#3F6E5B", hijab="#E9D5EE"),
    "fatima9": dict(g="f", skin="l", top="dress", cloth="#2F3B4C", hijab="#D9C8A6"),
    "driver9": dict(g="m", skin="t", top="thobe", cloth="#C9A66B", head="ghutra", ghutra="white", beard="full"),
})


def globe(x, y, r, i="g"):
    """The Earth with Africa, Europe and Asia; i = its own clip id in the picture."""
    k = r / 176
    return (f'<g transform="translate({x},{y}) scale({k}) translate(-320,-240)"><circle cx="320" cy="240" r="176" fill="#4E9AC7"/><clipPath id="{i}9"><circle cx="320" cy="240" r="176"/></clipPath><g clip-path="url(#{i}9)">'
            '<path d="M250,190 Q250,150 300,158 L352,166 L392,176 L402,214 L426,238 L396,290 L380,344 L346,380 L318,344 L314,286 L262,276 L236,236 Z" fill="#8DBE62"/><path d="M404,176 L452,186 L470,214 L446,244 L426,232 Z" fill="#8DBE62"/>'
            '<path d="M262,140 L286,96 L346,70 L420,76 L500,116 L520,170 L470,180 L410,160 L360,150 L316,146 Z" fill="#79AC52"/><path d="M140,120 L196,110 L214,160 L180,220 L196,270 L176,350 L130,300 Z" fill="#8DBE62"/></g><circle cx="320" cy="240" r="176" fill="none" stroke="#BFE0F2" stroke-width="8"/></g>')


def pc(x, y, s=1.0, scr="#1F5B73"):
    """A small open laptop; (x, y) is the middle of its foot."""
    return f'<g transform="translate({x},{y}) scale({s})"><rect x="-52" y="-74" width="104" height="70" rx="7" fill="#23272D"/><rect x="-44" y="-66" width="88" height="54" rx="3" fill="{scr}"/><path d="M-52,-4 L52,-4 L68,12 L-68,12 Z" fill="#9AA3AD"/><path d="M-30,-48 L24,-48 M-30,-36 L6,-36" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/></g>'


def letter(x, y, s=1.0, r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><rect x="-40" y="-27" width="80" height="54" rx="6" fill="#FFFDF6" stroke="#B8372E" stroke-width="5"/><path d="M-37,-22 L0,8 L37,-22" fill="none" stroke="#B8372E" stroke-width="5" stroke-linejoin="round"/></g>'


def plane(x, y, s=1.0):
    """An airliner that flies to the right."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-160,-14 L-196,-76 L-158,-76 L-112,-22 Z" fill="#2E7D6B"/><path d="M-176,-4 Q-170,-28 -130,-28 L110,-28 Q164,-26 180,0 Q164,24 110,26 L-110,26 Q-170,22 -176,-4 Z" fill="#FFFFFF"/><path d="M-176,-4 Q-150,14 -110,14 L172,10 Q160,24 110,26 L-110,26 Q-170,22 -176,-4 Z" fill="#D5DEE5"/>'
            + "".join(f'<rect x="{a}" y="-14" width="11" height="13" rx="4" fill="#4E9AC7"/>' for a in range(-110, 110, 22)) + '<path d="M128,-14 L156,-12 L164,-2 L128,-2 Z" fill="#4E9AC7"/><path d="M10,8 L-66,92 L-30,92 L70,10 Z" fill="#B9C6D0"/><ellipse cx="12" cy="52" rx="28" ry="12" fill="#2E7D6B"/><path d="M-160,2 L-206,26 L-180,26 L-124,8 Z" fill="#B9C6D0"/></g>')


def dove(x, y, s=1.0):
    """A carrier pigeon that flies to the right with a letter on its leg."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-6 L-122,-84 Q-60,-112 30,-24 Z" fill="#9AA3AD"/><path d="M-116,18 L-178,2 L-176,40 L-108,40 Z" fill="#8E959C"/><path d="M-126,30 Q-70,-32 20,-34 Q58,-70 92,-52 Q112,-42 108,-20 Q90,44 0,56 Q-80,62 -126,30 Z" fill="#C7CDD3"/><path d="M58,-52 Q84,-32 74,2 Q104,-6 108,-24 Q112,-44 92,-52 Q74,-60 58,-52 Z" fill="#6E9A8E"/>'
            '<path d="M106,-40 L134,-30 L107,-24 Z" fill="#D99A2B"/><circle cx="90" cy="-38" r="5.5" fill="#23272D"/><path d="M-20,-4 Q-60,-100 10,-150 Q60,-90 34,-8 Z" fill="#E1E6EA"/><path d="M-2,-24 Q-24,-84 10,-130 M16,-22 Q10,-70 22,-104" fill="none" stroke="#B4BCC4" stroke-width="5"/><path d="M-20,54 L-26,80" stroke="#C8564E" stroke-width="7"/><rect x="-50" y="76" width="46" height="18" rx="8" fill="#FFFDF6" stroke="#C9A45C" stroke-width="4"/></g>')


def cart_at(x, y, s=1.0):
    """A wooden cart with four wheels; (x, y) is the ground under its middle."""
    def wheel(a, r):
        return f'<g transform="translate({a},{-r})"><circle r="{r - 5}" fill="none" stroke="#7E4E2B" stroke-width="11"/>' + "".join(f'<path d="M0,0 L0,{-r + 8}" stroke="#7E4E2B" stroke-width="7" transform="rotate({k * 45})"/>' for k in range(8)) + '<circle r="10" fill="#5E3A1E"/></g>'
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M150,-74 L262,-92" stroke="#7E4E2B" stroke-width="11" stroke-linecap="round"/>' + "".join(f'<path d="M{a},-104 Q{a},-150 {a + 38},-150 Q{a + 76},-150 {a + 76},-104 Z" fill="{c}"/>' for a, c in ((-140, "#D9C08A"), (-58, "#C9A66B"), (26, "#D9C08A")))
            + '<path d="M-168,-116 L168,-116 L150,-58 L-150,-58 Z" fill="#B5743F"/><path d="M-163,-98 L163,-98 M-157,-78 L157,-78" stroke="#8E5A32" stroke-width="5"/>' + wheel(-98, 52) + wheel(98, 52) + '</g>')


def boat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-20 L0,-270" stroke="#7E4E2B" stroke-width="11"/><path d="M10,-262 Q150,-170 134,-50 L10,-50 Z" fill="#FFFDF6"/><path d="M-10,-230 Q-104,-140 -112,-50 L-10,-50 Z" fill="#F0DFC2"/><path d="M20,-120 L139,-120" stroke="#D8C9A6" stroke-width="5"/><path d="M0,-270 L44,-256 L0,-242 Z" fill="#C8323C"/>'
            '<path d="M-160,-34 L170,-34 Q150,34 96,36 L-96,36 Q-146,30 -160,-34 Z" fill="#8E5A32"/><path d="M-154,-14 L164,-14" stroke="#D9A458" stroke-width="7"/></g>')


def d1():
    """Two friends at a computer."""
    return svg(room("living") + person("ahmad9", 150, 490, 1.0, "talk", 1, turn=1) + person("mahmud9", 470, 490, 1.0, "stand", -1, turn=-1) + table(404)
               + '<path d="M286,404 L298,378 L354,378 L366,404 Z" fill="#6B6B6B"/><rect x="238" y="254" width="176" height="126" rx="9" fill="#23272D"/><rect x="248" y="264" width="156" height="106" rx="3" fill="#EAF2F6"/>' + letter(290, 316, 0.7) + words(332, 298, 60, 3, "#7FA9C9", 18))


def net():
    """Computers all over the world joined by lines."""
    g = '<rect width="640" height="480" fill="#1F3A52"/>'
    for x, y in ((100, 120), (540, 120), (100, 390), (540, 390)):
        g += f'<path d="M320,240 L{x},{y - 20}" stroke="{GOLD}" stroke-width="7" stroke-dasharray="4 14" stroke-linecap="round"/>'
    return svg(g + globe(320, 240, 122) + "".join(pc(x, y, 1.05) for x, y in ((100, 134), (540, 134), (100, 404), (540, 404))))


def screen():
    g = '<rect width="640" height="480" fill="#E6EEF0"/>' + table(420) + '<path d="M270,420 L286,360 L354,360 L370,420 Z" fill="#6B6B6B"/><rect x="110" y="50" width="420" height="314" rx="18" fill="#23272D"/><rect x="128" y="68" width="384" height="270" rx="6" fill="#EAF2F6"/><rect x="128" y="68" width="384" height="42" fill="#2E5E8C"/>'
    g += letter(490, 90, 0.36) + T_(400, 98, "البَريدُ", 26, "#FFFFFF")
    for i, c in enumerate((GOLD, "#C9BFA8", "#C9BFA8", "#C9BFA8")):
        y = 146 + i * 50
        g += f'<circle cx="480" cy="{y}" r="15" fill="{("#C9783B", "#5B4E7A", "#2E7D6B", "#8C3B4E")[i]}"/><path d="M448,{y - 8} L{330 - i * 14},{y - 8}" stroke="#4A3F36" stroke-width="7" stroke-linecap="round"/><path d="M448,{y + 10} L{230 + i * 22},{y + 10}" stroke="#B4BCC4" stroke-width="6" stroke-linecap="round"/><circle cx="158" cy="{y}" r="7" fill="{c}"/>'
    return svg(g)


def listen():
    g = room("living") + person("amina9", 160, 500, 1.0, "talk", 1, turn=1) + person("zaynab9", 480, 500, 1.0, "stand", -1, turn=-1)
    return svg(g + '<rect x="250" y="430" width="150" height="60" rx="8" fill="#8E5A32"/><rect x="242" y="420" width="166" height="16" rx="6" fill="#A8702C"/>' + "".join(f'<path d="M{x},392 L{x + 38},392 L{x + 32},420 L{x + 6},420 Z" fill="#FFFDF6" stroke="#C9BFA8" stroke-width="3"/><path d="M{x + 12},382 q6,-9 0,-18 M{x + 25},382 q6,-9 0,-18" fill="none" stroke="#C9BFA8" stroke-width="4" stroke-linecap="round"/>' for x in (268, 344)))


def means():
    """Four scenes: a camel and a pigeon (then), a plane and the network (now)."""
    def cell(x, y, body, i):
        return f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="302" height="222" rx="16"/></clipPath><g clip-path="url(#c{i})">{body}</g>'
    g = '<rect width="640" height="480" fill="#F6E7C8"/>'
    g += cell(12, 12, '<rect x="12" y="12" width="302" height="222" fill="#F2C98A"/><path d="M0,180 Q120,140 330,176 L330,240 L0,240 Z" fill="#D9A458"/>' + camel_at(172, 214, 0.55), 1)
    g += cell(326, 12, '<rect x="326" y="12" width="302" height="222" fill="#7FB8DC"/>' + cloud(560, 70, 0.5) + cloud(390, 196, 0.5) + plane(478, 128, 0.62), 2)
    g += cell(12, 246, '<rect x="12" y="246" width="302" height="222" fill="#BFE0F2"/>' + cloud(80, 430, 0.5) + dove(172, 374, 0.86), 3)
    g += cell(326, 246, '<rect x="326" y="246" width="302" height="222" fill="#1F3A52"/>' + "".join(f'<path d="M477,357 L{x},{y}" stroke="{GOLD}" stroke-width="5" stroke-dasharray="3 10" stroke-linecap="round"/>' for x, y in ((370, 300), (584, 300), (370, 430), (584, 430))) + globe(477, 357, 60) + "".join(pc(x, y, 0.52) for x, y in ((370, 306), (584, 306), (370, 442), (584, 442))), 4)
    return svg(g)


def cart():
    g = sky("#F2D9A6", "#FBEBD0") + sun(92, 84, 34, False) + '<path d="M0,310 Q160,262 340,300 T640,280 L640,480 L0,480 Z" fill="#D9B67A"/>' + palm(560, 330, 0.8) + palm(40, 330, 0.6) + '<path d="M0,420 L640,404 L640,480 L0,480 Z" fill="#C99A5B"/>'
    return svg(g + cart_at(290, 440, 1.15) + person(LONG("driver9"), 556, 474, 0.8, "stand", -1, turn=-1))


def sail():
    g = sky("#9FD0EA", "#F3EBD8") + sun(530, 84, 36, False) + cloud(110, 90, 0.7) + '<rect y="326" width="640" height="154" fill="#3F86B0"/>' + boat(310, 350, 1.05)
    return svg(g + "".join(f'<path d="M{x},{y} q20,-13 40,0 t40,0 t40,0" fill="none" stroke="#9CCBE4" stroke-width="6" stroke-linecap="round"/>' for x, y in ((40, 400), (250, 422), (470, 396), (90, 450), (400, 456))))


def pigeon():
    return svg(sky("#9FD0EA", "#F8EBCF") + cloud(110, 100, 0.8) + cloud(540, 360, 0.7) + '<path d="M0,430 Q160,390 330,424 T640,410 L640,480 L0,480 Z" fill="#8DBE62"/>' + dove(318, 262, 1.55))


def d2():
    return svg(college("الجامِعَةُ") + person("student9", 160, 500, 1.0, "talk", 1, turn=1) + person("fatima9", 480, 500, 1.0, "stand", -1, turn=-1))


def nadwa():
    """Speakers at a long table in front of a globe, seen from the hall."""
    g = '<rect width="640" height="480" fill="#3A2E4E"/><rect x="200" y="16" width="240" height="142" rx="8" fill="#EAF2F6"/>' + globe(320, 87, 58)
    for who, x, f in (("amina9", 130, 1), ("zaynab9", 320, 1), ("fatima9", 510, -1)):
        g += person(LONG(who), x, 392, 0.72, "stand", f, turn=0 if x == 320 else f)
    g += '<rect y="410" width="640" height="70" fill="#2C2240"/><rect x="40" y="330" width="560" height="96" rx="6" fill="#8E5A32"/><rect x="30" y="320" width="580" height="18" rx="6" fill="#B5743F"/>' + "".join(f'<path d="M{x},320 L{x},292" stroke="#23272D" stroke-width="5"/><rect x="{x - 6}" y="276" width="12" height="22" rx="6" fill="#23272D"/>' for x in (184, 374, 458))
    return svg(g + "".join(f'<path d="M{x - 40},480 Q{x - 40},436 {x},436 Q{x + 40},436 {x + 40},480 Z" fill="{c}"/>' for x, c in ((60, "#2E7D6B"), (164, "#C9A66B"), (268, "#8C3B4E"), (372, "#2F5D8A"), (476, "#D9C8A6"), (580, "#5B4E7A"))))


def ebook():
    """A paper book next to an electronic one."""
    g = '<rect width="640" height="480" fill="#EADFC8"/>' + table(410)
    g += '<path d="M40,370 Q110,330 180,368 Q250,330 320,370 L320,156 Q250,118 180,154 Q110,118 40,156 Z" fill="#8C3B4E"/><path d="M52,356 Q116,318 180,358 L180,150 Q116,112 52,146 Z" fill="#FFFDF6"/><path d="M308,356 Q244,318 180,358 L180,150 Q244,112 308,146 Z" fill="#FFF8E6"/><path d="M180,150 L180,358" stroke="#D8C9A6" stroke-width="5"/>'
    g += words(74, 176, 86, 7, gap=22) + words(200, 176, 86, 7, gap=22) + '<rect x="390" y="104" width="200" height="284" rx="18" fill="#23272D"/><rect x="408" y="126" width="164" height="226" rx="5" fill="#EAF2F6"/><circle cx="490" cy="370" r="9" fill="#5E656C"/>' + words(428, 156, 124, 8, "#7FA9C9", 24)
    return svg(g)


def ns():
    """Two sides of the world: tall buildings and small poor houses."""
    g = '<clipPath id="nn"><rect width="314" height="480"/></clipPath><clipPath id="ss"><rect x="326" width="314" height="480"/></clipPath><rect width="640" height="480" fill="#FFFDF6"/><g clip-path="url(#ss)"><rect x="326" width="314" height="480" fill="#BFE0F2"/>' + cloud(420, 80, 0.6)
    g += tower(346, 400, 76, 250, "#7FA9C9", "#5E87A8") + tower(436, 400, 88, 310, "#D9C08A", "#B59A62") + tower(540, 400, 80, 220, "#9FC3A8", "#7CA287") + '<rect x="326" y="400" width="314" height="80" fill="#8DBE62"/><path d="M326,440 L640,440" stroke="#FFFDF6" stroke-width="8" stroke-dasharray="26 18"/></g>'
    g += '<g clip-path="url(#nn)"><rect width="314" height="480" fill="#F0D3A0"/><path d="M0,330 Q140,290 314,326 L314,480 L0,480 Z" fill="#C99A5B"/>'
    for x, y, w, c, r in ((26, 330, 130, "#B58A5E", "#8E959C"), (170, 362, 122, "#A87A50", "#7E6A56")):
        g += f'<rect x="{x}" y="{y - 90}" width="{w}" height="120" fill="{c}"/><path d="M{x - 14},{y - 78} L{x + 8},{y - 118} L{x + w - 6},{y - 122} L{x + w + 14},{y - 82} Z" fill="{r}"/><path d="M{x + 30},{y - 118} L{x + 24},{y - 80} M{x + 70},{y - 120} L{x + 70},{y - 82}" stroke="#5E5046" stroke-width="4"/><rect x="{x + 18}" y="{y - 36}" width="36" height="66" fill="#4A3526"/><rect x="{x + w - 46}" y="{y - 54}" width="28" height="26" fill="#4A3526"/><path d="M{x + w - 30},{y} l14,12 l-8,16" stroke="#7E5A38" stroke-width="4" fill="none"/>'
    return svg(g + '<path d="M60,420 L130,420 M190,440 L262,436" stroke="#A87A40" stroke-width="7" stroke-linecap="round"/></g>')


def factory():
    g = sky("#BFE0F2", "#F7EFE0") + '<rect y="400" width="640" height="80" fill="#8DBE62"/>'
    for x, h in ((430, 260), (510, 220)):
        g += f'<path d="M{x},400 L{x + 8},{400 - h} L{x + 42},{400 - h} L{x + 50},400 Z" fill="#B5543F"/><rect x="{x + 6}" y="{416 - h}" width="38" height="16" fill="#FFFDF6"/>' + "".join(f'<circle cx="{x + 34 + k * 26}" cy="{376 - h - k * 20}" r="{14 + k * 6}" fill="#D5DEE5" opacity=".9"/>' for k in range(3))
    g += '<path d="M60,400 L60,250 L150,200 L150,250 L240,200 L240,250 L330,200 L330,250 L420,250 L420,400 Z" fill="#C9A66B"/><path d="M60,250 L150,200 L150,250 M150,250 L240,200 L240,250 M240,250 L330,200 L330,250" stroke="#A8854E" stroke-width="7" fill="none"/>'
    return svg(g + "".join(f'<rect x="{x}" y="280" width="46" height="42" rx="4" fill="#7FB8DC" stroke="#FFFDF6" stroke-width="5"/>' for x in (84, 164, 244, 324)) + '<rect x="206" y="338" width="80" height="62" fill="#5E656C"/><path d="M206,354 L286,354 M206,370 L286,370 M206,386 L286,386" stroke="#8E959C" stroke-width="4"/><path d="M0,440 L640,440" stroke="#5E656C" stroke-width="34"/><path d="M0,440 L640,440" stroke="#FFFDF6" stroke-width="5" stroke-dasharray="28 20"/>')


M = {
    'u9_d1': d1(), 'u9_net': net(), 'u9_screen': screen(), 'u9_listen': listen(), 'u9_means': means(), 'u9_cart': cart(), 'u9_sail': sail(), 'u9_pigeon': pigeon(), 'u9_d2': d2(),
    'u9_nadwa': nadwa(), 'u9_ebook': ebook(), 'u9_ns': ns(), 'u9_factory': factory(),
}
