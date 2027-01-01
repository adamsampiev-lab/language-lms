"""Level 3, Unit 15: pictures u15_*."""
from b3kit import *


def father():
    """A father advises his grown daughter at home."""
    return svg(room() + person("old1", 190, 500, 1.0, "talk", 1, turn=1) + person("wom1", 450, 500, 0.96, "stand", -1, turn=-1))


def letter():
    """A father writes to his son far away."""
    g = '<rect width="640" height="480" fill="#F3EBD8"/><rect y="300" width="640" height="180" fill="#B98A57"/><path d="M0,300 H640" stroke="#9A6E40" stroke-width="6"/>'
    g += '<g transform="rotate(-5 240 300)"><rect x="110" y="170" width="260" height="240" rx="6" fill="#FFFDF6" stroke="#E0D6BE" stroke-width="3"/>' + "".join(f'<path d="M{340 - w},{y} H340" stroke="#7F8894" stroke-width="5" stroke-linecap="round"/>' for w, y in ((120, 206), (200, 236), (190, 262), (200, 288), (170, 314), (196, 340), (90, 372))) + '</g>'
    g += '<g transform="rotate(8 490 340)"><rect x="390" y="270" width="200" height="130" rx="6" fill="#F7E3B5" stroke="#D2B273" stroke-width="3"/><path d="M390,274 L490,346 L590,274" fill="none" stroke="#D2B273" stroke-width="4"/><rect x="536" y="346" width="40" height="42" fill="#2E7D6B"/><path d="M544,378 l12,-20 l12,20 Z" fill="#F7F4EA"/></g>'
    g += '<g transform="rotate(38 330 392)"><rect x="322" y="290" width="16" height="130" rx="6" fill="#1F4E79"/><path d="M322,420 L330,446 L338,420 Z" fill="#D9B25A"/></g>'
    g += '<g transform="translate(470,110) rotate(-12)"><path d="M-90,0 Q-80,-16 -40,-16 H60 Q96,-12 104,0 Q96,12 60,14 H-60 Q-86,12 -90,0 Z" fill="#FFFFFF" stroke="#B9C7D2" stroke-width="3"/><path d="M0,4 L-46,62 H-20 L50,4 Z M-84,-4 L-104,-44 H-82 L-50,-10 Z" fill="#2E6DB4"/></g>'
    return svg(g + '<path d="M60,140 Q180,60 340,130" stroke="#C9B58A" stroke-width="5" stroke-dasharray="4 16" fill="none" stroke-linecap="round"/>')


def city():
    """The son, a student, in a European city."""
    g = sky() + cloud(470, 70, 0.9)
    g += '<rect x="280" y="120" width="70" height="260" fill="#C9A36B"/><path d="M272,122 L315,40 L358,122 Z" fill="#5A6B7A"/><circle cx="315" cy="166" r="24" fill="#FFFDF6" stroke="#5A4630" stroke-width="5"/><path d="M315,166 V150 M315,166 L327,172" stroke="#3A2A1A" stroke-width="4" stroke-linecap="round"/>'
    for x, w, h, c, r in ((20, 110, 170, "#E0B48A", "#9A4E3A"), (130, 130, 210, "#EAD7B0", "#7A4A3A"), (370, 120, 190, "#D9C2C0", "#8A4A3A"), (490, 140, 220, "#E8CFA0", "#6E4A3A")):
        g += f'<rect x="{x}" y="{380 - h}" width="{w}" height="{h}" fill="{c}"/><path d="M{x - 8},{382 - h} L{x + w / 2},{330 - h} L{x + w + 8},{382 - h} Z" fill="{r}"/>' + "".join(f'<rect x="{x + 18 + a * (w - 62)}" y="{400 - h + 50 * b}" width="26" height="32" fill="#8FB4CC"/>' for a in (0, 1) for b in range(3))
    g += '<rect y="378" width="640" height="102" fill="#B9B4A8"/>'
    return svg(g + person("teen2", 200, 500, 0.98, "stand", 1) + person("man3", 440, 500, 0.98, "talk", -1, turn=-1))


M = {"u15_father": father(), "u15_letter": letter(), "u15_city": city()}
