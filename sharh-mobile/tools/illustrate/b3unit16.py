"""Level 3, Unit 16: pictures u16_*."""
from b3kit import *


def babyface(x, y, s, cry=False):
    """A wrapped baby with a simple face."""
    m = '<path d="M-10,22 Q0,12 10,22" fill="none" stroke="#9A4A3A" stroke-width="4" stroke-linecap="round"/><path d="M-26,8 q-3,8 0,12 M26,8 q3,8 0,12" stroke="#7FB4DC" stroke-width="5" stroke-linecap="round" fill="none"/>' if cry else '<path d="M-9,18 Q0,27 9,18" fill="none" stroke="#9A4A3A" stroke-width="4" stroke-linecap="round"/>'
    e = '<path d="M-21,0 q6,-7 12,0 M9,0 q6,-7 12,0" fill="none" stroke="#3A2A1A" stroke-width="4" stroke-linecap="round"/>' if cry else '<circle cx="-14" cy="0" r="4.5" fill="#3A2A1A"/><circle cx="14" cy="0" r="4.5" fill="#3A2A1A"/>'
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-62,40 Q-68,96 0,104 Q68,96 62,40 Q40,-4 0,40 Q-40,-4 -62,40 Z" fill="#8CC6A0"/><circle r="46" fill="#F6CFA8"/><path d="M-46,-4 Q-44,-52 0,-52 Q44,-52 46,-4 Q24,-30 0,-28 Q-24,-30 -46,-4 Z" fill="#A9D8BA"/><path d="M-10,-28 q8,10 18,2" fill="none" stroke="#5A3A24" stroke-width="5" stroke-linecap="round"/>{e}{m}<circle cx="-27" cy="12" r="6" fill="#F0A890" opacity=".6"/><circle cx="27" cy="12" r="6" fill="#F0A890" opacity=".6"/></g>'


def baby():
    """The newborn in the nursery."""
    g = '<rect width="640" height="480" fill="#E6F0F3"/><rect y="390" width="640" height="90" fill="#C9D8DC"/>'
    g += '<rect x="236" y="40" width="168" height="110" rx="8" fill="#FFFFFF" stroke="#B9CDD4" stroke-width="6"/><path d="M320,46 V144 M242,95 H398" stroke="#B9CDD4" stroke-width="5"/>'
    for x, c in ((20, 1), (460, 1)):
        g += f'<rect x="{x}" y="250" width="160" height="110" rx="14" fill="#F7FBFC" stroke="#9FBAC4" stroke-width="5"/>' + babyface(x + 80, 282, 0.52, True) + f'<rect x="{x}" y="318" width="160" height="42" rx="10" fill="#FFFFFF" stroke="#9FBAC4" stroke-width="5"/><path d="M{x + 30},360 V440 M{x + 130},360 V440" stroke="#9FBAC4" stroke-width="8"/>'
    g += '<rect x="196" y="190" width="248" height="190" rx="20" fill="#F7FBFC" stroke="#8FAEBA" stroke-width="6"/>' + babyface(320, 262, 0.92) + '<rect x="196" y="316" width="248" height="70" rx="14" fill="#FFFFFF" stroke="#8FAEBA" stroke-width="6"/><path d="M236,386 V466 M404,386 V466" stroke="#8FAEBA" stroke-width="10"/><circle cx="236" cy="468" r="9" fill="#5E7C88"/><circle cx="404" cy="468" r="9" fill="#5E7C88"/>'
    return svg(g)


def childhood():
    """Toys of childhood: ball, blocks, rattle, teddy-free."""
    g = room() + '<ellipse cx="320" cy="430" rx="280" ry="36" fill="#EAD9BD"/>'
    for x, y, c, t in ((210, 350, "#E2A23B", "أ"), (284, 350, "#3E8E7E", "ب"), (247, 276, "#C9543F", "ت")):
        g += f'<rect x="{x}" y="{y}" width="72" height="72" rx="10" fill="{c}"/><rect x="{x + 9}" y="{y + 9}" width="54" height="54" rx="6" fill="#FFF8EA"/><text x="{x + 36}" y="{y + 50}" font-size="40" font-weight="700" text-anchor="middle" fill="{c}" font-family="Noto Naskh Arabic, serif">{t}</text>'
    g += '<circle cx="450" cy="372" r="52" fill="#2E6DB4"/><path d="M400,360 Q450,330 500,360 M402,392 Q450,420 498,392" stroke="#FFFFFF" stroke-width="10" fill="none"/>'
    g += '<g transform="translate(130,386) rotate(-28)"><rect x="-6" y="0" width="12" height="62" rx="6" fill="#B98A57"/><circle r="30" fill="#E8B4C0"/><circle r="12" fill="#FFF8EA"/></g>'
    return svg(g)


def teach():
    """A mother reads with her daughter."""
    g = room() + person("wom2", 200, 500, 0.98, "talk", 1, turn=1) + person("girl1", 440, 520, 0.86, "stand", -1, turn=-1)
    return svg(g)


def family():
    """A family in the park."""
    return svg(park() + person("man2", 120, 500, 0.8, "stand", 1) + person("wom3", 520, 500, 0.8, "stand", -1) + person("teen1", 270, 520, 0.66, "stand", 1) + person("girl1", 394, 530, 0.62, "stand", -1))


M = {"u16_baby": baby(), "u16_childhood": childhood(), "u16_teach": teach(), "u16_family": family()}
