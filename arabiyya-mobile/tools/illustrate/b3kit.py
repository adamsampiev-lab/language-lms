"""Shared people and backgrounds for the pictures of Levels 3 and 4 (b3unitN.py, b4unitN.py)."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, card, person, room, sky, sparkle, svg  # noqa: F401
from home import palm, sofa  # noqa: F401
from holiday import sack  # noqa: F401
from study import classroom, college, shelves  # noqa: F401
from weather import cloud, dunes, leafy_tree, sun  # noqa: F401
from b2unit1 import LONG  # noqa: F401
from b2unit3 import SAD  # noqa: F401
from b2unit5 import camel_at, sheet, words  # noqa: F401
from b2unit7 import table, tent  # noqa: F401
from b2unit9 import globe  # noqa: F401
from b2unit11 import book  # noqa: F401

CAST.update({
    "man1": dict(g="m", skin="m", top="thobe", cloth="#2E7D6B", hair="black", beard="full", head="cap"),
    "man2": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="full"),
    "man3": dict(g="m", skin="l", top="shirt", cloth="#2F5D8A", hair="brown", beard="short"),
    "man4": dict(g="m", skin="d", top="thobe", cloth="#D9C8A6", hair="black", beard="short", head="cap"),
    "man5": dict(g="m", skin="m", top="shirt", cloth="#8C3B4E", hair="black", beard="short"),
    "old1": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", hair="grey", beard="grey", head="cap"),
    "old2": dict(g="m", skin="l", top="thobe", cloth="#8A6B45", hair="grey", beard="grey", head="cap"),
    "teen1": dict(g="m", skin="m", top="shirt", cloth="#C9783B", hair="black", beard="none"),
    "teen2": dict(g="m", skin="l", top="shirt", cloth="#2F7F8A", hair="brown", beard="none"),
    "teen3": dict(g="m", skin="d", top="shirt", cloth="#5B4E7A", hair="black", beard="none"),
    "wom1": dict(g="f", skin="m", top="dress", cloth="#8C3B4E", hijab="#F0DFC2"),
    "wom2": dict(g="f", skin="l", top="dress", cloth="#3F6E5B", hijab="#EFE3CB"),
    "wom3": dict(g="f", skin="t", top="dress", cloth="#5B4E7A", hijab="#E6DCEF"),
    "old_w": dict(g="f", skin="l", top="dress", cloth="#4A5568", hijab="#D8CFC0"),
    "girl1": dict(g="f", skin="m", top="dress", cloth="#E7A93A", hijab="#FFF3DC"),
    "arab1": dict(g="m", skin="t", top="thobe", cloth="#8A6B45", hair="black", beard="full", head="cap"),
    "arab2": dict(g="m", skin="d", top="thobe", cloth="#B9855A", hair="black", beard="short", head="cap"),
    "king": dict(g="m", skin="m", top="thobe", cloth="#7B2D3B", head="ghutra", ghutra="white", beard="full"),
    "doc": dict(g="m", skin="l", top="coat", cloth="#7FB3D5", hair="brown", beard="short"),
    "boss": dict(g="m", skin="m", top="jacket", cloth="#2B3A55", hair="black", beard="short"),
})


def two(bg, a, b, pa="talk", pb="stand", s=1.0, base=500, front=""):
    """Two people facing each other; the first one speaks."""
    return svg(bg + person(a, 156, base, s, pa, 1, turn=1) + person(b, 486, base, s, pb, -1, turn=-1) + front)


def one(bg, a, pose="stand", x=320, s=1.06, base=510, front="", face=1, turn=0):
    return svg(bg + person(a, x, base, s, pose, face, turn=turn) + front)


def sands(c1="#F2DDB4", c2="#E3BE82"):
    """An open desert, old times."""
    return sky("#F6E3BF", "#FBF1DC") + sun(540, 84, 0.7) + f'<path d="M0,330 Q160,280 330,324 Q500,364 640,310 L640,480 L0,480 Z" fill="{c1}"/><path d="M0,392 Q200,350 380,386 Q520,412 640,380 L640,480 L0,480 Z" fill="{c2}"/>'


def park():
    return sky("#CFE6F2", "#F3EBD8") + cloud(470, 74, 0.8) + cloud(150, 60, 0.6) + '<rect y="370" width="640" height="110" fill="#A9C48B"/>' + leafy_tree(596, 400, 1.0) + leafy_tree(44, 396, 0.9)


def night():
    return '<rect width="640" height="480" fill="#22304E"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF3CF"/>' for x, y, r in ((70, 60, 3), (160, 120, 2), (250, 50, 3), (390, 90, 2), (600, 160, 3), (40, 200, 2), (330, 150, 2))) + '<path d="M540,60 A46,46 0 1 0 576,130 A36,36 0 1 1 540,60 Z" fill="#F4D98A"/>'


def mudwall():
    """A room with clay walls and an arch, old times."""
    return '<rect width="640" height="480" fill="#E5CBA0"/><rect y="400" width="640" height="80" fill="#B98D5A"/><path d="M230,400 L230,180 Q320,80 410,180 L410,400 Z" fill="#CFE6F2"/><path d="M230,330 Q320,300 410,336 L410,400 L230,400 Z" fill="#E9CF9C"/><path d="M230,400 L230,180 Q320,80 410,180 L410,400" fill="none" stroke="#B98D5A" stroke-width="14"/>' + "".join(f'<path d="M{x},{y} h46" stroke="#D3B27E" stroke-width="6" stroke-linecap="round"/>' for x, y in ((40, 90), (110, 150), (60, 260), (480, 110), (550, 190), (470, 280), (130, 330)))
