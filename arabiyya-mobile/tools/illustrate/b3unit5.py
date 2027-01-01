"""Level 3, Unit 5: pictures u5_*."""
from b3kit import *


def child():
    """A boy reads a picture book at a table, books beside him."""
    g = room("living") + person("teen3", 320, 490, 1.0, "stand", 1)
    g += '<rect x="90" y="392" width="460" height="22" rx="9" fill="#7E4E2B"/><path d="M130,414 V480 M510,414 V480" stroke="#5E3A1E" stroke-width="18"/>'
    g += '<path d="M214,392 L236,344 Q282,330 320,350 Q358,330 404,344 L426,392 Z" fill="#FFFDF6" stroke="#B7453C" stroke-width="6"/><path d="M320,350 V392" stroke="#D9CDB4" stroke-width="3"/><path d="M252,378 l20,-22 l20,22 Z" fill="#2E7D6B"/><circle cx="366" cy="366" r="11" fill="#F2A93B"/>'
    for i, c in enumerate(("#2F6DB5", "#F2A93B", "#2E7D6B")):
        g += f'<rect x="{446 - i * 4}" y="{374 - i * 18}" width="88" height="17" rx="3" fill="{c}"/>'
    return svg(g)


def story():
    """A mother reads a story to her daughter."""
    g = room("living") + sofa(320, 470, 1.25) + person("wom2", 232, 500, 1.0, "talk", 1, turn=1) + person("girl1", 420, 506, 0.78, "stand", -1, turn=-1)
    g += '<g transform="rotate(-6 320 410)"><rect x="262" y="376" width="116" height="74" rx="5" fill="#B7453C"/><rect x="268" y="380" width="50" height="64" fill="#FFFDF6"/><rect x="322" y="380" width="50" height="64" fill="#FFF8E6"/><path d="M276,428 l16,-24 l16,24 Z" fill="#2E7D6B"/><path d="M330,396 h34 M330,410 h34 M330,424 h22" stroke="#B9AD94" stroke-width="4"/></g>'
    return svg(g)


def library():
    """A father and his son choose books in front of the shelves."""
    return svg(shelves() + person("man2", 210, 500, 1.05, "talk", 1, turn=1) + person("teen3", 440, 506, 0.84, "stand", -1, turn=-1) + '<rect x="404" y="404" width="76" height="58" rx="5" fill="#B7453C"/><path d="M414,404 v58" stroke="#8F332C" stroke-width="4"/>')


M = {"u5_child": child(), "u5_story": story(), "u5_library": library()}
