"""Level 3, Unit 9: pictures u9_*. The Companions are never drawn: only places and things."""
from b3kit import *


def rows():
    """Rows of worshippers seen from behind, all kinds of clothes."""
    g = '<rect width="640" height="480" fill="#F3EBD8"/><rect y="250" width="640" height="230" fill="#8C3B4E"/>'
    g += "".join(f'<path d="M{x},250 V120 Q{x + 45},60 {x + 90},120 V250 Z" fill="#E5D3AE"/>' for x in (25, 150, 275, 400, 525))
    g += '<path d="M290,250 V130 Q320,92 350,130 V250 Z" fill="#CDB382"/>'
    skin = ["#F2BE8E", "#C98F5E", "#8A5A3A", "#E0A877"]
    top = ["#FFFFFF", "#2E7D6B", "#D9C8A6", "#2F5D8A", "#8A6B45", "#F4EEE2", "#5B4E7A"]
    for r, (y, s, n) in enumerate(((300, 0.55, 9), (365, 0.72, 7), (470, 0.95, 6))):
        w = 660 / n
        for i in range(n):
            x = i * w + w / 2 - 10; k = i * 2 + r
            sk, tp = skin[(i + r * 2) % 4], top[k % 7]
            g += f'<g transform="translate({x:.0f},{y}) scale({s})"><path d="M-46,60 V-34 Q-46,-70 -14,-76 H14 Q46,-70 46,-34 V60 Z" fill="{tp}"/><path d="M-46,-20 V60 M46,-20 V60" stroke="#00000022" stroke-width="5"/><rect x="-11" y="-94" width="22" height="24" fill="{sk}"/><ellipse cx="0" cy="-114" rx="27" ry="31" fill="{sk}"/><path d="M-27,-112 Q-30,-148 0,-148 Q30,-148 27,-112 Q0,-96 -27,-112 Z" fill="{["#FFFFFF", "#3A2A20", "#F4EEE2", "#1E1A17"][(i * 3 + r) % 4]}"/><ellipse cx="-27" cy="-108" rx="5" ry="8" fill="{sk}"/><ellipse cx="27" cy="-108" rx="5" ry="8" fill="{sk}"/></g>'
        g += f'<path d="M0,{y + 62 * s:.0f} H640" stroke="{GOLD}" stroke-width="4" opacity=".7"/>'
    return svg(g)


def court():
    """An old council room: two equal cushions before one, and the scales of justice."""
    g = mudwall()
    g += "".join(f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="18" fill="{c}"/><path d="M{x + 16},{y + 20} h{w - 32}" stroke="#F0DFC2" stroke-width="4" stroke-dasharray="10 8"/>' for x, y, w, c in ((60, 420, 150, "#8C3B4E"), (430, 420, 150, "#8C3B4E")))
    g += '<path d="M320,190 V392 M268,404 H372" stroke="#8A5A34" stroke-width="14" stroke-linecap="round"/><path d="M190,214 H450" stroke="#8A5A34" stroke-width="12" stroke-linecap="round"/><circle cx="320" cy="190" r="14" fill="#E8B92E"/>'
    for x in (200, 440):
        g += f'<path d="M{x},214 L{x - 52},318 M{x},214 L{x + 52},318" stroke="#B98D5A" stroke-width="4"/><path d="M{x - 64},318 H{x + 64} Q{x + 50},366 {x},366 Q{x - 50},366 {x - 64},318 Z" fill="#E8B92E"/>'
    return svg(g)


def road():
    """The long road from Egypt: pyramids, palms and a camel."""
    g = sky("#F6E3BF", "#FBF1DC") + sun(540, 84, 0.8) + '<path d="M60,330 L170,170 L280,330 Z" fill="#D9B67C"/><path d="M170,170 L280,330 L190,330 Z" fill="#BF9658"/><path d="M230,330 L310,214 L390,330 Z" fill="#E3C48E"/><path d="M310,214 L390,330 L326,330 Z" fill="#C9A366"/>'
    g += '<path d="M0,326 Q200,300 400,330 T640,320 V480 H0 Z" fill="#E3BE82"/><path d="M0,410 Q240,372 640,404 V480 H0 Z" fill="#D2A768"/>'
    return svg(g + palm(560, 400, 1.0) + camel_at(330, 440, 0.9))


M = {"u9_rows": rows(), "u9_court": court(), "u9_road": road()}
