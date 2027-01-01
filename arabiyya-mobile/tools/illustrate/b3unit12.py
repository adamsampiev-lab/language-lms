"""Level 3, Unit 12: pictures u12_*."""
from b3kit import *


def calm():
    """Parents talk quietly while the child plays in the next room."""
    g = room()
    g += '<rect x="404" y="0" width="16" height="480" fill="#C9AE86"/><rect x="420" y="0" width="220" height="480" fill="#DCEBF2"/><rect x="420" y="372" width="220" height="108" fill="#C79E6E"/><ellipse cx="536" cy="446" rx="90" ry="22" fill="#E9B7A0"/>'
    g += '<rect x="452" y="70" width="150" height="96" rx="8" fill="#FFFFFF"/><circle cx="496" cy="112" r="20" fill="#F4C63A"/><path d="M460,160 L520,112 L596,160 Z" fill="#7FB069"/>'
    g += person("girl1", 510, 500, 0.62, "stand", 1) + '<rect x="556" y="424" width="26" height="26" fill="#C0392B"/><rect x="584" y="424" width="26" height="26" fill="#2E6DB4"/><rect x="570" y="398" width="26" height="26" fill="#F4C63A"/>'
    return svg(g + person("man1", 110, 500, 0.92, "talk", 1, turn=1) + person("wom1", 290, 500, 0.9, "stand", -1, turn=-1))


def family():
    """Three generations together."""
    g = park()
    return svg(g + person("old1", 84, 500, 0.86, "stand", 1) + person("old_w", 196, 500, 0.82, "stand", -1) + person("man3", 320, 500, 0.9, "stand", 1) + person("wom2", 436, 500, 0.86, "stand", -1) + person("teen1", 520, 500, 0.72, "stand", -1) + person("girl1", 594, 500, 0.62, "stand", -1))


def table_():
    """Parents and their son talk a matter over at the table."""
    g = room()
    top = '<rect x="120" y="372" width="400" height="22" rx="8" fill="#8A5A34"/><path d="M160,394 V480 M480,394 V480" stroke="#6E4526" stroke-width="16"/><rect x="220" y="350" width="34" height="24" rx="6" fill="#FFFFFF"/><rect x="390" y="350" width="34" height="24" rx="6" fill="#FFFFFF"/><path d="M290,372 l16,-14 h44 l10,14 Z" fill="#F4F1E6"/>'
    return svg(g + person("man2", 160, 500, 0.92, "talk", 1, turn=1) + person("teen2", 320, 500, 0.84, "stand", 1) + person("wom3", 480, 500, 0.9, "stand", -1, turn=-1) + top)


M = {"u12_calm": calm(), "u12_family": family(), "u12_table": table_()}
