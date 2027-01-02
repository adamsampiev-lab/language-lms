"""Level 4, Unit 16: pictures u16_*."""
import math
from b3kit import *


def turbine(x, y, s, a=0):
    g = f'<g transform="translate({x},{y}) scale({s})"><path d="M-7,0 L-11,230 H11 L7,0 Z" fill="#E9EEF2"/><path d="M2,0 L4,230 H11 L7,0 Z" fill="#C5D0D9"/>'
    for i in range(3):
        g += f'<path d="M0,-8 Q20,-60 2,-130 Q-10,-60 -6,-8 Z" fill="#FFFFFF" stroke="#C5D0D9" stroke-width="2" transform="rotate({a + i * 120})"/>'
    return g + '<circle r="13" fill="#9FB0BF"/></g>'


def panel(x, y, w, h, n, m):
    """A slanted solar panel."""
    g = f'<g transform="translate({x},{y}) skewX(-20)"><rect width="{w}" height="{h}" rx="4" fill="#DCE6EE"/><rect x="6" y="6" width="{w - 12}" height="{h - 12}" fill="#23548C"/>'
    g += "".join(f'<path d="M{6 + (w - 12) * i / n:.0f},6 v{h - 12}" stroke="#7FB0DC" stroke-width="3"/>' for i in range(1, n)) + "".join(f'<path d="M6,{6 + (h - 12) * i / m:.0f} h{w - 12}" stroke="#7FB0DC" stroke-width="3"/>' for i in range(1, m))
    return g + f'<path d="M6,6 h{w * .3:.0f} l-{w * .2:.0f},{h - 12} H6 Z" fill="#FFFFFF" opacity=".12"/></g>'


def energy():
    """Wind turbines and solar panels on green hills under the sun."""
    g = sky("#A9D6F0", "#F3F0DA") + sun(96, 90, 1.1) + cloud(300, 70, .8) + '<path d="M0,300 Q170,230 340,296 T640,270 V480 H0 Z" fill="#8FC066"/>' + turbine(430, 150, .95, 12) + turbine(560, 200, .62, 40) + turbine(262, 210, .55, 75) + '<path d="M0,370 Q320,310 640,372 V480 H0 Z" fill="#6FA24E"/>'
    return svg(g + "".join(f'<path d="M{x + 60},420 v40 M{x + 130},420 v40" stroke="#5E656C" stroke-width="8"/>' + panel(x + 40, 356, 156, 84, 5, 3) for x in (20, 216, 412)))


def sunhouse():
    """A house with panels on the roof, a windmill and a sailing boat on a river."""
    g = sky("#BFE0F2", "#F6EBCB") + sun(320, 80, 1.0) + cloud(520, 90, .7) + '<path d="M0,310 H640 V480 H0 Z" fill="#8FC066"/>'
    g += '<rect x="50" y="220" width="210" height="130" fill="#F4E3C0"/><path d="M30,224 L86,140 H264 L282,224 Z" fill="#B5654A"/><path d="M96,206 L124,152 H176 L160,206 Z M176,206 L190,152 H240 L244,206 Z" fill="#23548C" stroke="#DCE6EE" stroke-width="5"/><path d="M110,179 H168 M183,179 H242" stroke="#7FB0DC" stroke-width="3"/><path d="M136,350 v-70 h40 v70 Z" fill="#7E4E2B"/><rect x="72" y="256" width="42" height="42" fill="#FFF3B5" stroke="#FFFDF6" stroke-width="5"/><rect x="200" y="256" width="42" height="42" fill="#FFF3B5" stroke="#FFFDF6" stroke-width="5"/>'
    g += '<path d="M480,350 L500,190 H560 L580,350 Z" fill="#E9D6B0"/><path d="M494,192 Q530,140 566,192 Z" fill="#8A5A30"/><path d="M518,350 v-46 q12,-16 24,0 v46 Z" fill="#7E4E2B"/>' + "".join(f'<g transform="translate(530,196) rotate({a})"><path d="M0,0 V-118" stroke="#7E4E2B" stroke-width="6"/><path d="M4,-34 h26 v-78 h-26 Z" fill="#FFFDF6" stroke="#7E4E2B" stroke-width="3"/><path d="M17,-34 v-78 M4,-60 h26 M4,-86 h26" stroke="#7E4E2B" stroke-width="2"/></g>' for a in (20, 110, 200, 290)) + '<circle cx="530" cy="196" r="9" fill="#5E3A1C"/>'
    return svg(g + '<path d="M0,392 Q320,352 640,392 V480 H0 Z" fill="#4E9AC7"/><path d="M40,430 q30,-10 60,0 M420,440 q30,-10 60,0 M540,420 q30,-10 60,0 M130,462 q30,-10 60,0" stroke="#BFE0F2" stroke-width="5" fill="none"/><path d="M254,424 H390 Q376,452 356,452 H288 Q264,452 254,424 Z" fill="#8A5A30"/><path d="M322,424 V318" stroke="#5E3A1C" stroke-width="6"/><path d="M328,322 Q384,366 378,412 H328 Z" fill="#FFFDF6"/><path d="M316,336 Q276,376 270,412 H316 Z" fill="#F2C14E"/>')


def dam():
    """A dam between cliffs, falling water, pylons with wires; a kettle of steam inset."""
    g = sky("#BFDDEE", "#F0EBDC") + '<path d="M0,120 L90,90 L170,180 L190,480 H0 Z" fill="#8C7A68"/><path d="M640,100 L540,80 L470,180 L450,480 H640 Z" fill="#7E6D5C"/><path d="M150,190 H490 V250 H150 Z" fill="#4E9AC7"/><path d="M140,220 Q320,262 500,220 L470,410 Q320,440 170,410 Z" fill="#D5D8DA"/><path d="M140,220 Q320,262 500,220 v16 Q320,278 140,236 Z" fill="#AEB6BC"/>'
    for x in (222, 300, 378):
        g += f'<path d="M{x},268 h40 v40 q6,60 14,120 h-68 q8,-60 14,-120 Z" fill="#8FCBE8"/><path d="M{x + 12},290 v120 M{x + 28},290 v120" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round"/>'
    g += '<path d="M0,420 Q320,396 640,420 V480 H0 Z" fill="#3F87B2"/><path d="M200,432 q20,-16 40,0 q20,-16 40,0 q20,-16 40,0 q20,-16 40,0 q20,-16 40,0 q20,-16 40,0" stroke="#FFFFFF" stroke-width="8" fill="none"/>'
    for x, y, s in ((560, 100, 1), (90, 100, .8)):
        g += f'<g transform="translate({x},{y}) scale({s})" stroke="#3A3F46" stroke-width="6" fill="none"><path d="M-26,90 L0,-60 L26,90 M-18,40 H18 M-18,40 L10,-4 M18,40 L-10,-4 M-40,-20 H40 M-32,4 H32"/></g>'
    return svg(g + '<path d="M122,84 Q320,160 520,80 M116,103 Q320,184 528,104" stroke="#3A3F46" stroke-width="3" fill="none"/>')


def water():
    """A big drop holding the Earth; rain cloud, river and sun around it: the water cycle."""
    g = '<rect width="640" height="480" fill="#DCEFF7"/><path d="M320,26 Q480,210 480,312 a160,156 0 0 1 -320,0 Q160,210 320,26 Z" fill="#5DB0DA"/><path d="M320,26 Q480,210 480,312 a160,156 0 0 1 -80,134 Q470,300 320,26 Z" fill="#4293C0"/>' + globe(320, 306, 104) + '<path d="M204,270 Q212,200 260,142" stroke="#FFFFFF" stroke-width="13" fill="none" stroke-linecap="round" opacity=".7"/>'
    g += sun(90, 90, .9) + cloud(560, 90, .8) + "".join(f'<path d="M{x},{y} l-7,22" stroke="#4293C0" stroke-width="7" stroke-linecap="round"/>' for x, y in ((530, 140), (560, 146), (590, 140), (544, 180), (576, 184)))
    return svg(g + '<path d="M30,420 q24,-12 48,0 t48,0 M30,446 q24,-12 48,0 t48,0" stroke="#4293C0" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M90,390 V180 M74,204 l16,-26 l16,26" stroke="#E39A2D" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="22 14"/><path d="M566,226 q0,110 -40,176 M518,376 l8,28 l24,-14" stroke="#4293C0" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="22 14"/>')


def use():
    """Four uses: a tap, a field being watered, a factory, a cargo ship."""
    g = '<rect width="640" height="480" fill="#F3E8D0"/><rect x="20" y="20" width="292" height="212" rx="18" fill="#CFE6F2"/><rect x="328" y="20" width="292" height="212" rx="18" fill="#DDEBC4"/><rect x="20" y="248" width="292" height="212" rx="18" fill="#E7D5C6"/><rect x="328" y="248" width="292" height="212" rx="18" fill="#BFDDEE"/>'
    g += '<path d="M60,76 h86 q46,0 46,46 v14 h-38 v-10 q0,-14 -14,-14 H60 Z" fill="#9FB0BF"/><path d="M100,76 v-20 M78,52 h44" stroke="#5E7486" stroke-width="13" stroke-linecap="round"/><path d="M162,140 h22 v44 h-22 Z" fill="#5DB0DA"/><path d="M128,180 h92 l-12,42 h-68 Z" fill="#FFFFFF"/><path d="M134,186 h80 l-4,12 h-72 Z" fill="#5DB0DA"/>'
    g += '<path d="M328,160 H620 V214 q0,18 -18,18 H346 q-18,0 -18,-18 Z" fill="#9A6B3E"/>' + "".join(f'<path d="M{x},204 v-54" stroke="#5E9142" stroke-width="6"/><path d="M{x},180 q-20,-4 -22,-22 q20,2 22,22 Z M{x},170 q20,-4 22,-22 q-20,2 -22,22 Z" fill="#7DB158"/>' for x in range(360, 610, 48)) + '<path d="M474,160 V76" stroke="#5E7486" stroke-width="9"/><path d="M474,76 Q420,50 380,106 M474,76 Q436,70 420,116 M474,76 Q528,50 568,106 M474,76 Q512,70 528,116" stroke="#5DB0DA" stroke-width="6" fill="none" stroke-dasharray="12 9" stroke-linecap="round"/>'
    g += '<path d="M50,410 V340 l50,26 V340 l50,26 V340 l50,26 V300 h40 v110 Z" fill="#8C6B62"/><path d="M206,300 h28 v-26 h-28 Z" fill="#C0563B"/><path d="M220,268 q-8,-14 14,-12 q20,-4 30,4" stroke="#B9B2AC" stroke-width="12" fill="none" stroke-linecap="round"/>' + "".join(f'<rect x="{x}" y="378" width="24" height="18" fill="#F2C14E"/>' for x in (62, 112, 162, 208)) + '<path d="M40,416 H290 V436 H40 Z" fill="#5DB0DA"/>'
    return svg(g + '<path d="M328,396 H620 V442 q0,18 -18,18 H346 q-18,0 -18,-18 Z" fill="#4293C0"/><path d="M356,366 H596 L576,410 H384 Q364,396 356,366 Z" fill="#2B3A55"/>' + "".join(f'<rect x="{x}" y="{y}" width="36" height="24" fill="{c}"/>' for x, y, c in ((424, 340, "#C0563B"), (464, 340, "#2E7D6B"), (504, 340, "#D4A437"), (544, 340, "#8C3B4E"), (444, 314, "#2F5D8A"), (484, 314, "#C0563B"), (524, 314, "#2E7D6B"))) + '<rect x="372" y="306" width="36" height="60" fill="#FFFFFF"/><rect x="378" y="314" width="24" height="12" fill="#4E9AC7"/>')


def train():
    """An engine pulls two wagons by their couplings."""
    g = sky("#CFE6F2", "#F3EBD2") + cloud(470, 80, .8) + '<path d="M0,300 Q200,240 420,296 T640,270 V480 H0 Z" fill="#8FC066"/><rect y="392" width="640" height="88" fill="#B79A6A"/>' + "".join(f'<rect x="{x}" y="398" width="16" height="26" fill="#7E5A34"/>' for x in range(4, 640, 36)) + '<rect y="392" width="640" height="9" fill="#5E656C"/>'
    g += '<path d="M40,250 h40 v-50 h-10 v-16 h60 v16 h-10 v50 h60 v-90 h-14 v-18 H286 v18 h-12 V352 H40 q-18,-50 0,-102 Z" fill="#C0563B"/><rect x="194" y="176" width="52" height="52" fill="#FFF3B5"/><path d="M24,300 H290 V330 H24 Z" fill="#8C3B2A"/><circle cx="44" cy="276" r="12" fill="#F2C14E"/><path d="M100,178 q-14,-30 16,-40 q4,-30 40,-26 q30,-20 56,4 q-10,30 -46,24 q-22,20 -66,38 Z" fill="#FFFFFF" opacity=".9"/>'
    for x, c, d in ((326, "#2E7D6B", "#F2C14E"), (492, "#2F5D8A", "#FFF3CF")):
        g += f'<rect x="{x}" y="226" width="138" height="126" rx="6" fill="{c}"/><rect x="{x + 16}" y="250" width="106" height="52" rx="4" fill="{d}"/>'
    for x in (292, 466):
        g += f'<path d="M{x - 4},338 h34" stroke="#22262B" stroke-width="10"/><circle cx="{x + 13}" cy="338" r="11" fill="none" stroke="#22262B" stroke-width="6"/>'
    return svg(g + "".join(f'<circle cx="{x}" cy="366" r="{r}" fill="#22262B"/><circle cx="{x}" cy="366" r="{r - 12}" fill="#9FB0BF"/>' for x, r in ((74, 28), (140, 28), (222, 28), (360, 26), (430, 26), (526, 26), (596, 26))))


def star():
    """A hill in the desert at night: one bright star, a spear, a cloak, a horse's bridle path."""
    g = night() + '<path d="M170,40 l9,34 l34,9 l-34,9 l-9,34 l-9,-34 l-34,-9 l34,-9 Z" fill="#FFE9AE"/><circle cx="170" cy="83" r="46" fill="#FFE9AE" opacity=".16"/><path d="M0,330 Q150,280 330,326 T640,300 V480 H0 Z" fill="#4C4768"/><path d="M0,430 Q170,300 360,316 Q520,330 640,440 V480 H0 Z" fill="#6A5D74"/>'
    g += '<path d="M330,330 V130" stroke="#B98D5A" stroke-width="9" stroke-linecap="round"/><path d="M330,84 L344,134 H316 Z" fill="#D5DEE6"/><path d="M330,168 Q392,164 404,214 Q410,272 388,320 Q360,300 330,312 Z" fill="#8C3B4E"/><path d="M350,176 Q372,230 362,304 M378,190 Q392,246 380,310" stroke="#6E2A3C" stroke-width="5" fill="none"/>'
    return svg(g + '<path d="M236,344 q36,-16 70,0" stroke="#D5DEE6" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M228,334 l20,20 M222,352 l14,-10" stroke="#E3B04B" stroke-width="8" stroke-linecap="round"/>' + "".join(f'<path d="M{x},{y} q-6,-10 2,-16 q10,-2 10,8 q0,8 -6,10" stroke="#4C4260" stroke-width="5" fill="none"/>' for x, y in ((440, 400), (478, 420), (516, 436), (410, 376))) + palm(590, 430, .9))


def bag():
    """Night: a heavy money bag left at a wooden door, a saddled path and a lantern-less house."""
    g = night() + '<rect x="250" y="110" width="390" height="300" fill="#8A6B52"/><rect x="240" y="96" width="400" height="22" fill="#6E5340"/><path d="M360,410 V230 q56,-64 112,0 V410 Z" fill="#4E321C"/><path d="M374,410 V238 q42,-46 84,0 V410 Z" fill="#7E4E2B"/><path d="M416,212 V410 M374,290 h84 M374,350 h84" stroke="#4E321C" stroke-width="5"/><circle cx="440" cy="324" r="9" fill="none" stroke="#E3B04B" stroke-width="5"/><rect x="530" y="190" width="60" height="66" fill="#2A2F4A" stroke="#6E5340" stroke-width="8"/><path d="M560,190 v66 M530,222 h60" stroke="#6E5340" stroke-width="5"/><path d="M0,410 H640 V480 H0 Z" fill="#5A4B48"/><rect x="340" y="404" width="152" height="18" fill="#9A8070"/>'
    g += '<path d="M190,452 Q150,452 160,404 Q170,366 204,346 h56 Q294,366 304,404 Q314,452 274,452 Z" fill="#C79A5B"/><path d="M200,346 q-14,-22 -2,-30 q16,10 34,2 q18,8 34,-2 q12,8 -2,30 Z" fill="#DDB377"/><path d="M198,348 h68" stroke="#7E4E2B" stroke-width="9" stroke-linecap="round"/><path d="M186,390 Q180,420 192,440" stroke="#E8C792" stroke-width="7" fill="none" stroke-linecap="round"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="9" fill="#F2C14E" stroke="#B9822F" stroke-width="4"/>' for x, y in ((330, 456), (352, 444), (124, 456)))
    return svg(g)


def prison():
    """A stone cell: a barred window with light, an open ring of chain."""
    g = '<rect width="640" height="480" fill="#7F8088"/>' + "".join(f'<path d="M0,{y} H640" stroke="#6C6D76" stroke-width="5"/>' for y in range(60, 400, 60)) + "".join(f'<path d="M{x + (r % 2) * 50},{r * 60} v60" stroke="#6C6D76" stroke-width="5"/>' for r in range(7) for x in range(30, 640, 100))
    g += '<path d="M240,110 L60,400 H420 L390,110 Z" fill="#FFF3B5" opacity=".3"/><path d="M230,210 V110 Q315,30 400,110 V210 Z" fill="#BFE0F2"/><path d="M230,210 V110 Q315,30 400,110 V210 Z" fill="none" stroke="#55565E" stroke-width="14"/>' + "".join(f'<path d="M{x},{y} V210" stroke="#3A3F46" stroke-width="11"/>' for x, y in ((264, 86), (298, 70), (332, 70), (366, 86))) + '<rect y="400" width="640" height="80" fill="#5E5A58"/>'
    for i in range(7):
        x = 470 + (i % 2) * 6
        g += f'<ellipse cx="{x}" cy="{250 + i * 24}" rx="{(10, 15)[i % 2]}" ry="17" fill="none" stroke="#2B2F36" stroke-width="7"/>'
    return svg(g + '<circle cx="472" cy="226" r="15" fill="none" stroke="#2B2F36" stroke-width="8"/><path d="M476,420 a30,26 0 1 0 50,-16" fill="none" stroke="#2B2F36" stroke-width="12" stroke-linecap="round"/><path d="M526,404 l26,-16" stroke="#2B2F36" stroke-width="10" stroke-linecap="round"/><path d="M60,404 h170 v-20 H60 Z" fill="#8A5A30"/><path d="M76,404 v34 M214,404 v34" stroke="#6E4422" stroke-width="12"/><path d="M116,384 h48 l-6,-34 h-36 Z" fill="#B98D5A"/><ellipse cx="140" cy="350" rx="18" ry="5" fill="#7E5A34"/>')


def scroll():
    """A palace table: a sheet, ink and a reed pen, coins, a lance with a banner."""
    g = '<rect width="640" height="480" fill="#E9D9B5"/>' + "".join(f'<path d="M{x},330 V150 q50,-76 100,0 V330 Z" fill="#CFE3D9"/><path d="M{x},330 V150 q50,-76 100,0 V330" fill="none" stroke="#2E7D6B" stroke-width="11"/>' for x in (40, 200, 360)) + '<path d="M0,40 H640" stroke="#2E7D6B" stroke-width="22"/><path d="M0,60 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20 l20,20 l20,-20" stroke="#E3B04B" stroke-width="6" fill="none"/>'
    g += '<path d="M560,360 V70" stroke="#8A5A30" stroke-width="11"/><path d="M560,24 L576,74 H544 Z" fill="#D5DEE6" stroke="#9FB0BF" stroke-width="3"/><path d="M554,92 H470 l16,30 l-16,30 h84 Z" fill="#C0563B"/><path d="M0,350 H640 V480 H0 Z" fill="#8A4B2A"/><path d="M0,350 H640 V366 H0 Z" fill="#E3B04B"/>'
    g += '<path d="M110,386 L330,372 L370,452 L130,468 Z" fill="#FFF8E6"/><path d="M104,378 q-12,10 6,18 L332,384 q16,-8 -2,-20 Z" fill="#E9D3A0"/>' + "".join(f'<path d="M{150 + i * 6},{408 + i * 15} L{320 + i * 6},{398 + i * 15}" stroke="#7E6A4A" stroke-width="5" stroke-linecap="round"/>' for i in range(4))
    return svg(g + '<path d="M410,440 q-8,-44 10,-52 h40 q18,8 10,52 Z" fill="#2F5D8A"/><ellipse cx="440" cy="388" rx="21" ry="7" fill="#22262B"/><path d="M446,386 L492,290" stroke="#B98D5A" stroke-width="9" stroke-linecap="round"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="24" ry="10" fill="#F2C14E" stroke="#B9822F" stroke-width="4"/>' for x, y in ((540, 446), (540, 434), (540, 422), (592, 450), (592, 438), (566, 462))))


M = {"u16_energy": energy(), "u16_sun": sunhouse(), "u16_dam": dam(), "u16_water": water(), "u16_use": use(), "u16_train": train(), "u16_star": star(), "u16_bag": bag(), "u16_prison": prison(), "u16_scroll": scroll()}
