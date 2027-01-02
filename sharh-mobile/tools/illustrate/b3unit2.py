"""Level 3, Unit 2: pictures u2_*."""
from b3kit import *
CAST["nashi"] = dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="none", head="cap")


def dawn():
    """A teenager prays at home while the sun rises behind a mosque in the window."""
    g = '<rect width="640" height="480" fill="#EAD9C6"/><rect y="404" width="640" height="76" fill="#B89A74"/><rect x="330" y="44" width="270" height="280" rx="8" fill="#8A5A34"/><rect x="344" y="58" width="242" height="252" fill="#F7C98F"/><rect x="344" y="200" width="242" height="110" fill="#F9DDB0"/><circle cx="520" cy="236" r="34" fill="#F4A93E"/>'
    g += '<path d="M360,310 L360,236 Q420,160 480,236 L480,310 Z" fill="#7C6A8F"/><rect x="494" y="130" width="20" height="180" fill="#6A5A7E"/><path d="M490,134 L504,96 L518,134 Z" fill="#7C6A8F"/><rect x="344" y="284" width="242" height="26" fill="#8E7CA0"/><path d="M465,58 V310" stroke="#8A5A34" stroke-width="8"/>'
    g += '<path d="M60,470 L110,414 L330,414 L380,470 Z" fill="#7E2F2A"/><path d="M84,462 L122,422 L318,422 L356,462 Z" fill="none" stroke="#E8C266" stroke-width="5"/>'
    return svg(g + person("nashi", 218, 500, 1.1, "pray", 1, turn=1))


def mothers():
    """A worried mother talks with two friends."""
    g = room("living") + sofa(320, 420, 1.15)
    return svg(g + person("wom3", 322, 486, 0.92, "stand", 1) + person(SAD("wom1"), 130, 505, 1.0, "talk", 1, turn=1) + person("wom2", 514, 505, 1.0, "stand", -1, turn=-1))


M = {"u2_dawn": dawn(), "u2_mothers": mothers()}
