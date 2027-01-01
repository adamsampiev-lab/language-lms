"""Level 2, Unit 14 (Safety): one illustration for every picture id u14_* in public/content/b2/b2u14.json."""
import sys; sys.path.insert(0, '.')
from health import CAST, GOLD, T_, person, room, sky, svg
from home import palm, sofa
from holiday import sack
from weather import cloud, leafy_tree, sun
from b2unit1 import LONG
from b2unit4 import tower
from b2unit7 import table
from b2unit9 import globe, plane
from b2unit10 import street

CAST.update({
    "faysal14": dict(g="m", skin="m", top="thobe", cloth="#D9C8A6", hair="black", beard="short", head="cap"),
    "jafar14": dict(g="m", skin="t", top="shirt", cloth="#2F7F8A", hair="black", beard="short"),
    "salah14": dict(g="m", skin="l", top="shirt", cloth="#C9783B", hair="brown", beard="none"),
    "masud14": dict(g="m", skin="d", top="shirt", cloth="#5B4E7A", hair="black", beard="short"),
    "ziyad14": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="full", head="cap"),
    "hammam14": dict(g="m", skin="m", top="shirt", cloth="#8E959C", hair="black", beard="none"),
    "thief14": dict(g="m", skin="l", top="shirt", cloth="#5E3B46", hair="black", beard="none"),
    "officer14": dict(g="m", skin="m", top="shirt", cloth="#2E5E8C", hair="black", beard="none", head="police"),
    "farmer14": dict(g="m", skin="t", top="shirt", cloth="#B5543F", hair="black", beard="short"),
})


def bank_house(x, y, s=1.0, night=False):
    """A bank with columns; (x, y) is the ground under its middle."""
    c, d, w = ("#8D93AE", "#6C7292", "#4A5070") if night else ("#EFE3C8", "#CDBB92", "#7E5A2B")
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-190" width="300" height="190" fill="{c}"/><path d="M-176,-190 L0,-272 L176,-190 Z" fill="{d}"/><rect x="-168" y="-190" width="336" height="40" fill="{d}"/>'
            + "".join(f'<rect x="{a}" y="-150" width="28" height="140" fill="#FFFDF6" opacity="{.6 if night else 1}"/>' for a in (-136, -78, 50, 108)) + f'<rect x="-36" y="-118" width="72" height="118" fill="{w}"/><rect x="-176" y="-12" width="352" height="16" fill="{d}"/></g>' + T_(x, y - 162 * s, "مَصْرِفٌ", 30 * s, "#FFFDF6" if night else "#5E3F25"))


def police_car(x, y, s=1.0):
    """A patrol car that looks right; (x, y) is the ground under its middle."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-170,-34 L-170,-78 Q-168,-92 -146,-94 L-104,-98 L-66,-142 L52,-142 L96,-98 L146,-90 Q170,-86 172,-62 L172,-34 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="4"/><path d="M-170,-78 L172,-74 L172,-52 L-170,-52 Z" fill="#2E5E8C"/>'
            '<path d="M-86,-98 L-58,-132 L-12,-132 L-12,-98 Z M0,-98 L0,-132 L46,-132 L78,-98 Z" fill="#BFDDEB"/><rect x="-34" y="-160" width="30" height="18" rx="6" fill="#C8323C"/><rect x="-4" y="-160" width="30" height="18" rx="6" fill="#3E6FB0"/><rect x="158" y="-86" width="14" height="14" rx="4" fill="#F4C542"/>'
            + "".join(f'<circle cx="{a}" cy="-32" r="32" fill="#2A2620"/><circle cx="{a}" cy="-32" r="13" fill="#9AA3AD"/>' for a in (-104, 104)) + '</g>')


def tv(x, y, body):
    return f'<rect x="{x - 110}" y="{y - 70}" width="220" height="140" rx="10" fill="#23272D"/><clipPath id="tv14"><rect x="{x - 100}" y="{y - 60}" width="200" height="120" rx="4"/></clipPath><g clip-path="url(#tv14)"><rect x="{x - 100}" y="{y - 60}" width="200" height="120" fill="#BFE0F2"/>{body}</g>'


def d1():
    """Two friends talk; the television shows the bank and a patrol car."""
    g = room("living") + '<rect x="196" y="40" width="248" height="190" fill="#F3E9DE"/>' + tv(320, 140, '<rect x="220" y="180" width="200" height="24" fill="#8E959C"/>' + bank_house(280, 184, 0.34) + police_car(376, 194, 0.24)) + sofa(320, 420, 1.1)
    return svg(g + person("jafar14", 142, 500, 1.0, "talk", 1, turn=1) + person("faysal14", 500, 500, 1.0, "stand", -1, turn=-1))


def bank():
    return svg(sky("#BFE0F2", "#F3EBD8") + cloud(110, 80, 0.7) + cloud(540, 60, 0.6) + '<rect y="396" width="640" height="84" fill="#C9C1B0"/>' + palm(70, 410, 0.9) + palm(570, 410, 0.9) + bank_house(320, 410, 1.24))


def thief():
    """At night a man in a mask leaves the bank with a sack."""
    g = '<rect width="640" height="480" fill="#23274A"/><circle cx="560" cy="80" r="34" fill="#F6E7B8"/><circle cx="546" cy="72" r="30" fill="#23274A"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#FFFDF6"/>' for x, y in ((60, 60), (400, 50), (470, 130), (620, 170), (30, 180), (330, 90))) + '<rect y="400" width="640" height="80" fill="#3C4168"/>' + bank_house(200, 410, 1.0, True)
    g += person("thief14", 470, 510, 1.04, "carry", 1, turn=1)
    g += '<path d="M452,264 L526,260 Q528,282 520,290 Q506,292 499,284 Q490,298 472,294 Q456,288 440,270 Z" fill="#1F1614"/><ellipse cx="483" cy="278" rx="9" ry="8" fill="#FFFDF6"/><ellipse cx="512" cy="276" rx="7" ry="8" fill="#FFFDF6"/><circle cx="485" cy="278" r="4.5" fill="#1F1614"/><circle cx="513" cy="276" r="4.5" fill="#1F1614"/>'
    return svg(g + sack(486, 440, 0.6) + T_(486, 452, "$", 44, "#7E5A2B"))


def police():
    """A policeman and his patrol car in a quiet street."""
    return svg(street() + police_car(410, 440, 1.16) + person("officer14", 130, 500, 1.0, "stand", 1, turn=1))


def news():
    """The plane over the countryside, a small car on the road below."""
    g = sky("#8EC3EA", "#EAF4FA") + cloud(110, 90, 0.8) + cloud(540, 70, 0.7) + '<path d="M0,330 Q160,270 330,316 T640,300 L640,480 L0,480 Z" fill="#8DBE62"/><path d="M0,440 L640,420 L640,464 L0,480 Z" fill="#8E959C"/><path d="M20,460 L620,442" stroke="#FFFDF6" stroke-width="5" stroke-dasharray="28 20"/>'
    for x, y in ((120, 340), (550, 322)):
        g += f'<rect x="{x - 44}" y="{y - 46}" width="88" height="56" fill="#E8D7B4"/><path d="M{x - 56},{y - 44} L{x},{y - 82} L{x + 56},{y - 44} Z" fill="#A0523C"/>'
    g += leafy_tree(230, 360, 0.6) + leafy_tree(470, 350, 0.5) + plane(320, 180, 1.1)
    car = '<path d="M-60,-16 L-60,-34 Q-58,-40 -44,-42 L-26,-62 L22,-62 L40,-42 L56,-38 Q62,-34 62,-16 Z" fill="#C8323C"/><path d="M-30,-42 L-18,-56 L-2,-56 L-2,-42 Z M4,-42 L4,-56 L18,-56 L30,-42 Z" fill="#BFDDEB"/><circle cx="-34" cy="-14" r="13" fill="#2A2620"/><circle cx="36" cy="-14" r="13" fill="#2A2620"/>'
    return svg(g + f'<g transform="translate(360,456)">{car}</g>')


def white_dove(x, y, s=1.0):
    """A white dove with an olive branch, flies to the right."""
    leaf = "".join(f'<ellipse cx="{a}" cy="{b}" rx="11" ry="5" fill="#5E9A4A" transform="rotate({r},{a},{b})"/>' for a, b, r in ((142, -10, 50), (134, 6, 120), (150, 14, 40), (140, 30, 120), (156, 40, 60)))
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-6 L-122,-84 Q-60,-112 30,-24 Z" fill="#DDE4EA"/><path d="M-116,18 L-178,2 L-176,40 L-108,40 Z" fill="#DDE4EA"/><path d="M-126,30 Q-70,-32 20,-34 Q58,-70 92,-52 Q112,-42 108,-20 Q90,44 0,56 Q-80,62 -126,30 Z" fill="#FFFFFF"/>'
            f'<path d="M126,-30 Q146,0 156,46" stroke="#4E8240" stroke-width="5" fill="none"/>{leaf}<path d="M106,-40 L134,-30 L107,-24 Z" fill="#D99A2B"/><circle cx="90" cy="-38" r="5.5" fill="#23272D"/><path d="M-20,-4 Q-60,-100 10,-150 Q60,-90 34,-8 Z" fill="#F1F5F8"/><path d="M-2,-24 Q-24,-84 10,-130 M16,-22 Q10,-70 22,-104" fill="none" stroke="#C9D3DB" stroke-width="5"/></g>')


def dove():
    return svg(sky("#6FB4E0", "#D6ECF8") + cloud(120, 400, 1.0) + cloud(530, 90, 0.8) + white_dove(320, 260, 1.45))


def peace():
    """A dove of peace over the globe."""
    return svg('<rect width="640" height="480" fill="#1F4E6E"/><rect y="0" width="640" height="480" fill="#2F6E94" opacity=".5"/>' + globe(320, 400, 210) + white_dove(310, 130, 1.0))


def council():
    """A round council table with flags behind it."""
    g = '<rect width="640" height="480" fill="#E6D8BE"/><rect y="0" width="640" height="150" fill="#2F5D7A"/>' + globe(320, 76, 56)
    for i, c in enumerate(("#2E7D6B", "#C8323C", "#D9A92B", "#2E5E8C", "#8C3B4E", "#5B4E7A")):
        x = (50, 126, 202, 412, 488, 564)[i]
        g += f'<rect x="{x}" y="24" width="6" height="150" fill="#C9A45C"/><path d="M{x + 6},28 L{x + 60},34 L{x + 60},76 L{x + 6},72 Z" fill="{c}"/>'
    for who, x, f in (("masud14", 130, 1), ("ziyad14", 320, 1), ("jafar14", 510, -1)):
        g += person(LONG(who), x, 400, 0.72, "stand", f, turn=0 if x == 320 else f)
    g += '<path d="M20,480 Q30,350 320,350 Q610,350 620,480 Z" fill="#8E5A32"/><path d="M20,440 Q60,330 320,330 Q580,330 620,440 Q560,372 320,372 Q80,372 20,440 Z" fill="#B5743F"/>'
    return svg(g + "".join(f'<rect x="{x - 32}" y="{y}" width="64" height="24" rx="4" fill="#FFFDF6"/>' for x, y in ((150, 366), (320, 340), (490, 366))))


def d2():
    return svg(room("living") + person("ziyad14", 320, 470, 0.88, "stand", 1) + person("salah14", 122, 505, 1.0, "talk", 1, turn=1) + person("masud14", 520, 505, 1.0, "stand", -1, turn=-1))


def prison():
    """A prison: a wall, a tower and a gate."""
    g = sky("#C9D3DC", "#EFE9DC") + '<rect y="400" width="640" height="80" fill="#B9AE92"/><rect x="60" y="190" width="520" height="216" fill="#A8A296"/>' + "".join(f'<path d="M60,{y} L580,{y}" stroke="#8E897E" stroke-width="4"/>' for y in range(226, 400, 36))
    g += '<rect x="50" y="176" width="540" height="20" fill="#7E796E"/>' + "".join(f'<rect x="{x}" y="70" width="90" height="336" fill="#BDB6A8"/><path d="M{x - 14},70 L{x + 45},20 L{x + 104},70 Z" fill="#7A3B2E"/><rect x="{x + 22}" y="100" width="46" height="40" fill="#3A3F46"/>' for x in (40, 510))
    for x in (176, 394):
        g += f'<rect x="{x}" y="240" width="70" height="60" fill="#3A3F46"/>' + "".join(f'<path d="M{x + a},240 L{x + a},300" stroke="#C7CDD3" stroke-width="6"/>' for a in (14, 35, 56))
    g += '<path d="M268,406 L268,300 Q320,250 372,300 L372,406 Z" fill="#3A3F46"/>' + "".join(f'<path d="M{x},{282 if x in (300, 340) else 292} L{x},406" stroke="#8E959C" stroke-width="7"/>' for x in (280, 300, 320, 340, 360))
    return svg(g + T_(320, 222, "سِجْنٌ", 34, "#4A453C"))


def hammam():
    """A sad boy behind the bars of a prison window."""
    g = '<rect width="640" height="480" fill="#8E897E"/>' + "".join(f'<path d="M0,{y} L640,{y}" stroke="#7A766C" stroke-width="5"/>' + "".join(f'<path d="M{x + (y // 60 % 2) * 60},{y} L{x + (y // 60 % 2) * 60},{y + 60}" stroke="#7A766C" stroke-width="5"/>' for x in range(0, 700, 120)) for y in range(0, 480, 60))
    g += '<rect x="130" y="40" width="380" height="380" rx="8" fill="#5E5A52"/><clipPath id="cell14"><rect x="150" y="60" width="340" height="340"/></clipPath><g clip-path="url(#cell14)"><rect x="150" y="60" width="340" height="340" fill="#C9BFA8"/>' + person(dict(CAST["hammam14"], sad=True), 320, 500, 1.1, "stand", 1) + '</g>'
    return svg(g + "".join(f'<rect x="{x}" y="60" width="12" height="340" fill="#3A3F46"/>' for x in (178, 236, 392, 450)) + '<rect x="130" y="404" width="380" height="22" fill="#4A463E"/>')


def farm():
    """A country in peace: fields, a school, a factory, people at work."""
    g = sky("#BFE0F2", "#F3EBD8") + sun(570, 74, 34, False) + cloud(330, 70, 0.7) + tower(20, 280, 74, 150, "#D9C08A", "#B59A62") + tower(104, 280, 66, 110, "#7FA9C9", "#5E87A8")
    g += '<rect x="400" y="200" width="180" height="90" fill="#E8D7B4"/><path d="M390,204 L490,150 L590,204 Z" fill="#A0523C"/><rect x="470" y="236" width="40" height="54" fill="#7E5A2B"/>' + "".join(f'<rect x="{x}" y="226" width="34" height="28" fill="#7FB8DC"/>' for x in (418, 528))
    g += '<rect y="280" width="640" height="200" fill="#8DBE62"/>' + "".join(f'<path d="M{-300 + i * 130},480 L{190 + i * 26},290" stroke="#6E9B4A" stroke-width="9"/>' for i in range(11)) + leafy_tree(370, 320, 0.7) + leafy_tree(610, 330, 0.8)
    return svg(g + person("farmer14", 200, 500, 0.96, "wave", 1, turn=1) + "".join(sack(x, y, 0.5) for x, y in ((400, 430), (470, 440))))


def war():
    """A country at war: empty broken houses under a grey sky, nobody works."""
    g = sky("#8E959C", "#C9BFAE") + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#5E656C" opacity=".55"/>' for x, y, r in ((150, 120, 34), (178, 84, 44), (218, 44, 54), (480, 100, 30), (506, 64, 40), (546, 26, 50))) + '<rect y="380" width="640" height="100" fill="#9A8E7A"/>'
    g += '<path d="M40,390 L40,200 L70,216 L92,176 L130,206 L160,186 L160,250 L206,280 L206,390 Z" fill="#B5A68A"/><path d="M250,390 L250,260 L284,236 L310,262 L350,226 L372,274 L372,390 Z" fill="#A8977A"/><path d="M420,390 L420,190 L456,206 L470,160 L512,190 L530,176 L540,250 L596,290 L596,390 Z" fill="#B5A68A"/>'
    g += "".join(f'<rect x="{x}" y="{y}" width="32" height="38" fill="#4A453C"/>' for x, y in ((62, 240), (110, 250), (62, 310), (120, 320), (276, 296), (326, 300), (444, 230), (494, 226), (444, 306), (510, 310)))
    g += "".join(f'<path d="M{x},{y} l14,-20 l22,-4 l16,16 l4,14 Z" fill="{c}"/>' for x, y, c in ((190, 408, "#8A7C64"), (232, 416, "#A8977A"), (380, 412, "#8A7C64"), (590, 412, "#A8977A"), (20, 416, "#8A7C64")))
    return svg(g + '<path d="M60,130 L60,130 M150,250 l-18,26 l14,18 l-16,30 M350,280 l12,24 l-14,20" stroke="#6E624E" stroke-width="5" fill="none"/><path d="M0,452 L640,444" stroke="#7E7362" stroke-width="7" stroke-dasharray="46 30"/>')


M = {
    'u14_d1': d1(), 'u14_bank': bank(), 'u14_thief': thief(), 'u14_police': police(), 'u14_news': news(), 'u14_dove': dove(), 'u14_peace': peace(), 'u14_council': council(), 'u14_d2': d2(),
    'u14_prison': prison(), 'u14_hammam': hammam(), 'u14_farm': farm(), 'u14_war': war(),
}
