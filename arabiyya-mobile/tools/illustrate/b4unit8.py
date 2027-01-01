"""Level 4, Unit 8: pictures u8_*."""
from b3kit import *
from b2unit7 import radio
from b2unit9 import plane
from hajj import lantern


def prize():
    """A gold medal with a ribbon, a certificate and laurel leaves."""
    g = '<rect width="640" height="480" fill="#1F4E46"/><circle cx="320" cy="250" r="230" fill="#2E6B57"/><path d="M250,20 h60 l40,170 h-60 Z" fill="#8C3B4E"/><path d="M390,20 h-60 l-40,170 h60 Z" fill="#B8475E"/>'
    for s in (1, -1):
        g += "".join(f'<path d="M0,0 q26,-30 64,-16 q-24,32 -64,16 Z" fill="#9CC077" transform="translate({320 + s * x},{y}) scale({s},1) rotate({r})"/>' for x, y, r in ((130, 400, 10), (160, 350, -20), (176, 296, -45), (176, 240, -65), (160, 186, -85)))
    return svg(g + '<circle cx="320" cy="290" r="122" fill="#C98A2E"/><circle cx="320" cy="290" r="108" fill="#F2C14E"/><circle cx="320" cy="290" r="84" fill="none" stroke="#C98A2E" stroke-width="6"/><path d="M320,226 l19,40 l44,6 l-32,30 l8,44 l-39,-21 l-39,21 l8,-44 l-32,-30 l44,-6 Z" fill="#FFF3C9" stroke="#C98A2E" stroke-width="4" stroke-linejoin="round"/>')


def books():
    """A scholar's desk: a pile of old books, an open one, an ink pot with a pen."""
    g = '<rect width="640" height="480" fill="#EBDCC0"/><rect y="0" width="640" height="210" fill="#8A5A34"/>'
    for r in range(2):
        x = 16
        for i in range(17):
            w, c = (30, 38, 26, 34)[(i + r) % 4], ("#2E6B57", "#8C3B4E", "#2F5D8A", "#C98A2E", "#5B4E7A")[(i * 2 + r) % 5]
            h = (78, 70, 84, 74)[(i * 3 + r) % 4]
            if x + w > 626: break
            g += f'<rect x="{x}" y="{96 + r * 102 - h}" width="{w}" height="{h}" rx="3" fill="{c}"/><rect x="{x}" y="{96 + r * 102 - h + 14}" width="{w}" height="6" fill="#F2D48A"/>'
            x += w + 4
        g += f'<rect y="{96 + r * 102}" width="640" height="12" fill="#6B4326"/>'
    g += '<rect y="390" width="640" height="90" fill="#9A6A3C"/><rect y="390" width="640" height="12" fill="#7E4E2B"/>'
    for i, (w, c) in enumerate(((190, "#2F5D8A"), (170, "#8C3B4E"), (180, "#2E6B57"), (150, "#C98A2E"))):
        g += f'<rect x="{130 - w / 2}" y="{352 - i * 38}" width="{w}" height="38" rx="6" fill="{c}"/><rect x="{130 - w / 2 + 14}" y="{359 - i * 38}" width="{w - 14}" height="24" fill="#FFF8E6"/>'
    g += '<path d="M400,412 Q330,366 252,386 V290 Q330,270 400,314 Q470,270 548,290 V386 Q470,366 400,412 Z" fill="#8C3B4E"/><path d="M400,398 Q332,354 262,372 V280 Q332,262 400,304 Z M400,398 Q468,354 538,372 V280 Q468,262 400,304 Z" fill="#FFF8E6"/>' + "".join(f'<path d="M280,{302 + i * 18} Q330,{294 + i * 18} 382,{324 + i * 18} M520,{302 + i * 18} Q470,{294 + i * 18} 418,{324 + i * 18}" stroke="#B59B6C" stroke-width="5" fill="none"/>' for i in range(4))
    return svg(g + '<path d="M566,390 v-34 q0,-10 12,-12 v-12 h28 v12 q12,2 12,12 v34 Z" fill="#2B3A55"/><path d="M592,334 Q600,260 632,214 Q624,280 600,334 Z" fill="#FFFFFF" stroke="#C9BFA8" stroke-width="3"/>')


def travel():
    """A passenger plane leaves, a small town stays behind."""
    g = sky("#BFDDEE", "#F6E9CE") + cloud(120, 90, .8) + cloud(540, 60, .7) + cloud(70, 260, .6)
    g += "".join(f'<rect x="{x}" y="{400 - h}" width="{w}" height="{h}" fill="{c}"/>' + "".join(f'<rect x="{x + 10 + i * 22}" y="{414 - h + j * 30}" width="11" height="15" rx="2" fill="#FFF3C9"/>' for i in range((w - 10) // 22) for j in range((h - 20) // 30)) for x, w, h, c in ((10, 80, 100, "#D2A77E"), (100, 64, 140, "#C48F66"), (176, 90, 84, "#DDB68F"), (284, 64, 120, "#C99B72"), (360, 90, 90, "#D2A77E"), (466, 60, 130, "#BF8A60"), (540, 90, 96, "#DDB68F")))
    return svg(g + '<rect y="398" width="640" height="82" fill="#B7A888"/><path d="M0,440 H640" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="40 26"/>' + '<g transform="rotate(-14 330 200)">' + plane(330, 200, 1.25) + '</g>')


def lab8():
    """A laboratory table: a microscope, flasks, a plan on the wall."""
    g = '<rect width="640" height="480" fill="#E3EEF2"/><rect x="60" y="40" width="230" height="140" rx="8" fill="#FFFFFF" stroke="#9AB2BF" stroke-width="6"/><path d="M84,150 L130,112 L170,128 L220,76 L264,92" fill="none" stroke="#2E7D6B" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M84,158 H266" stroke="#9AB2BF" stroke-width="5"/><rect x="360" y="60" width="230" height="14" fill="#9A6A3C"/>'
    g += "".join(f'<rect x="{x}" y="{60 - h}" width="{w}" height="{h}" rx="5" fill="{c}"/>' for x, w, h, c in ((376, 30, 40, "#8C3B4E"), (414, 24, 46, "#2F5D8A"), (446, 34, 36, "#D4A437"), (500, 26, 44, "#2E6B57"), (536, 36, 38, "#5B4E7A")))
    g += '<rect y="384" width="640" height="96" fill="#C9D6DC"/><rect y="384" width="640" height="14" fill="#A9BCC6"/>'
    g += '<path d="M250,384 h170 v-16 q0,-10 -12,-10 h-26 q44,-44 24,-110 q-8,-28 -32,-44 l-18,24 q36,38 14,90 q-8,20 -26,40 h-82 q-12,0 -12,10 Z" fill="#3A4656"/><rect x="250" y="306" width="96" height="14" rx="4" fill="#3A4656"/><g transform="rotate(24 330 210)"><rect x="304" y="150" width="44" height="116" rx="8" fill="#5E7186"/><rect x="311" y="120" width="30" height="36" rx="5" fill="#2B3646"/><rect x="314" y="262" width="24" height="26" rx="4" fill="#D4A437"/></g><circle cx="384" cy="268" r="16" fill="#D4A437"/>'
    g += '<path d="M110,384 l36,-92 v-48 h34 v48 l36,92 Z" fill="#FFFFFF" opacity=".75"/><path d="M110,384 l20,-50 h66 l20,50 Z" fill="#4E9AC7"/><path d="M110,384 l36,-92 v-48 h34 v48 l36,92 Z" fill="none" stroke="#7E97A4" stroke-width="5"/><circle cx="520" cy="336" r="48" fill="#FFFFFF" opacity=".75"/><path d="M474,346 a48,48 0 0 0 92,0 Z" fill="#E58FA3"/><path d="M506,290 v-50 h28 v50 a48,48 0 1 1 -28,0 Z" fill="none" stroke="#7E97A4" stroke-width="5"/>'
    return svg(g)


CAST["trav1"] = dict(g="m", skin="l", top="shirt", cloth="#2F5D8A", hair="brown", beard="short")
CAST["trav2"] = dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="short")


def cabin():
    """Two neighbours in a plane at sunset: dates on the folding table."""
    g = '<rect width="640" height="480" fill="#E4E9EC"/><rect y="0" width="640" height="52" fill="#C7D0D6"/><rect y="52" width="640" height="8" fill="#AEBAC2"/>'
    g += "".join(f'<rect x="{x}" y="92" width="104" height="140" rx="44" fill="#FFFFFF" stroke="#B4C0C8" stroke-width="6"/><rect x="{x + 14}" y="106" width="76" height="112" rx="34" fill="#F3A765"/><path d="M{x + 14},176 q38,-22 76,0 v8 q0,34 -34,34 h-8 q-34,0 -34,-34 Z" fill="#FBE0B4"/><circle cx="{x + 52}" cy="160" r="15" fill="#FFF0C4"/>' for x in (268, 36, 500))
    g += "".join(f'<path d="M{x},480 V250 Q{x},190 {x + 60},190 H{x + 150} Q{x + 210},190 {x + 210},250 V480 Z" fill="#3F6E8C"/><rect x="{x + 40}" y="176" width="130" height="66" rx="20" fill="#5687A4"/>' for x in (48, 382))
    f = '<rect x="236" y="400" width="172" height="14" rx="6" fill="#B4C0C8"/><path d="M262,400 q0,-34 60,-34 q60,0 60,34 Z" fill="#C98A4E"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="8" fill="#6B3A1E"/>' for x, y in ((292, 364), (316, 358), (342, 360), (304, 352), (330, 348)))
    return two(g, "trav2", "trav1", "talk", "stand", front=f)


def lamp():
    """A poor room at night: a bowl of food on a mat, the lamp is out."""
    g = '<rect width="640" height="480" fill="#3B3550"/><rect y="350" width="640" height="130" fill="#54443F"/><path d="M420,60 h120 v130 h-120 Z" fill="#1E2A4A" stroke="#6B5A50" stroke-width="12"/><path d="M500,92 a30,30 0 1 0 18,52 a36,36 0 0 1 -18,-52 Z" fill="#F8E4A8"/><circle cx="446" cy="90" r="4" fill="#F8E4A8"/><circle cx="452" cy="160" r="3" fill="#F8E4A8"/><path d="M420,190 L300,480 H560 L540,190 Z" fill="#8FA0D0" opacity=".16"/>'
    g += '<ellipse cx="320" cy="420" rx="230" ry="44" fill="#8C4B4E"/><ellipse cx="320" cy="420" rx="200" ry="34" fill="none" stroke="#D4A437" stroke-width="5" stroke-dasharray="18 10"/>'
    g += '<path d="M210,350 H430 Q424,420 320,420 Q216,420 210,350 Z" fill="#B9783C"/><ellipse cx="320" cy="350" rx="110" ry="24" fill="#8A5A2E"/><path d="M250,350 Q270,318 320,318 Q370,318 390,350 Q320,368 250,350 Z" fill="#E6C48E"/><path d="M276,340 l24,-10 M316,332 l28,6 M340,346 l24,-6" stroke="#B98A4E" stroke-width="6" stroke-linecap="round"/>'
    g += '<path d="M60,300 h110 v14 H60 Z" fill="#7E5A44"/><path d="M76,300 q-4,-34 40,-34 q30,0 48,-14 q2,40 -22,48 Z" fill="#C98A4E"/><ellipse cx="104" cy="268" rx="14" ry="6" fill="#8A5A2E"/><path d="M164,250 q-14,-22 4,-40 q16,-20 0,-44" fill="none" stroke="#B9B2C8" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
    return svg(g)


MARKET = sky("#CFE6F2", "#F3EBD8") + '<rect y="330" width="640" height="150" fill="#DCC08C"/><rect x="0" y="130" width="210" height="220" fill="#D9A877"/><path d="M60,350 V230 q45,-60 90,0 V350 Z" fill="#8A5A34"/><rect x="430" y="100" width="210" height="250" fill="#CF9A68"/><path d="M490,350 V220 q45,-60 90,0 V350 Z" fill="#8A5A34"/>' + palm(320, 350, 1.1)
M = {"u8_prize": prize(), "u8_books": books(), "u8_radio": radio(), "u8_travel": travel(), "u8_lab": lab8(), "u8_talk": two(room(), "old1", "teen1", "talk", "stand"), "u8_plane": cabin(), "u8_advice": two(MARKET, "arab1", "arab2", "talk", "stand"), "u8_lamp": lamp()}
