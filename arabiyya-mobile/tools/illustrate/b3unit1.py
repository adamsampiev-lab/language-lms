"""Level 3, Unit 1: pictures u1_*."""
from b3kit import *


def mushaf():
    """A closed Quran, green and gold, on a stack of parchment."""
    g = '<rect width="640" height="480" fill="#F3EBD8"/><circle cx="320" cy="220" r="200" fill="#FFF9EA"/><rect y="404" width="640" height="76" fill="#B8873A"/>'
    g += '<path d="M150,404 L176,372 L470,372 L494,404 Z" fill="#E9D7A8"/><path d="M168,388 h310" stroke="#D3BB80" stroke-width="5"/>'
    g += '<g><rect x="204" y="84" width="248" height="290" rx="12" fill="#FFF6DD"/><path d="M212,96 h230 M212,362 h230" stroke="#E2CF9C" stroke-width="4"/><rect x="190" y="76" width="246" height="290" rx="14" fill="#1F5B4C"/><rect x="190" y="76" width="30" height="290" rx="12" fill="#17463A"/>'
    g += f'<rect x="234" y="92" width="186" height="258" rx="8" fill="none" stroke="{GOLD}" stroke-width="6"/><rect x="246" y="104" width="162" height="234" rx="6" fill="none" stroke="{GOLD}" stroke-width="2.5"/>'
    g += "".join(f'<path d="M0,-58 Q14,-20 0,0 Q-14,-20 0,-58 Z" fill="{GOLD}" transform="translate(327,221) rotate({a})"/>' for a in range(0, 360, 45)) + f'<circle cx="327" cy="221" r="70" fill="none" stroke="{GOLD}" stroke-width="5"/><circle cx="327" cy="221" r="14" fill="#7E2F2A"/></g>'
    return svg(g + sparkle(120, 130, 16) + sparkle(530, 150, 20) + sparkle(540, 300, 12))


def scribe():
    """A scribe with a reed pen writes on a parchment, old times."""
    g = mudwall() + person("arab1", 320, 480, 1.1, "stand", 1, turn=1)
    g += '<rect x="90" y="394" width="460" height="22" rx="8" fill="#7E4E2B"/><rect x="120" y="416" width="22" height="64" fill="#5E3A1E"/><rect x="498" y="416" width="22" height="64" fill="#5E3A1E"/>'
    g += '<path d="M236,394 L256,352 L420,352 L440,394 Z" fill="#F7E8C0"/>' + words(286, 364, 110, 2, "#6A5638", 13)
    g += '<path d="M160,394 L164,360 L196,360 L200,394 Z" fill="#2B3A55"/><path d="M182,362 L206,300" stroke="#C9A35A" stroke-width="7" stroke-linecap="round"/>'
    return svg(g)


M = {"u1_mushaf": mushaf(), "u1_scribe": scribe()}
