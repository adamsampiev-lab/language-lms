"""Level 4, Unit 6: pictures u6_*."""
from b3kit import *


def jobs():
    """A doctor, a builder and a baker."""
    CAST["builder"] = dict(g="m", skin="t", top="shirt", cloth="#E0792C", hair="black", beard="short")
    CAST["baker"] = dict(g="m", skin="m", top="shirt", cloth="#F4F1EA", hair="black", beard="none")
    helmet = '<path d="M268,196 Q270,140 322,138 Q374,140 376,196 Z" fill="#F4C02E"/><rect x="256" y="190" width="132" height="14" rx="7" fill="#DFA91E"/><path d="M314,140 h16 v52 h-16 Z" fill="#DFA91E"/>'
    hat = '<path d="M480,206 v-30 q-22,-6 -18,-30 q6,-24 32,-20 q18,-20 40,-2 q28,-4 30,22 q2,22 -18,30 v30 Z" fill="#FFFFFF" stroke="#D8D2C4" stroke-width="3"/>'
    return svg(sky("#CFE6F2", "#F3EBD8") + '<rect y="380" width="640" height="100" fill="#C9B58C"/>' + person("doc", 118, 500, .84, "stand", 1) + person("builder", 322, 516, .9, "stand", 1) + f'<g transform="translate(12,66)">{helmet}</g>' + person("baker", 516, 500, .84, "stand", -1) + f'<g transform="translate(-2,70)">{hat}</g>')


def way():
    """A young man at a fork of roads with signs of professions."""
    g = sky("#CFE6F2", "#F3EBD8") + cloud(120, 70, 0.7) + cloud(500, 60, 0.6) + '<path d="M0,300 Q320,240 640,300 V480 H0 Z" fill="#A9C48B"/><path d="M240,480 L300,360 L110,272 L160,262 L320,330 L480,262 L530,272 L340,360 L400,480 Z" fill="#E3CFA2"/><rect x="311" y="120" width="18" height="230" fill="#7E4E2B"/>'
    g += '<path d="M310,140 H170 L140,168 L170,196 H310 Z" fill="#2E6B57"/><path d="M330,140 H470 L500,168 L470,196 H330 Z" fill="#2F5D8A"/><path d="M310,214 H196 L168,240 L196,266 H310 Z" fill="#8C3B4E"/>'
    g += '<path d="M222,150 h14 v11 h11 v14 h-11 v11 h-14 v-11 h-11 v-14 h11 Z" fill="#FFF"/><path d="M380,184 l34,-34 l8,8 l-34,34 Z M408,146 l14,-10 l14,14 l-10,14 Z" fill="#FFF"/><path d="M214,232 q16,-8 28,2 q12,-10 28,-2 v20 q-16,-8 -28,2 q-12,-10 -28,-2 Z" fill="#FFF"/>'
    return svg(g + leafy_tree(44, 330, .6) + leafy_tree(598, 330, .6))


def screen():
    """Screens on one side and a book on the other, as on scales."""
    g = '<rect width="640" height="480" fill="#EFE6D2"/><rect y="400" width="640" height="80" fill="#C9A878"/><path d="M320,400 V110" stroke="#7E4E2B" stroke-width="16"/><path d="M250,404 h140 v16 h-140 Z" fill="#7E4E2B"/><path d="M130,170 L510,120" stroke="#7E4E2B" stroke-width="12" stroke-linecap="round"/><circle cx="320" cy="140" r="16" fill="#D4A437"/>'
    g += '<path d="M130,170 L70,300 M130,170 L190,300 M510,120 L450,250 M510,120 L570,250" stroke="#8A7350" stroke-width="4"/><path d="M50,300 H210 Q190,340 130,340 Q70,340 50,300 Z" fill="#D4A437"/><path d="M430,250 H590 Q570,290 510,290 Q450,290 430,250 Z" fill="#D4A437"/>'
    g += '<path d="M130,294 Q100,272 66,282 V220 Q100,210 130,232 Q160,210 194,220 V282 Q160,272 130,294 Z" fill="#8C3B4E"/><path d="M130,284 Q102,264 74,272 V212 Q102,204 130,224 Z M130,284 Q158,264 186,272 V212 Q158,204 130,224 Z" fill="#FFF8E6"/><path d="M84,228 l34,6 M84,242 l34,6 M176,228 l-34,6 M176,242 l-34,6" stroke="#B59B6C" stroke-width="4"/>'
    return svg(g + '<rect x="452" y="166" width="82" height="60" rx="6" fill="#2A3340"/><rect x="460" y="174" width="66" height="44" fill="#6FB1D0"/><path d="M484,226 h18 v14 h16 v8 h-50 v-8 h16 Z" fill="#2A3340"/><rect x="544" y="184" width="32" height="62" rx="6" fill="#2A3340"/><rect x="549" y="192" width="22" height="42" fill="#8FD0B0"/>')


def mother():
    """A mother and her daughter with a book on a table."""
    return two(room(), "wom1", "girl1", "talk", "stand", front='<rect y="420" width="640" height="60" fill="#9A6A3C"/><path d="M320,420 Q270,384 214,400 V340 Q270,326 320,360 Q370,326 426,340 V400 Q370,384 320,420 Z" fill="#2E6B57"/><path d="M320,408 Q272,374 222,388 V330 Q272,318 320,350 Z M320,408 Q368,374 418,388 V330 Q368,318 320,350 Z" fill="#FFF8E6"/><path d="M238,346 l60,10 M238,362 l60,10 M402,346 l-60,10 M402,362 l-60,10" stroke="#B59B6C" stroke-width="5"/>')


def rocks():
    """Burning sands, big rocks and a hard sun."""
    g = '<rect width="640" height="480" fill="#F7D79A"/><circle cx="320" cy="110" r="60" fill="#F29A2E"/><circle cx="320" cy="110" r="88" fill="#F7B23E" opacity=".35"/>' + "".join(f'<path d="M320,110 m0,-104 v-26" stroke="#F29A2E" stroke-width="10" stroke-linecap="round" transform="rotate({a} 320 110)"/>' for a in range(0, 360, 30))
    g += '<path d="M0,320 L90,220 L160,290 L250,200 L340,300 L450,210 L540,290 L640,230 V480 H0 Z" fill="#B98A54"/><path d="M0,360 Q160,320 330,350 Q500,380 640,340 V480 H0 Z" fill="#E6BE7C"/>'
    return svg(g + "".join(f'<path d="M{x},{y} l{20 * s},{-44 * s} l{54 * s},{-16 * s} l{44 * s},{26 * s} l{8 * s},{40 * s} l{-60 * s},{10 * s} Z" fill="{c}"/><path d="M{x + 20 * s},{y - 44 * s} l{54 * s},{-16 * s} l{44 * s},{26 * s} l{-50 * s},{8 * s} Z" fill="#A98A66"/>' for x, y, s, c in ((80, 430, 1.2, "#8A6B4A"), (270, 450, .8, "#7C5F40"), (420, 420, 1.3, "#8A6B4A"))))


def adhan():
    """The first mosque of Medina at dawn: clay walls, palm trunks, a low roof."""
    g = sky("#F2B98A", "#FBE6C0") + '<circle cx="500" cy="250" r="52" fill="#F7C95E"/><rect y="390" width="640" height="90" fill="#D9B67E"/><rect x="110" y="230" width="400" height="170" fill="#C39258"/><path d="M96,234 q50,-26 100,-8 q60,-26 110,-4 q60,-26 110,0 q60,-20 110,12 v14 H96 Z" fill="#6F8A4A"/>'
    g += "".join(f'<rect x="{x}" y="244" width="20" height="156" fill="#7E5A34"/><path d="M{x},270 h20 M{x},300 h20 M{x},330 h20 M{x},360 h20" stroke="#5E4022" stroke-width="4"/>' for x in (120, 220, 320, 420, 480)) + "".join(f'<rect x="{x}" y="270" width="72" height="130" fill="#4B3422"/>' for x in (146, 246, 346))
    return svg(g + palm(60, 400, 1.15) + palm(580, 410, 1.0))


def damascus():
    """Damascus: a green plain, domes, a minaret, a mountain."""
    g = sky("#CFE6F2", "#F6E9CE") + sun(540, 76, .6) + '<path d="M0,300 L150,150 L280,240 L400,170 L640,300 V360 H0 Z" fill="#B3A27C"/>'
    for x, y, w, h, c in ((60, 280, 90, 110, "#E8D6AE"), (150, 300, 120, 90, "#D9C08E"), (270, 260, 110, 130, "#EBDCB8"), (380, 300, 100, 90, "#D9C08E"), (480, 280, 110, 110, "#E8D6AE")):
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>' + "".join(f'<path d="M{x + d},{y + 60} v-18 q8,-12 16,0 v18 Z" fill="#8A7350"/>' for d in range(16, w - 20, 30))
    g += '<path d="M276,262 Q280,200 325,192 Q370,200 374,262 Z" fill="#2E8B72"/><path d="M325,192 v-20" stroke="#8A6238" stroke-width="5"/><rect x="424" y="150" width="34" height="240" fill="#EBDCB8"/><rect x="416" y="200" width="50" height="12" fill="#C9AE78"/><path d="M420,152 L441,106 L462,152 Z" fill="#2E8B72"/>'
    return svg(g + '<rect y="386" width="640" height="94" fill="#9DBB7C"/>' + leafy_tree(40, 420, .7) + leafy_tree(210, 430, .6) + leafy_tree(600, 424, .75))


M = {"u6_jobs": jobs(), "u6_way": way(), "u6_screen": screen(), "u6_mother": mother(), "u6_talk": two(room(), "man3", "man4", "talk", "stand"), "u6_rocks": rocks(), "u6_adhan": adhan(), "u6_damascus": damascus()}
