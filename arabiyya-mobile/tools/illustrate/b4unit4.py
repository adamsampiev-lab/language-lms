"""Level 4, Unit 4: pictures u4_*."""
from b3kit import *
from b4unit3 import scroll
from pray import kaaba_scene


def quds():
    """Jerusalem: a golden dome over an old stone wall, a second, grey dome."""
    g = sky("#CFE6F2", "#F6E9CE") + sun(560, 80, 0.7) + '<path d="M0,330 Q160,250 320,290 Q480,250 640,320 V480 H0 Z" fill="#B9C08A"/>'
    g += '<rect x="196" y="236" width="190" height="96" fill="#3F7FA8"/><rect x="196" y="236" width="190" height="16" fill="#E8DFC6"/>' + "".join(f'<path d="M{x},332 v-44 q14,-22 28,0 v44 Z" fill="#1F4E6B"/>' for x in (210, 250, 290, 344)) + '<rect x="234" y="196" width="114" height="42" fill="#4E93BC"/><path d="M230,198 Q236,104 291,94 Q346,104 352,198 Z" fill="#E0A92E"/><path d="M291,94 V72" stroke="#C98A2E" stroke-width="6"/><path d="M262,190 Q262,130 284,110" fill="none" stroke="#F4D27A" stroke-width="8" stroke-linecap="round"/>'
    g += '<rect x="452" y="262" width="140" height="70" fill="#D9C7A0"/><path d="M494,262 Q498,214 522,210 Q546,214 550,262 Z" fill="#8E959C"/>' + "".join(f'<path d="M{x},332 v-34 q10,-16 20,0 v34 Z" fill="#8A7350"/>' for x in (462, 494, 526, 558))
    g += '<path d="M0,480 V346 h36 v-16 h36 v16 h36 v-16 h36 v16 h36 v-16 h36 v16 h36 v-16 h36 v16 h36 v-16 h36 v16 h36 v-16 h36 v16 h36 v-16 h36 v16 h36 v-16 h36 v16 h36 v-16 h28 V480 Z" fill="#E2CFA4"/>'
    for r in range(4):
        g += "".join(f'<rect x="{x}" y="{362 + r * 30}" width="62" height="22" rx="3" fill="{("#D6C090", "#CDB684")[(x // 72 + r) % 2]}"/>' for x in range(-36 * (r % 2), 640, 72))
    return svg(g + leafy_tree(60, 334, 0.42) + leafy_tree(420, 334, 0.36))


def elephant():
    """A big elephant kneels; birds with stones in the sky."""
    g = sands() + '<path d="M420,330 L470,240 L520,290 L580,210 L640,300 V340 H420 Z" fill="#C7A473"/>'
    e = '<path d="M150,410 Q120,250 250,226 Q380,206 430,280 Q452,330 440,410 Z" fill="#8E959C"/><path d="M152,410 q-16,-60 10,-110" fill="none" stroke="#747B82" stroke-width="10" stroke-linecap="round"/><ellipse cx="452" cy="300" rx="72" ry="66" fill="#9AA1A8"/><path d="M498,320 Q540,350 530,400 Q526,420 504,418 Q500,372 470,354 Z" fill="#9AA1A8"/><path d="M420,250 Q370,250 376,312 Q384,360 424,346 Q440,300 420,250 Z" fill="#7F868D"/><circle cx="470" cy="290" r="6" fill="#2A2620"/><path d="M476,346 q20,18 44,8" fill="none" stroke="#FBF1DA" stroke-width="12" stroke-linecap="round"/><path d="M180,410 h76 q6,-34 -30,-36 q-40,2 -46,36 Z M340,410 h80 q6,-34 -32,-36 q-42,2 -48,36 Z" fill="#7F868D"/>'
    e += '<path d="M214,236 Q300,196 368,232 L360,290 Q290,266 222,296 Z" fill="#8C3B4E"/><path d="M222,284 Q290,256 360,280" fill="none" stroke="#D4A437" stroke-width="6"/>'
    b = ""
    for x, y, s in ((90, 90, 1), (190, 60, .8), (290, 100, 1), (400, 64, .85), (60, 170, .8), (470, 130, .9)):
        b += f'<g transform="translate({x},{y}) scale({s})"><path d="M-34,-6 Q-16,-26 0,-4 Q16,-26 34,-6 Q16,-12 0,8 Q-16,-12 -34,-6 Z" fill="#3A4048"/><circle cx="-5" cy="20" r="5" fill="#B5543F"/><circle cx="7" cy="20" r="5" fill="#B5543F"/></g>'
    return svg(g + e + b)


def ships():
    """Two old sailing ships leave the coast."""
    def ship(x, y, s):
        return f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 V-170" stroke="#6E4A28" stroke-width="9"/><path d="M6,-166 Q96,-110 86,-22 L6,-22 Z" fill="#FBF1DA"/><path d="M-6,-140 Q-70,-90 -66,-22 L-6,-22 Z" fill="#EFE0BE"/><path d="M-110,-6 H112 Q96,50 50,52 H-54 Q-96,48 -110,-6 Z" fill="#8A5A34"/><path d="M-102,14 H104" stroke="#6E4A28" stroke-width="6"/></g>'
    g = sky("#CFE6F2", "#FBF1DC") + sun(540, 84, 0.7) + cloud(160, 80, 0.7) + '<rect y="290" width="640" height="190" fill="#5FA3C4"/>' + "".join(f'<path d="M{x},{y} q14,-9 28,0 q14,9 28,0" fill="none" stroke="#A9D2E4" stroke-width="5" stroke-linecap="round"/>' for x, y in ((40, 330), (300, 322), (560, 340), (420, 400), (220, 420), (540, 430)))
    return svg(g + ship(440, 300, 0.72) + ship(300, 360, 1.0) + '<path d="M0,480 V380 Q90,384 150,440 Q176,470 180,480 Z" fill="#E3C48E"/>' + palm(50, 400, 0.9))


def throne():
    """An empty throne in a hall with columns."""
    g = '<rect width="640" height="480" fill="#EADBB8"/><rect y="390" width="640" height="90" fill="#B98D5A"/>'
    for x in (40, 150, 450, 560):
        g += f'<rect x="{x}" y="90" width="42" height="300" fill="#F6EBD0"/><rect x="{x - 10}" y="72" width="62" height="24" rx="4" fill="#C98A2E"/><rect x="{x - 10}" y="376" width="62" height="20" rx="4" fill="#C98A2E"/><path d="M{x + 14},100 V372 M{x + 28},100 V372" stroke="#E0CFA4" stroke-width="4"/>'
    g += '<path d="M200,480 L262,390 H378 L440,480 Z" fill="#8C3B4E"/><path d="M220,420 h200 v-26 h-200 Z" fill="#A0723C"/><path d="M246,394 h148 v-24 h-148 Z" fill="#B98D5A"/><path d="M258,370 V170 Q320,110 382,170 V370 Z" fill="#8A5A34"/><path d="M276,300 V182 Q320,142 364,182 V300 Z" fill="#7B2D3B"/><rect x="250" y="296" width="140" height="28" rx="8" fill="#9A3B4C"/><rect x="246" y="268" width="18" height="104" rx="6" fill="#D4A437"/><rect x="376" y="268" width="18" height="104" rx="6" fill="#D4A437"/><circle cx="255" cy="262" r="13" fill="#D4A437"/><circle cx="385" cy="262" r="13" fill="#D4A437"/><path d="M320,118 l10,18 l20,3 l-15,14 l4,20 l-19,-10 l-19,10 l4,-20 l-15,-14 l20,-3 Z" fill="#F4C95D"/>'
    return svg(g)


M = {"u4_mecca": svg(kaaba_scene(night=True)), "u4_quds": quds(), "u4_elephant": elephant(), "u4_scroll": scroll(), "u4_talk": two(park(), "man5", "man2", "talk", "stand"), "u4_ships": ships(), "u4_throne": throne()}
