"""Level 4, Unit 12: pictures u12_*."""
from b3kit import *
from pray import kaaba_scene


def listing():
    """A sheet with names sorted under marks, and a pen."""
    g = '<rect width="640" height="480" fill="#B9824F"/><path d="M0,120 H640 M0,260 H640 M0,400 H640" stroke="#A5713F" stroke-width="5"/><rect x="130" y="40" width="330" height="410" rx="10" fill="#FFFDF6" transform="rotate(-4 295 245)"/><g transform="rotate(-4 295 245)">'
    for i, c in enumerate(("#3E9B5F", "#3E9B5F", "#E0A238", "#C8463C", "#3E9B5F", "#C8463C")):
        y = 96 + i * 58
        g += f'<circle cx="420" cy="{y}" r="17" fill="{c}"/>' + (f'<path d="M412,{y} l6,7 l11,-14" stroke="#FFF" stroke-width="5" fill="none" stroke-linecap="round"/>' if c == "#3E9B5F" else f'<path d="M412,{y} h16" stroke="#FFF" stroke-width="5" stroke-linecap="round"/>') + f'<rect x="{180 + i % 3 * 22}" y="{y - 7}" width="{206 - i % 3 * 22}" height="14" rx="7" fill="#9FB0BF"/>'
    return svg(g + '</g><g transform="translate(520,300) rotate(24)"><rect x="-14" y="-150" width="28" height="240" rx="8" fill="#2F5D8A"/><rect x="-14" y="-118" width="28" height="12" fill="#F2C14E"/><path d="M-14,90 h28 l-14,44 Z" fill="#F0D9B0"/><path d="M-5,118 h10 l-5,16 Z" fill="#22262B"/></g>')


def five():
    """Five signs: wind, bread, medicine, a sweet dark drink, a thunder cloud."""
    g = '<rect width="640" height="480" fill="#EFE6D2"/>'
    for x, y, c in ((128, 130, "#CFE6F2"), (320, 130, "#F6DDB0"), (512, 130, "#CFE3D2"), (224, 350, "#E7CBD3"), (416, 350, "#B9C0CF")):
        g += f'<circle cx="{x}" cy="{y}" r="88" fill="{c}"/>'
    g += '<path d="M72,110 H146 q24,-2 22,-22 q-6,-18 -24,-12 M66,136 H176 q20,4 16,24 q-8,16 -24,8 M84,162 H132 q14,4 10,18" stroke="#4D8FB3" stroke-width="10" fill="none" stroke-linecap="round"/>'
    g += '<ellipse cx="320" cy="146" rx="62" ry="28" fill="#C98A45"/><ellipse cx="320" cy="134" rx="62" ry="28" fill="#E8B469"/><path d="M286,130 l14,-12 M314,138 l14,-16 M342,136 l12,-14" stroke="#B5763A" stroke-width="6" stroke-linecap="round"/>'
    g += '<rect x="480" y="92" width="64" height="98" rx="12" fill="#A8622A"/><rect x="488" y="70" width="48" height="24" rx="5" fill="#FFFDF6"/><rect x="480" y="116" width="64" height="44" fill="#FFFDF6"/><path d="M512,122 v32 M496,138 h32" stroke="#3E9B5F" stroke-width="9"/>'
    g += '<path d="M188,294 H260 Q260,362 224,366 Q188,362 188,294 Z" fill="#FFFFFF" opacity=".8"/><path d="M191,314 H257 Q252,356 224,358 Q196,356 191,314 Z" fill="#8C2F4A"/><path d="M224,364 V402 M200,406 H248" stroke="#9AA9B3" stroke-width="9" stroke-linecap="round"/>'
    g += '<path d="M366,352 a28,28 0 0 1 16,-50 a38,38 0 0 1 70,0 a28,28 0 0 1 14,50 Z" fill="#4A5468"/><path d="M422,350 l-22,34 h18 l-10,32 l34,-44 h-20 l12,-22 Z" fill="#F2C14E"/>'
    return svg(g)


def empty_class():
    """A classroom with empty desks."""
    g = '<rect width="640" height="480" fill="#F2E8D2"/><rect y="330" width="640" height="150" fill="#C9A577"/><rect x="170" y="50" width="300" height="160" rx="8" fill="#C0873E"/><rect x="182" y="62" width="276" height="136" fill="#2F4A42"/><path d="M214,104 H420 M214,134 H380 M214,164 H400" stroke="#DCE8E0" stroke-width="6" stroke-linecap="round" opacity=".7"/><circle cx="560" cy="100" r="38" fill="#FFF" stroke="#8C3B4E" stroke-width="8"/><path d="M560,100 V78 M560,100 l16,8" stroke="#22262B" stroke-width="5" stroke-linecap="round"/><rect x="40" y="60" width="90" height="120" fill="#BFDDEE" stroke="#9A6A3C" stroke-width="10"/><path d="M85,60 v120" stroke="#9A6A3C" stroke-width="6"/>'
    for y, s, xs in ((330, .8, (130, 320, 510)), (430, 1.05, (110, 320, 530))):
        for x in xs:
            g += f'<g transform="translate({x},{y}) scale({s})"><rect x="-62" y="-50" width="124" height="16" rx="4" fill="#A8703C"/><path d="M-52,-34 V34 M52,-34 V34" stroke="#56627A" stroke-width="9"/><rect x="-34" y="-96" width="68" height="36" rx="6" fill="#2E7D6B"/><path d="M-26,-60 v10 M26,-60 v10" stroke="#56627A" stroke-width="7"/></g>'
    return svg(g)


def minbar():
    """A mosque hall with a minbar, a prayer niche and a carpet."""
    g = '<rect width="640" height="480" fill="#F3E9D3"/><rect y="360" width="640" height="120" fill="#8C3B4E"/>' + "".join(f'<path d="M{x},480 V430 q30,-44 60,0 v50" fill="none" stroke="#E0B45E" stroke-width="6"/>' for x in range(10, 640, 90)) + '<path d="M0,372 H640" stroke="#E0B45E" stroke-width="6"/>'
    g += '<path d="M90,360 V170 Q90,70 190,50 Q290,70 290,170 V360 Z" fill="#2E7D6B"/><path d="M120,360 V180 Q122,100 190,84 Q258,100 260,180 V360 Z" fill="#D9ECE2"/><path d="M190,84 V130" stroke="#B9822F" stroke-width="5"/><path d="M172,130 h36 l8,36 h-52 Z" fill="#F2C14E"/>'
    g += "".join(f'<rect x="{360 + i * 32}" y="{334 - i * 32}" width="{240 - i * 32}" height="32" fill="{("#A8703C", "#94602F")[i % 2]}"/>' for i in range(5)) + '<rect x="510" y="120" width="12" height="96" fill="#7E4E2B"/><rect x="592" y="120" width="12" height="96" fill="#7E4E2B"/><path d="M500,122 h114 l-57,-62 Z" fill="#2E7D6B"/><path d="M557,60 v-16" stroke="#B9822F" stroke-width="6"/><path d="M556,20 a14,14 0 1 0 10,22 a11,11 0 1 1 -10,-22 Z" fill="#F2C14E"/><path d="M356,300 L510,150" stroke="#7E4E2B" stroke-width="11" stroke-linecap="round"/>' + "".join(f'<path d="M{364 + i * 32},{334 - i * 32} v-38" stroke="#7E4E2B" stroke-width="7"/>' for i in range(5))
    return svg(g)


def chicken():
    """A roast chicken and loaves on a table; an open door and a begging bowl."""
    g = '<rect width="640" height="480" fill="#EBD9B4"/><rect x="430" y="70" width="160" height="290" fill="#BFDDEE"/><path d="M430,290 q80,-30 160,0 v70 h-160 Z" fill="#DCC08C"/><path d="M590,70 l44,-26 V392 l-44,-32 Z" fill="#7E4E2B"/><path d="M420,60 h180 v14 h-166 V360 h-14 Z" fill="#9A6A3C"/><rect y="360" width="640" height="120" fill="#C9A265"/>'
    g += '<path d="M466,392 h84 q-6,44 -42,44 q-36,0 -42,-44 Z" fill="#8A5E33"/><ellipse cx="508" cy="392" rx="42" ry="11" fill="#5E3416"/><path d="M30,320 H380 V346 H30 Z" fill="#9A5A2B"/><path d="M60,346 V460 M350,346 V460" stroke="#7E4320" stroke-width="18"/>'
    g += '<ellipse cx="180" cy="316" rx="126" ry="20" fill="#FFFDF6"/><path d="M84,300 Q80,214 168,208 Q262,206 272,276 Q274,306 236,310 H110 Q88,310 84,300 Z" fill="#C8752E"/><path d="M104,262 Q120,222 168,222" stroke="#E6A25A" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M196,300 Q188,256 232,252 Q262,258 250,284 L290,258" stroke="#A3561E" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="296" cy="252" r="11" fill="#FFF8E6"/><circle cx="298" cy="266" r="9" fill="#FFF8E6"/>'
    return svg(g + '<ellipse cx="334" cy="308" rx="48" ry="16" fill="#D9A45E"/><ellipse cx="330" cy="292" rx="46" ry="16" fill="#E8BE7E"/><path d="M306,290 q12,-8 24,0 M334,296 q12,-8 22,-2" stroke="#C28A45" stroke-width="4" fill="none"/>')


def dawn():
    """A red dawn behind a great mosque with two minarets."""
    g = '<defs><linearGradient id="a" x2="0" y2="1"><stop stop-color="#3B3F77"/><stop offset=".55" stop-color="#E2725B"/><stop offset="1" stop-color="#FBD38A"/></linearGradient></defs><rect width="640" height="480" fill="url(#a)"/><circle cx="320" cy="330" r="110" fill="#FFE6A0"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#FFF3CF"/>' for x, y in ((60, 50), (180, 90), (420, 50), (580, 100), (300, 40)))
    for x in (110, 502):
        g += f'<rect x="{x}" y="130" width="28" height="270" fill="#4A3350"/><rect x="{x - 10}" y="210" width="48" height="12" fill="#4A3350"/><path d="M{x - 6},130 h40 l-20,-54 Z" fill="#4A3350"/>'
    g += '<path d="M180,290 Q190,190 320,160 Q450,190 460,290 Z" fill="#4A3350"/><path d="M320,160 v-34" stroke="#4A3350" stroke-width="8"/><rect x="60" y="286" width="520" height="140" fill="#4A3350"/>' + "".join(f'<path d="M{x},426 v-70 q22,-36 44,0 v70 Z" fill="#FFD98A"/>' for x in (90, 158, 226, 298, 370, 438, 506)) + '<rect y="424" width="640" height="56" fill="#2E2238"/>'
    return svg(g)


def uhud():
    """A long red-brown mountain over a plain with simple earth graves behind a low wall."""
    g = sky("#BFDCEB", "#F8EAD0") + cloud(120, 70, .8) + '<path d="M0,300 L60,210 L130,240 L210,130 L290,180 L360,110 L450,190 L520,150 L640,270 V330 H0 Z" fill="#A5583A"/><path d="M210,130 L240,230 L180,300 H300 L290,180 Z M360,110 L390,220 L340,300 H470 L450,190 Z" fill="#8A4430"/><path d="M0,300 Q320,270 640,300 V480 H0 Z" fill="#E1C38D"/>'
    g += '<path d="M90,350 H550 V370 H90 Z" fill="#F4E6C6"/><path d="M90,370 H110 V446 H90 Z M530,370 H550 V446 H530 Z" fill="#E6D3A8"/>'
    for x, y in ((180, 400), (300, 396), (420, 402), (240, 440), (370, 440)):
        g += f'<ellipse cx="{x}" cy="{y}" rx="44" ry="11" fill="#B98D5A"/><path d="M{x - 42},{y} q-4,-16 8,-16 q8,4 8,16 Z" fill="#7F7368"/>'
    return svg(g + palm(600, 440, .9) + palm(36, 450, .8))


M = {"u12_friends": two(park(), "man2", "man5", "talk", "stand"), "u12_list": listing(), "u12_five": five(), "u12_class": empty_class(), "u12_minbar": minbar(), "u12_chicken": chicken(), "u12_talk": one(classroom(), "teen2", "talk"), "u12_kaaba": svg(kaaba_scene()), "u12_dawn": dawn(), "u12_uhud": uhud()}
