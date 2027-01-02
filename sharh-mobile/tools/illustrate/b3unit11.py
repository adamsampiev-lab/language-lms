"""Level 3, Unit 11: pictures u11_*."""
from b3kit import *
from b3unit8 import donkey


def palace():
    """Sinimmar shows the king the palace he has built."""
    g = sky("#F6E3BF", "#FBF1DC") + sun(70, 70, 0.6)
    g += '<rect x="150" y="170" width="340" height="200" fill="#E3C48E"/><path d="M150,170 v-18 h24 v12 h24 v-12 h24 v12 h24 v-12 h24 v12 h24 v-12 h24 v12 h24 v-12 h24 v12 h24 v-12 h24 v12 h24 v-12 h28 v18 Z" fill="#CFA873"/>'
    for x in (110, 470):
        g += f'<rect x="{x}" y="110" width="60" height="260" fill="#D9B67C"/><path d="M{x - 8},112 Q{x + 30},30 {x + 68},112 Z" fill="#2E7D6B"/><path d="M{x + 30},64 V40" stroke="#E8B92E" stroke-width="5"/><path d="M{x + 18},200 v-26 q12,-16 24,0 v26 Z" fill="#7E5A3A"/>'
    g += '<path d="M268,152 Q320,40 372,152 Z" fill="#2E7D6B"/><path d="M320,84 V58" stroke="#E8B92E" stroke-width="5"/><path d="M282,370 V270 Q320,214 358,270 V370 Z" fill="#7E5A3A"/>' + "".join(f'<path d="M{x},250 v-34 q15,-20 30,0 v34 Z" fill="#7E5A3A"/>' for x in (190, 236, 376, 422))
    return svg(g + '<rect y="368" width="640" height="112" fill="#D9C08F"/>' + person("arab1", 118, 520, 0.82, "point", 1, turn=1) + person("king", 530, 520, 0.86, "stand", -1, turn=-1))


def shoes():
    """One shoe near, another far along the desert road, and a camel waiting."""
    g = sands() + '<path d="M250,480 Q300,390 410,330 L440,332 Q400,400 420,480 Z" fill="#F4E4C0"/>'
    def shoe(x, y, s):
        return f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="6" cy="4" rx="86" ry="10" fill="#B98D5A"/><path d="M-70,0 L-66,-74 Q-40,-90 -12,-74 L-6,-40 Q56,-34 78,-4 L76,4 H-70 Z" fill="#7E4E2B"/><path d="M-66,-74 Q-40,-90 -12,-74 L-14,-62 Q-40,-76 -65,-62 Z" fill="#5E3A1E"/><path d="M-4,-36 l10,-8 M12,-32 l10,-8 M28,-27 l8,-8" stroke="#E8C99A" stroke-width="5" stroke-linecap="round"/></g>'
    return svg(g + camel_at(160, 372, 0.62) + shoe(446, 344, 0.34) + shoe(330, 452, 0.95))


def hunt():
    """A hare, a gazelle and a wild ass in the desert."""
    g = sands() + '<path d="M40,400 q6,-40 14,0 M54,402 q16,-34 20,0 M600,420 q6,-40 14,0" stroke="#8A9A4E" stroke-width="6" fill="none"/>'
    hare = '<g transform="translate(110,440) scale(.9)"><path d="M-40,0 Q-64,-60 -10,-64 Q20,-66 24,-40 L30,0 Z" fill="#B3926B"/><circle cx="-46" cy="-16" r="11" fill="#F4EEE2"/><path d="M14,-44 Q16,-88 46,-86 Q70,-80 66,-58 Q52,-40 24,-40 Z" fill="#B3926B"/><path d="M36,-84 Q18,-140 32,-142 Q48,-130 48,-84 Z M48,-84 Q50,-138 64,-134 Q72,-116 58,-80 Z" fill="#9A7A54"/><circle cx="54" cy="-68" r="4" fill="#22262B"/></g>'
    f, d = "#C98F4E", "#A26F38"
    gaz = f'<g transform="translate(280,400)"><path d="M-62,-70 L-70,0 M-44,-66 L-40,0 M46,-66 L40,0 M62,-70 L72,0" stroke="{d}" stroke-width="10" stroke-linecap="round"/><path d="M-76,-98 Q-70,-118 -40,-116 L50,-118 Q78,-112 74,-84 Q66,-58 30,-60 L-44,-58 Q-78,-64 -76,-98 Z" fill="{f}"/><path d="M-56,-62 Q0,-46 50,-62 Q0,-76 -56,-62 Z" fill="#FFF6E2"/><path d="M50,-108 L74,-176 Q90,-196 112,-184 L132,-172 Q128,-160 108,-160 L82,-84 Z" fill="{f}"/><path d="M84,-184 Q70,-224 88,-250 M98,-186 Q92,-226 110,-248" stroke="#3A302A" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M78,-178 l-22,-8 l16,18 Z" fill="{d}"/><circle cx="104" cy="-176" r="4" fill="#22262B"/></g>'
    return svg(g + hare + gaz + donkey(496, 430, 0.78, f="#C9B38E", d="#A68C63"))


def old():
    """An old chief speaks to his people in a tent."""
    return svg(sands() + tent(430, 390, 1.5) + person("old1", 190, 510, 1.0, "talk", 1, turn=1) + person("arab2", 420, 500, 0.9, "stand", -1, turn=-1) + person("man2", 546, 500, 0.9, "stand", -1, turn=-1))


M = {"u11_palace": palace(), "u11_shoes": shoes(), "u11_hunt": hunt(), "u11_old": old()}
