"""Level 3, Unit 8: pictures u8_*."""
from b3kit import *


def donkey(x, base, s=1.0, face=1, f="#9A8B7C", d="#7C6E60"):
    """A donkey whose hooves stand at (x, base); the same drawing as in Level 2, Unit 4."""
    g = "".join(f'<rect x="{a}" y="380" width="20" height="70" rx="8" fill="{c}"/><rect x="{a}" y="438" width="20" height="12" rx="4" fill="#4A3F36"/>' for a, c in ((262, d), (384, d), (240, f), (364, f)))
    g += f'<path d="M222,330 Q226,296 270,296 L372,300 Q410,304 408,344 Q404,396 360,398 L262,398 Q218,396 222,330 Z" fill="{f}"/><path d="M226,322 Q204,350 210,392" stroke="{d}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M368,308 L418,236 Q436,220 456,232 L506,282 Q512,300 492,304 L452,292 L408,356 Z" fill="{f}"/><path d="M426,238 L412,172 Q428,176 442,228 Z M446,230 L446,164 Q464,176 460,232 Z" fill="{d}"/><circle cx="462" cy="258" r="6" fill="#2A2320"/><path d="M486,284 Q504,284 506,294 Q500,306 486,302 Z" fill="#E8DCCB"/>'
    return f'<g transform="translate({x},{base}) scale({s * face},{s}) translate(-330,-450)">{g}</g>'


def juha():
    hole = '<ellipse cx="440" cy="446" rx="110" ry="22" fill="#8A5F38"/><ellipse cx="440" cy="450" rx="88" ry="15" fill="#4E331D"/><path d="M540,440 Q580,392 626,440 Z" fill="#C99B62"/>'
    spade = '<path d="M352,300 L424,430" stroke="#7E4E2B" stroke-width="10" stroke-linecap="round"/><path d="M412,420 L438,408 Q456,436 446,458 Q424,452 412,420 Z" fill="#8C97A3"/>'
    return svg(sands() + cloud(430, 110, 1.3) + hole + person("old2", 250, 500, 1.0, "point", 1, turn=1) + spade)


def robe():
    g = park() + '<path d="M30,150 Q320,186 610,150" stroke="#7E5A3A" stroke-width="5" fill="none"/><rect x="24" y="130" width="14" height="330" fill="#8A5A34"/><rect x="602" y="130" width="14" height="330" fill="#8A5A34"/>'
    g += '<path d="M250,172 L390,172 L470,250 L432,284 L398,250 L414,420 L226,420 L242,250 L208,284 L170,250 Z" fill="#8A6B45"/><path d="M292,172 Q320,204 348,172" fill="#6E5334"/><path d="M320,196 V262" stroke="#6E5334" stroke-width="4"/>'
    return svg(g + "".join(f'<rect x="{x}" y="158" width="12" height="30" rx="4" fill="#E8B92E"/>' for x in (262, 366)))


def robe_night():
    g = night() + '<rect y="390" width="640" height="90" fill="#2C4A38"/><path d="M30,150 Q320,186 610,150" stroke="#8C97A3" stroke-width="4" fill="none"/>'
    g += '<path d="M270,176 L400,164 L486,222 L456,262 L416,236 L446,404 Q350,430 262,396 L266,256 L214,296 L184,260 Z" fill="#111A2E"/><path d="M90,250 q50,-16 90,4 M80,290 q46,-14 80,4 M500,330 q44,-14 80,4" stroke="#8FA3C4" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return svg(g)


def donkeys():
    g = sky("#BFE0F2", "#EAF4FA") + sun(560, 70, 0.7) + '<path d="M0,300 Q160,240 340,280 T640,262 L640,480 L0,480 Z" fill="#A9C48B"/><rect y="400" width="640" height="80" fill="#D9C08F"/>'
    for x, y, s in ((110, 400, 0.52), (300, 396, 0.52), (490, 402, 0.52)):
        g += donkey(x, y, s, f="#B3A494", d="#8E8072")
    return svg(g + donkey(190, 470, 0.72) + donkey(460, 474, 0.72))


def dish():
    g = '<rect width="640" height="480" fill="#E5CBA0"/><ellipse cx="320" cy="330" rx="280" ry="120" fill="#B8372E"/><ellipse cx="320" cy="330" rx="250" ry="102" fill="none" stroke="#F0DFC2" stroke-width="6"/>'
    g += '<ellipse cx="320" cy="330" rx="190" ry="70" fill="#8C5A2E"/><ellipse cx="320" cy="316" rx="180" ry="60" fill="#A8703D"/><path d="M170,312 Q220,210 320,206 Q420,210 470,312 Q400,356 320,356 Q230,356 170,312 Z" fill="#F3E3B8"/>'
    g += "".join(f'<path d="M{x},{y} q26,-22 50,0 q4,26 -24,30 q-30,0 -26,-30 Z" fill="#8A4B2A"/>' for x, y in ((250, 262), (320, 244), (360, 290), (276, 308)))
    g += "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="{c}"/>' for x, y, c in ((230, 290, "#6B8E4E"), (330, 300, "#6B8E4E"), (410, 270, "#6B8E4E"), (300, 232, "#E8B92E"), (350, 226, "#6B8E4E"), (430, 306, "#E8B92E")))
    return svg(g + '<path d="M260,170 q-16,-24 0,-46 q16,-22 0,-44 M320,160 q-16,-24 0,-46 q16,-22 0,-44 M380,170 q-16,-24 0,-46 q16,-22 0,-44" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>')


M = {"u8_juha": juha(), "u8_robe": robe(), "u8_night": robe_night(), "u8_donkeys": donkeys(), "u8_dish": dish()}
