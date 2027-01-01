"""Level 4, Unit 10: pictures u10_*."""
from b3kit import *
from b4unit4 import throne


def clean():
    """A wash basin: soap, foam, a towel, a tap with running water."""
    g = '<rect width="640" height="480" fill="#D5EAEC"/>' + "".join(f'<path d="M{x},0 V480 M0,{x} H640" stroke="#BFDCE0" stroke-width="4"/>' for x in range(0, 640, 80))
    g += '<path d="M90,300 H550 Q540,430 430,430 H210 Q100,430 90,300 Z" fill="#FFFFFF"/><path d="M90,300 H550 V322 H90 Z" fill="#E3ECEF"/><path d="M270,430 h100 v50 h-100 Z" fill="#E3ECEF"/>'
    g += '<path d="M306,300 V190 Q306,140 350,140 Q392,140 392,184 V200 H368 V186 Q368,166 350,166 Q332,166 332,190 V300 Z" fill="#9AA9B3"/><rect x="286" y="166" width="66" height="15" rx="7" fill="#7C8C97"/><path d="M371,200 h18 v100 h-18 Z" fill="#6DB9DC" opacity=".85"/>'
    g += '<rect x="130" y="262" width="112" height="40" rx="16" fill="#F0B36A"/><rect x="146" y="272" width="80" height="18" rx="8" fill="#F7CD95"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="#9CCBE0" stroke-width="3"/>' for x, y, r in ((150, 246, 18), (182, 232, 24), (214, 248, 16), (240, 214, 12), (160, 200, 10), (206, 186, 14), (252, 176, 8)))
    g += '<rect x="460" y="90" width="150" height="12" rx="6" fill="#7C8C97"/><path d="M482,96 h104 v150 h-104 Z" fill="#2E7D6B"/><path d="M482,206 h104 v12 h-104 Z M482,224 h104 v7 h-104 Z" fill="#F4E3B8"/><rect x="60" y="60" width="150" height="90" rx="12" fill="#F8FCFD" stroke="#9AA9B3" stroke-width="8"/>'
    return svg(g)


def miswak():
    """A branch of the arak tree, a tooth stick and a cup of water."""
    g = '<rect width="640" height="480" fill="#F3E7CF"/><rect y="390" width="640" height="90" fill="#9A6A3C"/><rect y="390" width="640" height="10" fill="#7E4E2B"/>'
    g += '<path d="M40,360 Q160,230 300,120 M130,262 Q100,200 110,130 M210,190 Q220,120 200,60 M180,214 Q260,220 310,200" stroke="#7E5A34" stroke-width="13" fill="none" stroke-linecap="round"/>'
    g += "".join(f'<path d="M0,0 Q26,-26 62,-6 Q36,26 0,0 Z" fill="{c}" transform="translate({x},{y}) rotate({r})"/>' for x, y, r, c in ((110, 150, -130, "#6FA24E"), (112, 190, 20, "#5E9142"), (106, 130, -60, "#86B860"), (202, 80, -120, "#6FA24E"), (212, 120, 10, "#86B860"), (200, 62, -40, "#5E9142"), (250, 160, -80, "#6FA24E"), (290, 128, -50, "#86B860"), (298, 124, 10, "#5E9142"), (300, 202, 10, "#6FA24E"), (250, 216, 60, "#86B860"), (80, 318, -140, "#6FA24E"), (70, 330, 40, "#5E9142")))
    g += '<path d="M430,250 h130 l-14,140 h-102 Z" fill="#FFFFFF" opacity=".8"/><path d="M436,304 h118 l-9,82 h-100 Z" fill="#8CC9E4"/><path d="M430,250 h130 l-14,140 h-102 Z" fill="none" stroke="#8FB0BC" stroke-width="6"/>'
    return svg(g + '<g transform="translate(300,408) rotate(-8)"><rect x="-130" y="-16" width="230" height="30" rx="12" fill="#A97B45"/><rect x="-130" y="-16" width="230" height="9" rx="4" fill="#BF9358"/><path d="M98,-15 L146,-20 L140,-8 L150,-2 L140,4 L148,12 L98,13 Z" fill="#F3E2BC"/></g>')


def street():
    """A clean street with trees, a bench and a litter bin."""
    g = sky("#CFE6F2", "#F6EFD9") + sun(580, 64, .7) + cloud(130, 70, .7)
    for x, w, h, c, d in ((0, 150, 210, "#E0B98E", "#8C3B4E"), (160, 130, 170, "#CFE0D2", "#2E7D6B"), (300, 150, 230, "#EBCFA4", "#2F5D8A"), (460, 180, 180, "#DDB68F", "#8C3B4E")):
        g += f'<rect x="{x}" y="{360 - h}" width="{w}" height="{h}" fill="{c}"/><rect x="{x}" y="{352 - h}" width="{w}" height="14" fill="{d}"/>' + "".join(f'<rect x="{x + 18 + i * 44}" y="{386 - h + j * 62}" width="26" height="34" rx="3" fill="#8FC3DE"/>' for i in range((w - 20) // 44) for j in range((h - 40) // 62))
    g += '<rect y="356" width="640" height="46" fill="#D8D2C4"/><rect y="402" width="640" height="78" fill="#8B929A"/><path d="M0,442 H640" stroke="#FFFFFF" stroke-width="7" stroke-dasharray="46 30"/>' + leafy_tree(250, 376, .72) + leafy_tree(600, 378, .72)
    g += '<path d="M70,346 H190 M70,366 H190 M84,346 V396 M176,346 V396" stroke="#7E4E2B" stroke-width="11" stroke-linecap="round"/><path d="M392,310 h74 l-8,92 h-58 Z" fill="#2E7D6B"/><rect x="384" y="298" width="90" height="16" rx="6" fill="#245F53"/><path d="M414,352 a16,16 0 1 1 6,14 M414,352 l-8,-8 M414,352 l9,-7" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return svg(g)


def stars():
    """A wide evening sky over hills and roses."""
    g = '<defs><linearGradient id="a" x2="0" y2="1"><stop stop-color="#27407A"/><stop offset=".6" stop-color="#8E6FA8"/><stop offset="1" stop-color="#F3B27A"/></linearGradient></defs><rect width="640" height="480" fill="url(#a)"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF3CF"/>' for x, y, r in ((60, 60, 4), (150, 120, 3), (240, 50, 5), (330, 130, 3), (420, 60, 4), (110, 200, 3), (290, 210, 3), (380, 180, 4), (600, 170, 3), (210, 150, 3)))
    g += '<circle cx="530" cy="100" r="46" fill="#FCE9B6"/><path d="M0,350 Q140,270 300,340 T640,310 V480 H0 Z" fill="#4A5E6E"/><path d="M0,410 Q200,350 400,410 T640,390 V480 H0 Z" fill="#33523F"/>'
    for x, y in ((70, 400), (170, 420), (290, 398), (400, 424), (510, 398), (600, 420)):
        g += f'<path d="M{x},{y} V{y + 60} M{x},{y + 30} q18,-16 30,-6" stroke="#6FA24E" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="{x}" cy="{y - 8}" r="24" fill="#C8354A"/><path d="M{x - 12},{y - 10} q12,-16 24,0 q-4,16 -16,12 q-8,-6 2,-12" stroke="#8E1F33" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return svg(g)


def ant(x, y, s=1.0, r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({s})"><path d="M-10,0 L-18,16 M0,0 L0,17 M10,0 L18,16 M26,-6 L36,-18 M28,-4 L42,-10" stroke="#5E3A1E" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="-20" cy="-4" rx="15" ry="11" fill="#8A5A34"/><ellipse cx="2" cy="-3" rx="10" ry="7" fill="#7A4B28"/><circle cx="20" cy="-5" r="9" fill="#8A5A34"/><circle cx="23" cy="-7" r="2" fill="#FFF"/></g>'


def ants():
    """A tent: a box of sweets on a post in a bowl of water; ants walk over straws."""
    g = '<rect width="640" height="480" fill="#E7D5AC"/><path d="M0,0 H640 L560,360 H80 Z" fill="#F2E6C6"/><path d="M320,0 V360 M0,0 L80,360 M640,0 L560,360" stroke="#CDB77F" stroke-width="7"/><path d="M0,360 H640 V480 H0 Z" fill="#C9A86E"/>'
    g += '<ellipse cx="320" cy="420" rx="236" ry="50" fill="#B98D3E"/><path d="M130,372 H510 Q500,446 320,446 Q140,446 130,372 Z" fill="#8FA3AE"/><ellipse cx="320" cy="372" rx="190" ry="34" fill="#6DB9DC"/><ellipse cx="320" cy="372" rx="190" ry="34" fill="none" stroke="#748894" stroke-width="9"/><rect x="302" y="262" width="36" height="116" fill="#7E4E2B"/>'
    g += '<rect x="210" y="156" width="220" height="112" rx="10" fill="#C0392B"/><rect x="200" y="138" width="240" height="34" rx="8" fill="#D95545"/><path d="M306,138 h28 v130 h-28 Z" fill="#F2C14E"/><path d="M320,138 q-50,-46 -52,-10 q6,16 52,10 q50,-46 52,-10 q-6,16 -52,10" fill="#F2C14E"/>'
    g += '<path d="M150,388 L306,366 M160,398 L308,372" stroke="#F2DC9A" stroke-width="7" stroke-linecap="round"/>'
    return svg(g + ant(60, 430, 1, -4) + ant(120, 412, 1, -14) + ant(186, 382, .9, -8) + ant(252, 372, .9, -8) + ant(306, 318, .8, -88) + ant(580, 428, 1, 184) + ant(250, 132, .9) + ant(400, 132, .9) + ant(320, 60, .9, 90) + ant(320, 112, .9, 90) + ant(320, 14, .9, 90))


def jewels():
    """A chest of jewels beside a simple clay bowl."""
    g = '<rect width="640" height="480" fill="#3B3A5E"/><path d="M0,0 H130 Q110,220 30,400 H0 Z M640,0 H510 Q530,220 610,400 H640 Z" fill="#8C3B4E"/><path d="M60,0 Q50,220 16,380 M580,0 Q590,220 624,380" stroke="#6E2C3C" stroke-width="8" fill="none"/><rect y="390" width="640" height="90" fill="#A8703C"/>'
    g += '<path d="M160,210 Q160,110 320,110 Q480,110 480,210 Z" fill="#9A5A2B"/><path d="M190,206 Q196,138 320,138 Q444,138 450,206 Z" fill="#5E3416"/>'
    g += "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#F2C14E" stroke="#C98A2E" stroke-width="4"/>' for x, y in ((206, 242), (240, 226), (276, 240), (312, 222), (350, 238), (388, 224), (424, 240), (452, 246)))
    g += '<path d="M232,210 l16,-20 h24 l16,20 l-28,30 Z" fill="#4FB0C6"/><path d="M352,206 l14,-18 h20 l14,18 l-24,27 Z" fill="#D2465A"/><path d="M296,232 q20,-58 60,-20" fill="none" stroke="#FFF8E6" stroke-width="11" stroke-dasharray="1 15" stroke-linecap="round"/>'
    g += '<rect x="160" y="246" width="320" height="150" rx="8" fill="#9A5A2B"/><path d="M160,276 H480 M214,246 V396 M426,246 V396" stroke="#F2C14E" stroke-width="12"/><rect x="298" y="262" width="44" height="54" rx="7" fill="#F2C14E"/><circle cx="320" cy="284" r="7" fill="#5E3416"/><path d="M317,286 h6 v16 h-6 Z" fill="#5E3416"/>'
    return svg(g + '<path d="M170,396 q-30,40 -96,30" fill="none" stroke="#FFF8E6" stroke-width="13" stroke-dasharray="1 17" stroke-linecap="round"/><path d="M520,404 a26,26 0 1 0 .1,0" fill="none" stroke="#F2C14E" stroke-width="9"/>')


def house():
    """A small clay house by a mosque: a wall under repair, clay and a trowel, a patched rug."""
    g = sky("#CFE6F2", "#F6E9CE") + '<rect y="350" width="640" height="130" fill="#DCC08C"/><rect x="20" y="230" width="150" height="124" fill="#E6D3A8"/><path d="M36,230 Q96,140 154,230 Z" fill="#5FA08C"/><rect x="176" y="120" width="36" height="234" fill="#E6D3A8"/><path d="M170,120 h48 l-24,-46 Z" fill="#5FA08C"/><path d="M72,354 v-56 q22,-30 46,0 v56 Z" fill="#8A6A48"/>'
    g += '<rect x="270" y="190" width="320" height="200" fill="#CF9A68"/><path d="M262,178 h336 v20 h-336 Z" fill="#B9824F"/><path d="M310,390 V288 q34,-40 68,0 V390 Z" fill="#7E4E2B"/><rect x="410" y="236" width="40" height="40" fill="#7E4E2B"/>'
    g += '<path d="M470,226 l44,-12 l56,20 l8,64 l-20,70 l-60,-6 l-32,-60 Z" fill="#8A6039"/>' + "".join(f'<rect x="{x}" y="{y}" width="40" height="20" rx="3" fill="#D9AE7C" stroke="#8A6039" stroke-width="3"/>' for x, y in ((484, 238), (526, 246), (478, 262), (520, 270), (496, 292), (536, 296)))
    g += '<path d="M470,420 h110 l-14,44 h-82 Z" fill="#7C8C97"/><path d="M476,420 q50,-34 98,0 Z" fill="#8A6039"/><path d="M574,452 l30,-46 l14,38 Z" fill="#AEB7BE"/><path d="M610,424 l14,-22" stroke="#7E4E2B" stroke-width="11"/>'
    g += '<path d="M196,416 H420 L440,466 H176 Z" fill="#8C3B4E"/><path d="M230,426 l30,0 l-4,18 l-34,0 Z" fill="#D4A437"/><path d="M340,434 l38,0 l6,20 l-42,0 Z" fill="#5FA08C"/><path d="M230,426 l30,0 l-4,18 l-34,0 Z M340,434 l38,0 l6,20 l-42,0 Z" fill="none" stroke="#FFF3DC" stroke-width="3" stroke-dasharray="7 5"/>'
    return svg(g)


def lentils():
    """A plain table: a bowl of lentils, bread, one coin and a bunch of grapes drawn as a wish."""
    g = '<rect width="640" height="480" fill="#E9D9B8"/><path d="M410,30 h150 v150 h-150 Z" fill="#BFDDEE" stroke="#9A6A3C" stroke-width="12"/><path d="M485,30 V180 M410,105 H560" stroke="#9A6A3C" stroke-width="8"/><rect y="350" width="640" height="130" fill="#9A6A3C"/><rect y="350" width="640" height="12" fill="#7E4E2B"/>'
    g += '<path d="M150,306 H400 Q392,410 275,410 Q158,410 150,306 Z" fill="#B96F3C"/><ellipse cx="275" cy="306" rx="125" ry="30" fill="#8A4E26"/><ellipse cx="275" cy="308" rx="108" ry="23" fill="#C98A3E"/>' + "".join(f'<ellipse cx="{195 + (i * 37) % 162}" cy="{298 + (i * 11) % 22}" rx="8" ry="5" fill="{("#A8622A", "#DBA253")[i % 2]}"/>' for i in range(18))
    g += "".join(f'<path d="M{x},270 q-14,-22 2,-40 q14,-18 0,-38" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".8"/>' for x in (240, 282, 322))
    g += '<ellipse cx="500" cy="392" rx="92" ry="30" fill="#D9A45E"/><ellipse cx="500" cy="386" rx="84" ry="23" fill="#E8BE7E"/><path d="M450,382 q20,-10 40,0 M500,392 q24,-10 44,-2" stroke="#C28A45" stroke-width="5" fill="none"/>'
    g += '<circle cx="92" cy="420" r="24" fill="#C9D0D6" stroke="#8E979F" stroke-width="5"/><circle cx="92" cy="420" r="13" fill="none" stroke="#8E979F" stroke-width="3"/>'
    return svg(g)


M = {"u10_clean": clean(), "u10_miswak": miswak(), "u10_street": street(), "u10_sky": stars(), "u10_ants": ants(), "u10_throne": throne(), "u10_talk": two(classroom(), "man3", "teen3", "talk", "stand"), "u10_jewels": jewels(), "u10_house": house(), "u10_lentils": lentils()}
