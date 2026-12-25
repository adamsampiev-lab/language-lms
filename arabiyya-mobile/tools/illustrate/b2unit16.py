"""Level 2, Unit 16 (Energy): one illustration for every picture id u16_* in public/content/b2/b2u16.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, RED, T_, card, person, room, sky, svg
from weather import cloud, sun
from b2unit4 import light
from b2unit7 import table

CAST.update({
    "father16": dict(g="m", skin="m", top="thobe", cloth="#FBF7EC", hair="black", beard="full", head="cap"),
    "mother16": dict(g="f", skin="m", top="abaya", cloth="#5B4E7A", hijab="#8E7FB0"),
    "hassan16": dict(g="m", skin="m", top="shirt", cloth="#2F5D8A", hair="black", beard="short"),
    "imad16": dict(g="m", skin="t", top="shirt", cloth="#7A5534", hair="brown", beard="full"),
})
BOLT = '<path d="M10,-60 L-34,8 L-4,8 L-14,60 L34,-14 L4,-14 Z" fill="#F4C542" stroke="#C98A1E" stroke-width="5" stroke-linejoin="round"/>'
at = lambda x, y, s, body: f'<g transform="translate({x},{y}) scale({s})">{body}</g>'


def paper(bars=((-52, 60, "#2E8B57"), (0, 130, RED))):
    """A bill: a lightning bolt on top, lines, two bars (last month and this month)."""
    g = '<rect x="-110" y="-150" width="220" height="300" rx="10" fill="#FFFDF6" stroke="#C9C1B0" stroke-width="5"/><rect x="-110" y="-150" width="220" height="56" rx="10" fill="#2F7F8A"/>' + at(-76, -122, .36, BOLT) + "".join(f'<rect x="{x}" y="-76" width="{w}" height="9" rx="4" fill="#C9C1B0"/>' for x, w in ((-90, 80), (10, 70)))
    return g + '<path d="M-90,120 L90,120" stroke="#8E8674" stroke-width="5"/>' + "".join(f'<rect x="{x}" y="{118 - h}" width="42" height="{h}" fill="{c}"/>' for x, h, c in bars)


def d1():
    """Father and mother at home; the lamp, the television and the fan are on, the bill lies on the table."""
    g = room("living") + '<rect x="250" y="70" width="150" height="120" fill="#F3E9E1"/><path d="M320,0 L320,60" stroke="#5E5648" stroke-width="5"/><circle cx="320" cy="96" r="66" fill="#F9E29A" opacity=".6"/><path d="M286,92 Q288,56 320,56 Q352,56 354,92 Z" fill="#C9783B"/><circle cx="320" cy="96" r="15" fill="#FFF3B8"/>'
    g += '<rect x="228" y="168" width="184" height="112" rx="8" fill="#2A2F36"/><rect x="238" y="178" width="164" height="92" fill="#6FB4E0"/><circle cx="364" cy="202" r="15" fill="#F4C542"/><path d="M238,246 Q300,212 402,250 L402,270 L238,270 Z" fill="#79AC52"/>'
    return svg(g + person("father16", 128, 500, 1.0, "talk", 1, turn=1) + person("mother16", 522, 500, 1.0, "stand", -1, turn=-1) + '<rect x="222" y="400" width="196" height="16" rx="6" fill="#8A5A33"/><path d="M242,416 L238,480 M398,416 L402,480" stroke="#6E4526" stroke-width="12"/>' + at(320, 356, .3, paper()))


def bill():
    g = '<rect width="640" height="480" fill="#EADFC8"/><circle cx="320" cy="240" r="210" fill="#F6EEDC"/>'
    return svg(g + at(210, 240, 1.0, paper(((-52, 110, RED), (12, 160, RED)))) + at(440, 240, 1.0, paper(((-52, 160, RED), (12, 50, "#2E8B57")))) + '<path d="M300,440 L356,440 M340,424 L358,440 L340,456" stroke="#7A5534" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def lamp():
    g = '<rect width="640" height="480" fill="#2F3A56"/><circle cx="320" cy="210" r="200" fill="#F4C542" opacity=".16"/><circle cx="320" cy="210" r="150" fill="#F4C542" opacity=".22"/>'
    g += '<path d="M262,300 Q262,268 236,240 Q214,150 268,116 Q320,86 372,116 Q426,150 404,240 Q378,268 378,300 Z" fill="#FFF3B8" stroke="#E8B93A" stroke-width="7"/><path d="M296,300 L284,210 L304,230 L320,204 L336,230 L356,210 L344,300" stroke="#C98A1E" stroke-width="6" fill="none" stroke-linejoin="round"/>'
    g += "".join(f'<rect x="{266 + k * 3}" y="{304 + k * 22}" width="{108 - k * 6}" height="18" rx="8" fill="{"#9AA3AD" if k % 2 else "#C7CDD3"}"/>' for k in range(4)) + '<path d="M292,392 L348,392 L334,410 L306,410 Z" fill="#4A4F57"/>'
    return svg(g)


def radio():
    g = '<rect width="640" height="480" fill="#F0E2C4"/>' + table(400) + '<path d="M452,160 L540,50" stroke="#9AA3AD" stroke-width="8" stroke-linecap="round"/><circle cx="540" cy="50" r="9" fill="#C7CDD3"/><path d="M230,158 Q230,112 280,112 L360,112 Q410,112 410,158" stroke="#5E3A1E" stroke-width="14" fill="none"/><rect x="140" y="156" width="360" height="236" rx="26" fill="#A0523C"/><rect x="158" y="174" width="324" height="200" rx="16" fill="#C7734F"/><circle cx="244" cy="282" r="72" fill="#4A3A2A"/>'
    g += "".join(f'<circle cx="244" cy="282" r="{r}" fill="none" stroke="#8E7446" stroke-width="5"/>' for r in (56, 38, 18)) + '<rect x="336" y="196" width="130" height="58" rx="8" fill="#FFF3B8"/><path d="M350,240 L452,240 M360,240 v-14 M380,240 v-20 M400,240 v-14 M420,240 v-20 M440,240 v-14" stroke="#7A5534" stroke-width="4"/><path d="M392,206 L392,248" stroke="#C8323C" stroke-width="5"/>'
    return svg(g + "".join(f'<circle cx="{x}" cy="314" r="25" fill="#5E3A1E"/><path d="M{x},314 L{x + 10},298" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>' for x in (366, 436)))


def blender():
    g = '<rect width="640" height="480" fill="#DDECE6"/>' + table(410) + '<path d="M246,96 L394,96 L372,290 L268,290 Z" fill="#CFE6F2" stroke="#8FB4C6" stroke-width="7"/><path d="M256,160 Q320,146 386,160 L371,284 L269,284 Z" fill="#E8893A"/><path d="M390,122 Q446,128 436,196 Q428,240 380,244" stroke="#8FB4C6" stroke-width="13" fill="none"/><rect x="234" y="74" width="172" height="26" rx="10" fill="#4A4F57"/>'
    g += '<path d="M262,290 L378,290 L400,404 L240,404 Z" fill="#2F7F8A"/><circle cx="320" cy="352" r="24" fill="#FFFDF6"/><path d="M320,352 L332,336" stroke="#C8323C" stroke-width="6" stroke-linecap="round"/><path d="M288,282 L352,282 M320,284 L320,264 M306,262 L334,262" stroke="#6E7680" stroke-width="7" stroke-linecap="round"/>'
    return svg(g + "".join(f'<circle cx="{x}" cy="{y}" r="38" fill="#E8893A"/><path d="M{x},{y - 38} q12,-18 26,-12" stroke="#4E8240" stroke-width="7" fill="none"/>' for x, y in ((130, 374), (510, 374))) + '<path d="M472,374 A38,38 0 0 1 548,374 Z" fill="#F4B45E"/>')


def washer():
    g = '<rect width="640" height="480" fill="#D6E8F0"/><rect y="416" width="640" height="64" fill="#A9BFC9"/><rect x="178" y="50" width="284" height="380" rx="18" fill="#FFFDF6" stroke="#C7CDD3" stroke-width="6"/><rect x="178" y="50" width="284" height="66" rx="18" fill="#E4E8EB"/><circle cx="420" cy="84" r="20" fill="#6E7680"/><rect x="202" y="70" width="96" height="28" rx="6" fill="#BFC7CD"/><rect x="318" y="74" width="56" height="20" rx="4" fill="#2E7D6B"/>'
    g += '<circle cx="320" cy="260" r="112" fill="#C7CDD3"/><circle cx="320" cy="260" r="90" fill="#5E9FBE"/><path d="M234,262 Q280,230 320,262 T406,262 A90,90 0 0 1 234,262 Z" fill="#BFE3F5"/><path d="M262,300 Q290,262 322,296 Q350,326 330,340 Q280,340 262,300 Z" fill="#C8323C"/><path d="M330,240 Q376,236 380,280 Q352,300 330,276 Z" fill="#F4C542"/>'
    return svg(g + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" opacity=".8"/>' for x, y, r in ((276, 226, 12), (356, 212, 9), (300, 206, 7), (384, 256, 8))))


def vacuum():
    g = room("living") + '<rect x="60" y="388" width="520" height="80" rx="14" fill="#A0523C"/><rect x="80" y="402" width="480" height="52" rx="8" fill="none" stroke="#F0E2C4" stroke-width="6"/><path d="M240,330 Q300,190 420,230 Q470,250 462,300" stroke="#4A4F57" stroke-width="18" fill="none"/><path d="M462,250 L512,400" stroke="#9AA3AD" stroke-width="15" stroke-linecap="round"/><path d="M462,422 Q470,396 512,396 L566,404 Q576,410 574,424 Z" fill="#2A2F36"/>'
    g += '<path d="M90,400 Q84,310 160,300 L230,300 Q286,306 284,400 Z" fill="#C8323C"/><path d="M118,350 Q124,320 164,318 L220,318" stroke="#F0A0A0" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M160,300 Q190,268 224,300" stroke="#2A2F36" stroke-width="12" fill="none"/><circle cx="130" cy="402" r="30" fill="#2A2F36"/><circle cx="130" cy="402" r="13" fill="#9AA3AD"/><circle cx="256" cy="410" r="20" fill="#2A2F36"/>'
    return svg(g)


def sea():
    """The coast: a river from the mountains, a desert and a desalination plant with tanks and a pipe into the sea."""
    g = sky("#8EC3EA", "#EAF4FA") + sun(560, 80, 40, False) + '<path d="M0,250 L90,170 L170,230 L250,160 L340,246 L640,240 L640,480 L0,480 Z" fill="#D9B679"/><path d="M0,330 Q200,300 380,350 T640,340 L640,480 L0,480 Z" fill="#3F8FB8"/><path d="M168,232 Q200,262 160,286 Q130,306 190,328 L250,330 Q196,300 214,280 Q236,252 180,230 Z" fill="#6FB4E0"/>'
    for x in (350, 430): g += f'<rect x="{x}" y="216" width="68" height="84" fill="#F7F3EA"/><ellipse cx="{x + 34}" cy="216" rx="34" ry="11" fill="#C7CDD3"/><path d="M{x + 34},240 q16,22 0,34 q-16,-12 0,-34 Z" fill="#3F8FB8"/>'
    g += '<rect x="508" y="230" width="98" height="78" fill="#E8D7B4"/><rect x="522" y="248" width="24" height="22" fill="#5E9FBE"/><rect x="564" y="248" width="24" height="22" fill="#5E9FBE"/><path d="M340,302 L620,302" stroke="#9A7B4A" stroke-width="10"/><path d="M536,304 L536,350 Q536,372 514,372 L470,372" stroke="#6E7680" stroke-width="17" fill="none"/>'
    return svg(g + "".join(f'<path d="M{x},{y} q20,-11 40,0 t40,0" stroke="#BFE3F5" stroke-width="6" fill="none"/>' for x, y in ((60, 390), (230, 430), (360, 398), (520, 440), (120, 450))))


def pump_jack(x, y, s):
    return at(x, y, s, '<rect x="-120" y="0" width="250" height="16" fill="#5E5648"/><path d="M-34,0 L4,-150 L44,0 M-20,-52 L30,-52" stroke="#2F5D7A" stroke-width="14" fill="none" stroke-linejoin="round"/><g transform="rotate(-10 4 -150)"><rect x="-120" y="-162" width="250" height="24" rx="6" fill="#C8323C"/><path d="M-120,-196 Q-160,-150 -120,-104 Z" fill="#C8323C"/></g><path d="M-142,-108 L-142,0" stroke="#2A2620" stroke-width="6"/><rect x="-160" y="-22" width="36" height="24" fill="#4A4F57"/><circle cx="104" cy="-44" r="36" fill="#4A4F57"/><circle cx="104" cy="-44" r="12" fill="#C7CDD3"/><path d="M118,-60 L122,-168" stroke="#4A4F57" stroke-width="10"/>')


def oil():
    g = sky("#F2B36B", "#FBE9C9") + sun(120, 110, 44, False) + '<path d="M0,330 Q160,300 330,330 T640,316 L640,480 L0,480 Z" fill="#C99A5B"/>'
    g += '<path d="M540,330 L566,110 L592,330 M548,270 L586,240 M584,270 L550,220 M552,210 L580,180" stroke="#4A4F57" stroke-width="7" fill="none"/>'
    return svg(g + pump_jack(420, 346, .55) + pump_jack(240, 420, 1.05))


def truck():
    g = sky("#8EC3EA", "#EAF4FA") + cloud(140, 80, .9) + '<path d="M0,320 Q200,270 640,310 L640,400 L0,400 Z" fill="#8DBE62"/><rect y="384" width="640" height="96" fill="#6E6A60"/><path d="M0,436 L640,436" stroke="#F4E9CF" stroke-width="7" stroke-dasharray="46 30"/>'
    g += '<rect x="50" y="200" width="360" height="180" rx="8" fill="#F7F3EA"/><path d="M50,282 L410,282" stroke="#C9783B" stroke-width="26"/><path d="M420,240 L510,240 L560,312 L580,322 L580,384 L420,384 Z" fill="#C8323C"/><path d="M444,258 L502,258 L538,312 L444,312 Z" fill="#BFDDEB"/><rect x="40" y="378" width="546" height="16" fill="#4A4F57"/><rect x="566" y="336" width="18" height="18" rx="5" fill="#F4C542"/>'
    return svg(g + "".join(f'<circle cx="{x}" cy="398" r="33" fill="#2A2620"/><circle cx="{x}" cy="398" r="14" fill="#9AA3AD"/>' for x in (120, 196, 500)))


def station(x=0):
    """The pump of a petrol station."""
    return '<rect x="-74" y="-240" width="148" height="244" rx="14" fill="#C8323C"/><rect x="-54" y="-218" width="108" height="66" rx="6" fill="#DCEFD8"/>' + T_(0, -174, "٩٥", 40, "#2A2620") + '<path d="M0,-124 q26,38 0,58 q-26,-20 0,-58 Z" fill="#F4C542"/><rect x="-90" y="0" width="180" height="18" rx="6" fill="#5E5648"/><path d="M74,-180 Q128,-176 124,-100 Q120,-30 150,-40 Q172,-50 164,-130" stroke="#2A2620" stroke-width="11" fill="none"/><path d="M150,-164 L176,-164 L176,-126 L156,-126 Z M150,-164 L120,-184" stroke="#4A4F57" stroke-width="11" fill="#4A4F57" stroke-linecap="round"/>'


def pump():
    g = sky("#BFE0F2", "#F3EBD8") + '<rect x="40" y="70" width="560" height="54" rx="8" fill="#2F7F8A"/>' + T_(320, 109, "مَحَطَّةُ الوَقودِ", 34, "#FFFFFF") + '<rect x="80" y="124" width="24" height="270" fill="#C7CDD3"/><rect x="536" y="124" width="24" height="270" fill="#C7CDD3"/><rect y="390" width="640" height="90" fill="#A89E8C"/>'
    return svg(g + at(210, 392, .92, station()) + at(440, 392, .92, station()))


def price():
    """The price of oil climbs: a graph with a barrel."""
    g = card() + '<path d="M90,70 L90,400 L570,400" stroke="#7A5534" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + "".join(f'<rect x="{x}" y="{400 - h}" width="50" height="{h - 5}" fill="#E8D7B4"/>' for x, h in ((130, 70), (210, 120), (290, 100), (370, 190)))
    g += f'<path d="M120,340 L190,290 L250,312 L330,220 L390,244 L520,92" stroke="{RED}" stroke-width="13" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M536,70 L538,132 L486,98 Z" fill="{RED}"/>'
    return svg(g + '<path d="M450,270 L450,390 Q500,412 550,390 L550,270 Z" fill="#2A2F36"/><ellipse cx="500" cy="270" rx="50" ry="15" fill="#6E7680"/><path d="M450,310 Q500,330 550,310 M450,350 Q500,370 550,350" stroke="#6E7680" stroke-width="5" fill="none"/><path d="M500,322 q17,24 0,38 q-17,-14 0,-38 Z" fill="#F4C542"/>')


def cells(x, y, w, h, n=5, m=3):
    """A solar panel seen at an angle."""
    k = w * .16
    g = f'<path d="M{x + k},{y} L{x + w - k},{y} L{x + w},{y + h} L{x},{y + h} Z" fill="#2F4F8A" stroke="#C7CDD3" stroke-width="8" stroke-linejoin="round"/>'
    g += "".join(f'<path d="M{x + k + (w - 2 * k) * i / n},{y} L{x + w * i / n},{y + h}" stroke="#9FB8E0" stroke-width="3"/>' for i in range(1, n))
    return g + "".join(f'<path d="M{x + k * (1 - j / m)},{y + h * j / m} L{x + w - k * (1 - j / m)},{y + h * j / m}" stroke="#9FB8E0" stroke-width="3"/>' for j in range(1, m))


def solar():
    """Rows of panels in the sunny desert."""
    g = sky("#7FBEE6", "#FBE9C9") + "".join(f'<path d="M320,110 L{320 + dx},{110 + dy}" stroke="#F4C542" stroke-width="9" stroke-linecap="round" opacity=".8"/>' for dx, dy in ((-130, 0), (130, 0), (-104, 62), (104, 62), (-104, -62), (104, -62), (0, 112))) + sun(320, 110, 56, False)
    g += '<path d="M0,280 Q160,240 330,276 T640,262 L640,480 L0,480 Z" fill="#E0B978"/>' + "".join(f'<path d="M{x},{y} L{x},{y + 40}" stroke="#6E7680" stroke-width="10"/>' for x, y in ((130, 330), (320, 330), (510, 330), (170, 440), (470, 440)))
    return svg(g + cells(50, 268, 160, 66) + cells(240, 268, 160, 66) + cells(430, 268, 160, 66) + cells(40, 350, 260, 96) + cells(340, 350, 260, 96))


def panel():
    """A panel on the roof of a house."""
    g = sky("#8EC3EA", "#EAF4FA") + sun(552, 82, 46, False) + '<rect x="110" y="270" width="420" height="190" fill="#F0E2C4"/><path d="M50,280 L170,110 L470,110 L590,280 Z" fill="#A0523C"/><rect x="286" y="330" width="70" height="130" fill="#7A5534"/><rect x="156" y="320" width="76" height="66" fill="#BFDDEB"/><rect x="412" y="320" width="76" height="66" fill="#BFDDEB"/><rect y="452" width="640" height="28" fill="#8DBE62"/>'
    return svg(g + cells(150, 132, 340, 124, 6, 3))


def coal():
    g = sky("#C9D3DC", "#EFE9DC") + '<rect y="380" width="640" height="100" fill="#A38B5C"/><path d="M90,410 L150,290 L230,230 L300,150 L360,170 L430,240 L500,300 L560,410 Z" fill="#23262B"/>'
    for x, y, r in ((160, 370, 44), (250, 350, 52), (340, 370, 48), (430, 360, 50), (500, 384, 36), (240, 270, 40), (320, 270, 46), (400, 284, 38), (320, 190, 34)):
        g += f'<path d="M{x - r},{y} L{x - r * .5},{y - r * .8} L{x + r * .4},{y - r * .9} L{x + r},{y - r * .1} L{x + r * .6},{y + r * .7} L{x - r * .6},{y + r * .7} Z" fill="#3A3F47" stroke="#15171A" stroke-width="4"/><path d="M{x - r * .5},{y - r * .8} L{x},{y - r * .1} L{x + r * .4},{y - r * .9} Z" fill="#5E656C"/>'
    return svg(g)


def d2():
    """Two friends talk beside a petrol station."""
    g = sky("#BFE0F2", "#F3EBD8") + '<rect x="190" y="90" width="260" height="40" rx="8" fill="#2F7F8A"/>' + T_(320, 119, "الوَقودُ", 28, "#FFFFFF") + '<rect x="206" y="130" width="16" height="250" fill="#C7CDD3"/><rect x="418" y="130" width="16" height="250" fill="#C7CDD3"/><rect y="378" width="640" height="102" fill="#C9C1B0"/>' + at(300, 382, .74, station())
    return svg(g + person("hassan16", 112, 500, 1.0, "talk", 1, turn=1) + person("imad16", 530, 500, 1.0, "stand", -1, turn=-1))


M = {"u16_" + f.__name__: f() for f in (d1, bill, lamp, radio, blender, washer, vacuum, sea, oil, truck, pump, price, solar, panel, coal, d2)}
