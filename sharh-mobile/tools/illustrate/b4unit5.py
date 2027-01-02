"""Level 4, Unit 5: pictures u5_*."""
from b3kit import *
from hobby import book_stack


def school():
    """An old mosque school: minarets, a dome, a striped wall with an arcade."""
    g = sky("#BFD8E8", "#F6E6C4") + sun(560, 70, 0.6) + '<rect y="410" width="640" height="70" fill="#D9BE8C"/>'
    for x, h in ((70, 300), (150, 250)):
        y = 410 - h
        g += f'<rect x="{x - 22}" y="{y}" width="44" height="{h}" fill="#C79A62"/>' + "".join(f'<rect x="{x - 30}" y="{y + d}" width="60" height="14" rx="3" fill="#A97A45"/>' for d in (70, 150)) + f'<rect x="{x - 15}" y="{y - 34}" width="30" height="36" fill="#C79A62"/><path d="M{x - 17},{y - 32} Q{x - 20},{y - 62} {x},{y - 74} Q{x + 20},{y - 62} {x + 17},{y - 32} Z" fill="#B58748"/><path d="M{x},{y - 74} v-18" stroke="#8A6238" stroke-width="5"/>'
    g += '<rect x="190" y="230" width="450" height="180" fill="#E0BC84"/>' + "".join(f'<rect x="190" y="{y}" width="450" height="15" fill="#C98F5A"/>' for y in (246, 276, 306)) + '<path d="M190,230 ' + "".join("l11,-16 l11,16 " for _ in range(20)) + 'Z" fill="#E0BC84"/>'
    g += '<rect x="400" y="160" width="150" height="56" fill="#D3AB70"/><path d="M392,162 Q396,70 475,58 Q554,70 558,162 Z" fill="#F3E2BE"/><path d="M475,58 V34" stroke="#8A6238" stroke-width="5"/>' + "".join(f'<path d="M{x},204 v-22 q9,-14 18,0 v22 Z" fill="#6E4A28"/>' for x in (414, 448, 482, 516))
    g += "".join(f'<path d="M{x},410 V356 Q{x + 30},318 {x + 60},356 V410 Z" fill="#6E4A28"/>' for x in (210, 296, 382, 468, 554))
    return svg(g)


def read():
    """An open Quran stand-book and a pen by a window."""
    g = '<rect width="640" height="480" fill="#EFE0C2"/><rect y="370" width="640" height="110" fill="#9A6A3C"/><path d="M410,300 V150 Q480,70 550,150 V300 Z" fill="#CFE6F2" stroke="#B98D5A" stroke-width="12"/><path d="M480,106 V300 M412,210 H548" stroke="#B98D5A" stroke-width="7"/>'
    g += '<path d="M150,400 L300,270 M320,400 L170,270" stroke="#7E4E2B" stroke-width="20" stroke-linecap="round"/><path d="M235,300 Q170,240 86,262 V160 Q170,140 235,196 Q300,140 384,160 V262 Q300,240 235,300 Z" fill="#2E6B57"/><path d="M235,284 Q172,230 98,248 V150 Q172,136 235,186 Z" fill="#FFF8E6"/><path d="M235,284 Q298,230 372,248 V150 Q298,136 235,186 Z" fill="#FBF0D6"/>'
    g += "".join(f'<path d="M116,{170 + i * 20} Q172,{160 + i * 20} 218,{200 + i * 18} M354,{170 + i * 20} Q298,{160 + i * 20} 252,{200 + i * 18}" fill="none" stroke="#8C7350" stroke-width="5" stroke-linecap="round"/>' for i in range(4))
    return svg(g + '<path d="M440,360 h64 l10,54 q0,12 -42,12 q-42,0 -42,-12 Z" fill="#2F5D8A"/><ellipse cx="472" cy="360" rx="32" ry="9" fill="#1B2230"/><path d="M478,360 L530,230" stroke="#C98A2E" stroke-width="10" stroke-linecap="round"/>')


def axe():
    """Broken stones on a temple floor, an axe leans on a column."""
    g = '<rect width="640" height="480" fill="#D8C6A2"/><rect y="370" width="640" height="110" fill="#A98B5E"/>'
    for x in (60, 480):
        g += f'<rect x="{x}" y="70" width="80" height="310" fill="#EADBB8"/><rect x="{x - 14}" y="52" width="108" height="26" rx="4" fill="#B99B66"/><rect x="{x - 14}" y="362" width="108" height="26" rx="4" fill="#B99B66"/>' + "".join(f'<path d="M{x + d},84 V358" stroke="#CDB98E" stroke-width="5"/>' for d in (22, 40, 58))
    g += "".join(f'<path d="M{x},{y} l{18 * s},{-34 * s} l{44 * s},{-10 * s} l{30 * s},{26 * s} l{-10 * s},{30 * s} l{-50 * s},{10 * s} Z" fill="{c}"/>' for x, y, s, c in ((190, 420, 1.1, "#8E959C"), (270, 440, .8, "#9AA1A8"), (330, 410, 1.2, "#7F868D"), (400, 450, .7, "#8E959C"), (170, 454, .6, "#9AA1A8")))
    g += '<path d="M330,350 L452,120" stroke="#7E4E2B" stroke-width="18" stroke-linecap="round"/><path d="M420,150 L382,108 Q396,76 440,76 L468,118 Z" fill="#9FB0BC"/><path d="M382,108 Q396,76 440,76" fill="none" stroke="#DCE5EA" stroke-width="7"/>'
    return svg(g)


def stars():
    """Dusk over hills: a bright star, the moon and the setting sun."""
    g = '<defs><linearGradient id="u5s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1F2C4C"/><stop offset=".65" stop-color="#6C5A83"/><stop offset="1" stop-color="#E9A66A"/></linearGradient></defs><rect width="640" height="480" fill="url(#u5s)"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF3CF"/>' for x, y, r in ((60, 50, 3), (300, 40, 2), (360, 130, 3), (560, 60, 2), (600, 190, 3), (40, 190, 2), (230, 180, 2))) + '<path d="M150,70 l10,30 l30,10 l-30,10 l-10,30 l-10,-30 l-30,-10 l30,-10 Z" fill="#FFF3CF"/><path d="M460,70 A56,56 0 1 0 506,156 A44,44 0 1 1 460,70 Z" fill="#F4D98A"/><circle cx="320" cy="360" r="62" fill="#F7B23E"/><circle cx="320" cy="360" r="84" fill="#F7B23E" opacity=".25"/>'
    return svg(g + '<path d="M0,380 Q150,310 320,366 Q490,420 640,340 V480 H0 Z" fill="#4A3B52"/><path d="M0,430 Q200,380 400,420 Q540,440 640,410 V480 H0 Z" fill="#33283C"/>')


M = {"u5_school": school(), "u5_books": svg(shelves() + '<rect y="410" width="640" height="70" fill="#9A6A3C"/>' + book_stack(320, 412, 1.3)), "u5_teacher": one(classroom(), "old1", "talk"), "u5_read": read(), "u5_talk": two(park(), "teen3", "teen1", "talk", "stand"), "u5_axe": axe(), "u5_stars": stars()}
