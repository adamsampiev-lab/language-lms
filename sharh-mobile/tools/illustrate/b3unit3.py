"""Level 3, Unit 3: pictures u3_*."""
from b3kit import *


def abroad():
    """A Muslim family arrives in a northern city with suitcases."""
    from health import CAST as C
    from travel import bag
    g = sky("#DCE6EE", "#F1F3F2") + cloud(120, 70, 0.9) + cloud(480, 60, 0.7)
    for x, h, c in ((20, 190, "#B7664F"), (118, 220, "#D9A441"), (216, 176, "#7E97A8"), (400, 210, "#A9574A"), (498, 184, "#C8B08A"), (590, 220, "#7E97A8")):
        g += f'<rect x="{x}" y="{400 - h}" width="92" height="{h}" fill="{c}"/><path d="M{x - 4},{400 - h} L{x + 46},{350 - h} L{x + 96},{400 - h} Z" fill="#5E4A44"/>' + "".join(f'<rect x="{x + 16 + 36 * i}" y="{424 - h + 46 * j}" width="22" height="28" fill="#FBF3DC"/>' for i in (0, 1) for j in (0, 1, 2))
    g += '<rect y="396" width="640" height="84" fill="#B9BDC0"/><path d="M0,440 h640" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="40 30"/>'
    return svg(g + person("man4", 220, 500, 1.0, "stand", 1, turn=1) + person("wom2", 380, 500, 0.95, "stand", -1, turn=-1) + person("girl1", 470, 510, 0.66, "stand", -1, turn=-1) + bag(104, 420, 0.8))


def west():
    """A mosque among the houses of a western city, people going in."""
    from pray import mosque_v
    g = sky("#CFE0EC", "#EEF1EE") + cloud(110, 60, 0.8)
    for x, w, h, c in ((0, 90, 250, "#8C9AA6"), (86, 70, 190, "#B7664F"), (500, 70, 200, "#C8B08A"), (566, 80, 270, "#7E8FA0")):
        g += f'<rect x="{x}" y="{400 - h}" width="{w}" height="{h}" fill="{c}"/>' + "".join(f'<rect x="{x + 12 + 28 * i}" y="{418 - h + 40 * j}" width="16" height="22" fill="#F6EBC9"/>' for i in range(w // 32) for j in range(h // 44))
    g += '<rect y="396" width="640" height="84" fill="#A9C48B"/><rect x="200" y="236" width="240" height="164" fill="#F3E7CF"/><path d="M236,236 Q240,120 320,106 Q400,120 404,236 Z" fill="#2E7D6B"/><path d="M320,106 V78" stroke="#D5A43A" stroke-width="6"/><path d="M312,64 a13,13 0 1 0 16,-4 a11,11 0 0 1 -16,4" fill="#D5A43A"/><rect x="448" y="150" width="30" height="250" fill="#F3E7CF"/><path d="M442,152 L463,96 L484,152 Z" fill="#2E7D6B"/><path d="M286,400 V322 Q320,272 354,322 V400 Z" fill="#7E4E2B"/>'
    g += "".join(f'<path d="M{x},340 v-34 q17,-26 34,0 v34 Z" fill="#8FB8C9"/>' for x in (222, 384))
    return svg(g + person("man1", 120, 505, 0.95, "talk", 1, turn=1) + person("man3", 270, 505, 0.95, "stand", -1, turn=-1) + person("man4", 530, 505, 0.95, "stand", -1, turn=-1))


M = {"u3_abroad": abroad(), "u3_west": west()}
