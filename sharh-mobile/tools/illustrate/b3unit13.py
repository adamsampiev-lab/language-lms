"""Level 3, Unit 13: pictures u13_*."""
from b3kit import *


def son():
    """A father advises his grown son in the garden."""
    return svg(park() + person("old1", 190, 500, 1.0, "talk", 1, turn=1) + person("teen2", 450, 500, 0.92, "stand", -1, turn=-1))


def ark():
    """The ark on waves like mountains (no people are shown)."""
    g = sky("#8FA3B5", "#C6D3DC") + cloud(120, 70, 1.3) + cloud(480, 60, 1.5)
    g += "".join(f'<path d="M{x},{y} l-8,26" stroke="#E8F1F7" stroke-width="3" stroke-linecap="round"/>' for x, y in ((60, 130), (130, 170), (220, 110), (300, 150), (390, 120), (470, 160), (560, 130), (610, 190), (30, 210), (180, 220), (520, 220)))
    g += '<path d="M480,330 L570,170 L640,260 V360 H480 Z" fill="#6B6F78"/><path d="M570,170 L548,210 L572,204 L590,214 L596,200 Z" fill="#F2F5F7"/>'
    g += '<path d="M0,330 Q60,270 120,324 Q190,260 260,322 Q330,262 400,322 Q470,268 540,326 Q600,286 640,322 V480 H0 Z" fill="#3E7196"/>'
    g += '<path d="M150,300 H470 Q462,392 400,398 H226 Q162,392 150,300 Z" fill="#8A5A34"/><path d="M156,326 H464 M166,354 H454" stroke="#6E4526" stroke-width="5"/><rect x="214" y="234" width="196" height="68" fill="#B27B46"/><path d="M194,238 L312,184 L430,238 Z" fill="#6E4526"/>' + "".join(f'<rect x="{x}" y="254" width="26" height="26" rx="3" fill="#3A2616"/>' for x in (236, 299, 362))
    return svg(g + '<path d="M0,392 Q70,336 140,388 Q220,334 300,388 Q380,334 460,390 Q540,344 640,384 V480 H0 Z" fill="#2F5D80"/><path d="M40,420 q30,-18 60,0 M250,430 q30,-18 60,0 M470,424 q30,-18 60,0" stroke="#A9C8DC" stroke-width="5" fill="none" stroke-linecap="round"/>')


def visit():
    """The son's friends visit, the father greets them."""
    return svg(room() + person("man1", 130, 500, 0.96, "talk", 1, turn=1) + person("teen1", 320, 500, 0.84, "stand", -1) + person("teen2", 436, 500, 0.84, "stand", -1) + person("teen3", 552, 500, 0.84, "stand", -1))


def ball():
    """A father and his sons outdoors with a football."""
    g = park()
    b = '<g transform="translate(330,424)"><circle r="34" fill="#FFFFFF" stroke="#3A4048" stroke-width="3"/><path d="M0,-13 L12,-4 L8,11 H-8 L-12,-4 Z" fill="#2B2F36"/><path d="M0,-13 V-33 M12,-4 L31,-11 M8,11 L20,27 M-8,11 L-20,27 M-12,-4 L-31,-11" stroke="#2B2F36" stroke-width="3"/></g>'
    return svg(g + person("man3", 130, 500, 0.96, "talk", 1, turn=1) + person("teen1", 480, 500, 0.86, "stand", -1, turn=-1) + person("teen3", 584, 500, 0.8, "stand", -1, turn=-1) + b)


M = {"u13_son": son(), "u13_ark": ark(), "u13_visit": visit(), "u13_ball": ball()}
