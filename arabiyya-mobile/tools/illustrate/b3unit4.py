"""Level 3, Unit 4: pictures u4_*."""
from b3kit import *


def books():
    """A row of old books with gold spines, one of them open."""
    g = '<rect width="640" height="480" fill="#EADFC8"/><rect y="40" width="640" height="16" fill="#8A5A34"/><rect y="250" width="640" height="18" fill="#8A5A34"/><rect y="404" width="640" height="76" fill="#A06A3E"/>'
    for i, c in enumerate(("#1F5B4C", "#7E2F2A", "#22395E", "#5E3F25", "#1F5B4C", "#7E2F2A", "#22395E", "#2E7D6B")):
        x = 60 + i * 66
        g += f'<rect x="{x}" y="{72 + i % 3 * 8}" width="56" height="{178 - i % 3 * 8}" rx="6" fill="{c}"/><path d="M{x + 6},{104} h44 M{x + 6},{218} h44" stroke="{GOLD}" stroke-width="5"/><path d="M{x + 28},{132} l14,22 l-14,22 l-14,-22 Z" fill="none" stroke="{GOLD}" stroke-width="4"/>'
    g += '<path d="M120,404 Q216,330 320,378 Q424,330 520,404 Z" fill="#7E4E2B"/><path d="M134,394 Q222,318 320,368 L320,392 Q222,350 134,404 Z" fill="#FFFDF6"/><path d="M506,394 Q418,318 320,368 L320,392 Q418,350 506,404 Z" fill="#FFF8E6"/>'
    return svg(g)


def scholar():
    """An old scholar teaches a student from a manuscript."""
    g = mudwall() + person("old2", 170, 490, 1.05, "talk", 1, turn=1) + person("teen2", 478, 496, 0.98, "stand", -1, turn=-1)
    g += '<rect x="196" y="392" width="248" height="18" rx="8" fill="#7E4E2B"/><path d="M220,410 L244,480 M420,410 L396,480" stroke="#5E3A1E" stroke-width="14"/><path d="M242,392 L258,356 L382,356 L398,392 Z" fill="#F7E8C0"/>' + words(284, 367, 72, 2, "#6A5638", 11)
    return svg(g)


M = {"u4_books": books(), "u4_scholar": scholar()}
