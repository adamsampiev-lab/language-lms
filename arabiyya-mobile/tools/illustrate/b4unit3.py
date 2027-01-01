"""Level 4, Unit 3: pictures u3_*."""
from b3kit import *
from b4unit2 import chamber
from hajj import lantern


def rings():
    """Two wedding rings on a cushion, flowers."""
    g = '<rect width="640" height="480" fill="#F6E9E2"/><rect y="380" width="640" height="100" fill="#E2C9B4"/><path d="M110,400 Q100,300 200,300 H440 Q540,300 530,400 Q530,440 320,440 Q110,440 110,400 Z" fill="#8C3B4E"/><path d="M130,392 Q320,350 510,392" fill="none" stroke="#B46A7A" stroke-width="6"/>'
    g += '<circle cx="270" cy="270" r="82" fill="none" stroke="#D4A437" stroke-width="24"/><circle cx="380" cy="282" r="68" fill="none" stroke="#C9CDD1" stroke-width="20"/><path d="M380,206 l-22,-28 l12,-18 h20 l12,18 Z" fill="#BFE3EE" stroke="#8FB0BC" stroke-width="3"/>'
    for x, y, c in ((70, 120, "#E58FA3"), (140, 70, "#F4C95D"), (560, 120, "#E58FA3"), (500, 66, "#F4C95D"), (590, 220, "#F6F0E6"), (48, 230, "#F6F0E6")):
        g += "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="15" fill="{c}"/>' for dx, dy in ((0, -17), (16, -5), (10, 14), (-10, 14), (-16, -5))) + f'<circle cx="{x}" cy="{y}" r="10" fill="#C98A2E"/>'
    return svg(g)


def lamp_room():
    """A quiet room of old times at night: an oil lamp, a prayer rug, a window."""
    g = '<rect width="640" height="480" fill="#C9A878"/><rect y="380" width="640" height="100" fill="#8F6A42"/><path d="M70,260 V150 Q140,80 210,150 V260 Z" fill="#22304E" stroke="#8A6238" stroke-width="12"/><path d="M150,136 a22,22 0 1 0 14,34 a17,17 0 0 1 -14,-34" fill="#F4D98A"/><circle cx="100" cy="170" r="3" fill="#FFF3CF"/><circle cx="118" cy="220" r="3" fill="#FFF3CF"/>'
    g += '<circle cx="470" cy="220" r="150" fill="#F2D48A" opacity=".45"/><circle cx="470" cy="220" r="90" fill="#F8E4A8" opacity=".6"/><rect x="380" y="286" width="190" height="16" rx="6" fill="#7E4E2B"/><path d="M410,302 V380 M540,302 V380" stroke="#7E4E2B" stroke-width="14"/><path d="M420,270 Q420,286 470,286 Q520,286 528,262 L548,246 L524,248 Q480,240 430,250 Q400,246 398,262 Q404,276 420,270 Z" fill="#A65A2E"/><path d="M546,244 q-16,-22 2,-48 q18,26 -2,48 Z" fill="#F29A2E"/><path d="M546,240 q-7,-12 2,-24 q8,13 -2,24 Z" fill="#FFE9A8"/>'
    g += '<path d="M90,460 L140,396 H360 L330,460 Z" fill="#7B2D3B"/><path d="M118,450 L154,404 H342 L318,450 Z" fill="none" stroke="#D4A437" stroke-width="5"/><path d="M200,446 Q214,412 250,410 Q276,412 272,446 Z" fill="#D4A437"/>'
    return svg(g)


def door():
    """A clay house at night with an open lit door, bread and oil inside."""
    g = night() + '<path d="M0,480 V410 H640 V480 Z" fill="#6E5438"/><rect x="110" y="120" width="420" height="300" fill="#B9905C"/><path d="M110,120 h40 v-22 h40 v22 h40 v-22 h40 v22 h40 v-22 h40 v22 h40 v-22 h40 v22 h40 v-22 h40 v22 h60" fill="#B9905C"/>'
    g += '<path d="M250,420 V240 Q320,170 390,240 V420 Z" fill="#F6DC9A"/><path d="M250,420 V240 Q270,218 290,208 L296,440 Z" fill="#7E4E2B"/><rect x="316" y="352" width="66" height="10" rx="4" fill="#8A5A34"/><path d="M326,362 v56 M372,362 v56" stroke="#8A5A34" stroke-width="8"/><path d="M320,338 h34 q-3,14 -17,14 q-14,0 -17,-14 Z" fill="#A65A2E"/><ellipse cx="368" cy="346" rx="13" ry="7" fill="#D9A55C"/><path d="M250,420 H390 L450,480 H210 Z" fill="#E7C67E" opacity=".6"/>'
    g += '<path d="M150,210 h54 v50 h-54 Z M436,210 h54 v50 h-54 Z" fill="#3A2C20"/><path d="M177,210 v50 M150,235 h54 M463,210 v50 M436,235 h54" stroke="#B9905C" stroke-width="6"/>'
    return svg(g)


def books():
    """A paper book and an electronic one, two people argue about them."""
    return two(shelves(), "teen1", "teen2", "talk", "stand")


def scroll():
    """A scroll, an inkwell with a reed pen and a seal."""
    g = '<rect width="640" height="480" fill="#E5CBA0"/><rect y="330" width="640" height="150" fill="#9A6A3C"/><g transform="rotate(-4 260 280)"><rect x="110" y="110" width="300" height="300" fill="#FBF1DA"/><rect x="94" y="92" width="332" height="30" rx="15" fill="#E3CB98"/><rect x="94" y="396" width="332" height="30" rx="15" fill="#E3CB98"/>'
    g += "".join(f'<path d="M{150 + (i * 31) % 50},{160 + i * 30} H376" stroke="#6E5238" stroke-width="6" stroke-linecap="round"/>' for i in range(6)) + '<circle cx="170" cy="362" r="24" fill="#B23A32"/><circle cx="170" cy="362" r="15" fill="none" stroke="#E58F86" stroke-width="3"/></g>'
    g += '<path d="M470,300 h84 l16,90 q0,18 -58,18 q-58,0 -58,-18 Z" fill="#2F5D8A"/><ellipse cx="512" cy="300" rx="42" ry="12" fill="#1B2230"/><path d="M520,300 L590,120" stroke="#C98A2E" stroke-width="12" stroke-linecap="round"/><path d="M520,300 l8,-22 l8,4 Z" fill="#2A2620"/><circle cx="430" cy="420" r="20" fill="none" stroke="#C9CDD1" stroke-width="9"/><rect x="416" y="392" width="28" height="14" rx="4" fill="#C9CDD1"/>'
    return svg(g)


M = {"u3_rings": rings(), "u3_lamp": lamp_room(), "u3_door": door(), "u3_books": books(), "u3_room": chamber(), "u3_scroll": scroll()}
