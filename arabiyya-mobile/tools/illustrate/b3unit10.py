"""Level 3, Unit 10: pictures u10_*."""
from b3kit import *
from b3unit8 import donkey
from food import fish
from hajj import sheep
from hobby import horse


def dogd(x, y, s=1.0, f="#C98F4E", d="#9A6A34"):
    """A dog standing with its paws at (x, y), facing right, tongue out."""
    g = "".join(f'<rect x="{a}" y="-70" width="18" height="70" rx="8" fill="{c}"/>' for a, c in ((-62, d), (40, d), (-82, f), (58, f)))
    g += f'<path d="M-92,-118 Q-130,-130 -134,-170" stroke="{f}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M-98,-112 Q-96,-140 -60,-140 L50,-144 Q86,-140 84,-96 Q82,-58 50,-58 L-60,-56 Q-98,-60 -98,-112 Z" fill="{f}"/>'
    g += f'<path d="M44,-130 L66,-190 Q80,-216 110,-210 Q134,-206 140,-186 L172,-178 Q182,-166 168,-156 L128,-150 L92,-100 Z" fill="{f}"/><path d="M76,-206 Q52,-204 56,-166 Q66,-148 82,-164 Q92,-190 76,-206 Z" fill="{d}"/><circle cx="118" cy="-188" r="5" fill="#2A2320"/><circle cx="174" cy="-174" r="6" fill="#2A2320"/><path d="M146,-154 q4,22 -8,26 q-12,-2 -6,-24 Z" fill="#E0737A"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def dog():
    """A thirsty dog beside a desert well, a leather shoe full of water."""
    well = '<ellipse cx="200" cy="300" rx="116" ry="30" fill="#6E5B45"/><path d="M84,300 V410 Q84,444 200,444 Q316,444 316,410 V300 Q316,330 200,330 Q84,330 84,300 Z" fill="#B9A184"/><ellipse cx="200" cy="302" rx="90" ry="20" fill="#2F4A5E"/>'
    well += "".join(f'<path d="M{x},{y} h{w}" stroke="#8F7A60" stroke-width="5" stroke-linecap="round"/>' for x, y, w in ((100, 360, 50), (170, 372, 60), (250, 360, 46), (120, 404, 60), (206, 412, 56)))
    well += '<path d="M104,300 V150 M296,300 V150 M90,150 H310" stroke="#7E4E2B" stroke-width="13" stroke-linecap="round"/><path d="M200,150 V290" stroke="#D9C08F" stroke-width="5"/>'
    shoe = '<path d="M548,440 L552,398 Q570,388 590,398 L596,420 Q626,424 628,446 L548,448 Z" fill="#7E4E2B"/><ellipse cx="571" cy="398" rx="20" ry="7" fill="#7FB3D5"/>'
    return svg(sands() + well + dogd(430, 452, 0.95) + shoe)


def elephant(x, y, s=1.0, f="#9AA3AC", d="#7B858F"):
    g = "".join(f'<rect x="{a}" y="-90" width="38" height="90" rx="12" fill="{c}"/>' for a, c in ((-90, d), (36, d), (-120, f), (62, f)))
    g += f'<path d="M-126,-120 Q-130,-214 -20,-216 Q96,-218 104,-130 L100,-66 L-118,-62 Z" fill="{f}"/><path d="M-124,-150 Q-146,-120 -138,-90" stroke="{d}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M70,-200 Q130,-244 168,-196 Q186,-164 180,-110 Q178,-60 190,-34 Q174,-18 158,-34 Q142,-70 146,-112 Q100,-98 76,-130 Z" fill="{f}"/><path d="M70,-206 Q34,-196 42,-140 Q62,-106 96,-132 Q112,-176 96,-206 Z" fill="{d}"/><circle cx="142" cy="-172" r="5" fill="#22262B"/><path d="M142,-116 Q160,-96 186,-104" stroke="#FFF6E2" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def bird(x, y, s=1.0, c="#8A5A34"):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-8,0 Q-50,-70 -120,-62 Q-76,-34 -60,8 Z" fill="{c}"/><path d="M8,0 Q50,-70 120,-62 Q76,-34 60,8 Z" fill="{c}"/><path d="M-66,6 Q0,-22 62,6 Q20,34 0,32 Q-24,34 -66,6 Z" fill="#C99A5B"/><path d="M58,2 Q84,-12 92,6 L106,12 L90,18 Q74,24 54,14 Z" fill="#C99A5B"/><circle cx="84" cy="5" r="3" fill="#22262B"/><path d="M-60,4 L-100,20 L-58,18 Z" fill="{c}"/></g>'


def snake(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-90,0 q22,-34 46,0 t46,0 t46,0 q18,-30 30,-28" stroke="#5E8A3C" stroke-width="17" fill="none" stroke-linecap="round"/><circle cx="84" cy="-34" r="2.6" fill="#1E1A17"/><path d="M88,-30 l16,3 m-4,0 l6,5" stroke="#C8323C" stroke-width="3" fill="none"/></g>'


def cow(x, y, s=1.0):
    g = "".join(f'<rect x="{a}" y="-76" width="22" height="76" rx="7" fill="{c}"/><rect x="{a}" y="-12" width="22" height="12" rx="3" fill="#3A302A"/>' for a, c in ((-80, "#D8D2C8"), (50, "#D8D2C8"), (-104, "#F7F3EC"), (74, "#F7F3EC")))
    g += '<path d="M-110,-140 Q-110,-170 -76,-170 L80,-170 Q108,-166 106,-120 L100,-64 L-100,-62 Z" fill="#F7F3EC"/><path d="M-70,-170 Q-90,-120 -40,-116 Q-10,-130 -20,-170 Z M30,-64 Q20,-110 62,-112 Q96,-104 100,-64 Z" fill="#3A302A"/><path d="M-108,-150 Q-132,-110 -124,-70" stroke="#3A302A" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="-30" cy="-58" rx="26" ry="13" fill="#EBA9A0"/>'
    g += '<path d="M78,-168 Q92,-206 130,-202 Q166,-196 170,-150 Q166,-122 138,-122 Q104,-124 96,-144 Z" fill="#F7F3EC"/><path d="M136,-136 Q170,-144 174,-132 Q174,-112 148,-112 Q130,-116 136,-136 Z" fill="#EBA9A0"/><path d="M98,-196 Q80,-214 70,-196 Q80,-178 100,-182 Z" fill="#3A302A"/><path d="M108,-202 Q102,-226 120,-230 M134,-202 Q146,-222 138,-234" stroke="#C9B38E" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="136" cy="-170" r="5" fill="#22262B"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def cat(x, y, s=1.0, c="#E08A3C"):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M44,-10 Q86,-16 78,-70" stroke="{c}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M-40,0 Q-50,-80 0,-88 Q52,-80 50,0 Z" fill="{c}"/><path d="M-36,-84 L-40,-142 L-14,-122 H14 L40,-142 L36,-84 Q0,-54 -36,-84 Z" fill="{c}"/><circle cx="-15" cy="-98" r="5" fill="#22262B"/><circle cx="15" cy="-98" r="5" fill="#22262B"/><path d="M-5,-86 h10 l-5,6 Z" fill="#B85A5A"/><path d="M-22,-84 l-28,-6 M-22,-78 l-28,4 M22,-84 l28,-6 M22,-78 l28,4" stroke="#FFF" stroke-width="2.5"/><path d="M-22,0 V-30 M20,0 V-30" stroke="#B86A26" stroke-width="5" stroke-linecap="round"/></g>'


def hen(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-10,0 V-24 M12,0 V-24" stroke="#E08A2E" stroke-width="6"/><path d="M-62,-84 Q-50,-20 4,-20 Q52,-22 48,-74 L44,-112 Q26,-124 16,-104 Q4,-66 -28,-70 Q-50,-72 -62,-84 Z" fill="#FFFFFF" stroke="#DDD5C4" stroke-width="3"/><path d="M18,-114 q4,-16 12,-6 q8,-12 12,4 Z" fill="#C8323C"/><path d="M48,-102 l18,7 l-18,6 Z" fill="#E8A92E"/><circle cx="36" cy="-100" r="3.5" fill="#22262B"/><path d="M-30,-56 Q-10,-30 18,-50" stroke="#DDD5C4" stroke-width="4" fill="none"/></g>'


def animals():
    g = sky("#BFE0F2", "#EAF4FA") + sun(570, 66, 0.7) + '<path d="M0,300 Q200,240 420,290 T640,280 V480 H0 Z" fill="#A9C48B"/><path d="M360,480 Q380,392 500,384 Q600,380 640,350 V480 Z" fill="#6FA9CC"/>'
    return svg(g + bird(150, 100, 0.9) + elephant(290, 380, 0.95) + f'<g transform="translate(90,398) scale(.62)">{horse(0, 0, 1)}</g>' + snake(240, 446, 0.9) + f'<g transform="translate(540,440) scale(.42)">{fish(0, 0, 1)}</g>')


def farm():
    g = sky("#BFE0F2", "#EAF4FA") + cloud(150, 70, 0.8) + '<path d="M0,290 Q200,240 420,280 T640,270 V480 H0 Z" fill="#A9C48B"/><rect x="430" y="150" width="170" height="160" fill="#B8372E"/><path d="M414,156 L515,80 L616,156 Z" fill="#7A3A2E"/><path d="M480,310 V214 H550 V310 Z M480,214 L550,310 M550,214 L480,310" fill="#8C2A24" stroke="#F4EEE2" stroke-width="6"/>'
    g += "".join(f'<path d="M{x},300 V346" stroke="#F4EEE2" stroke-width="10"/>' for x in range(20, 420, 56)) + '<path d="M0,314 H410 M0,334 H410" stroke="#F4EEE2" stroke-width="8"/>'
    return svg(g + cow(180, 440, 1.0) + cat(400, 450, 0.8) + hen(520, 440, 0.95) + hen(588, 462, 0.7))


def three():
    g = '<rect width="640" height="480" fill="#F3EBD8"/>'
    for i, (c1, c2) in enumerate((("#F6E3BF", "#E3BE82"), ("#CFE6F2", "#A9C48B"), ("#F6E7D2", "#C9B38E"))):
        x = 14 + i * 208
        g += f'<rect x="{x}" y="70" width="196" height="340" rx="14" fill="{c1}"/><path d="M{x},300 H{x + 196} V396 Q{x + 196},410 {x + 182},410 H{x + 14} Q{x},410 {x},396 Z" fill="{c2}"/>'
    return svg(g + elephant(108, 340, 0.56) + f'<g transform="translate(316,340) scale(.5)">{horse(0, 0, 1)}</g>' + camel_at(528, 344, 0.42))


def load():
    g = sky("#F6E3BF", "#FBF1DC") + '<rect x="0" y="120" width="220" height="240" fill="#D9B98A"/><rect x="420" y="90" width="220" height="270" fill="#CFA873"/>' + "".join(f'<path d="M{x},{y} v46 h36 v-46 q-18,-20 -36,0 Z" fill="#8A5A34"/>' for x, y in ((50, 180), (140, 180), (460, 160), (560, 160))) + '<rect y="356" width="640" height="124" fill="#D9C08F"/>'
    g += donkey(330, 452, 1.0)
    for x, y, c in ((262, 236, "#B98D5A"), (342, 232, "#A77B49"), (300, 172, "#C99B62"), (352, 124, "#B98D5A"), (270, 110, "#8C3B4E")):
        g += f'<path d="M{x - 48},{y + 56} Q{x - 62},{y + 6} {x - 24},{y} L{x - 14},{y - 14} H{x + 14} L{x + 24},{y} Q{x + 62},{y + 6} {x + 48},{y + 56} Z" fill="{c}"/><path d="M{x - 22},{y} H{x + 22}" stroke="#5E3A1E" stroke-width="5"/>'
    return svg(g + '<path d="M470,262 q6,16 -2,20 q-10,-2 -4,-18 Z" fill="#6FB5DD"/>')


M = {"u10_dog": dog(), "u10_animals": animals(), "u10_farm": farm(), "u10_three": three(), "u10_load": load()}
