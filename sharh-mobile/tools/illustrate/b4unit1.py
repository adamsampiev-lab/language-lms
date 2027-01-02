"""Level 4, Unit 1: pictures u1_*."""
from b3kit import *
from b3unit7 import _bed, _sleeper
from pray import kaaba_scene, nabawi_scene


def smoke():
    """An ashtray with a burning cigarette and a no-smoking sign."""
    g = '<rect width="640" height="480" fill="#EFE7D8"/><rect y="372" width="640" height="108" fill="#B98D5A"/>'
    g += '<path d="M300,330 Q270,280 310,240 Q350,200 306,150 Q280,110 320,60" fill="none" stroke="#B9B6B0" stroke-width="22" stroke-linecap="round" opacity=".7"/><path d="M330,326 Q356,280 332,246" fill="none" stroke="#CFCCC6" stroke-width="14" stroke-linecap="round" opacity=".7"/>'
    g += '<ellipse cx="220" cy="398" rx="150" ry="40" fill="#5D7F8C"/><ellipse cx="220" cy="386" rx="150" ry="38" fill="#8FB0BC"/><ellipse cx="220" cy="390" rx="112" ry="24" fill="#5D7F8C"/><ellipse cx="210" cy="394" rx="74" ry="13" fill="#8B8880"/>'
    g += '<g transform="rotate(-14 240 360)"><rect x="150" y="350" width="52" height="20" rx="4" fill="#D9913F"/><rect x="200" y="350" width="110" height="20" fill="#FFFFFF"/><rect x="306" y="350" width="14" height="20" rx="3" fill="#D9482B"/></g>'
    g += '<circle cx="486" cy="200" r="104" fill="#FFFFFF" stroke="#D1332E" stroke-width="22"/><rect x="420" y="190" width="98" height="20" fill="#2B2B2B"/><rect x="522" y="190" width="18" height="20" fill="#D9482B"/><path d="M530,180 q-10,-16 4,-28" fill="none" stroke="#8B8880" stroke-width="7" stroke-linecap="round"/><path d="M414,128 L558,272" stroke="#D1332E" stroke-width="20"/>'
    return svg(g)


def sleep():
    m = '<path d="M204,322 q9,6 17,-2" fill="none" stroke="#8C3B2E" stroke-width="4" stroke-linecap="round"/>'
    return svg(night() + '<rect y="436" width="640" height="44" fill="#1A2540"/>' + _bed() + _sleeper(m))


def clock():
    """An alarm clock on a table by the window, morning."""
    g = '<rect width="640" height="480" fill="#F6E9D2"/><rect x="400" y="50" width="190" height="210" fill="#CFE6F2" stroke="#8A5A34" stroke-width="12"/><circle cx="495" cy="170" r="36" fill="#F2B93B"/><path d="M406,210 Q495,180 584,210 V254 H406 Z" fill="#A9C48B"/><rect y="390" width="640" height="90" fill="#A0723C"/>'
    g += '<path d="M176,360 l-26,36 M314,360 l26,36" stroke="#8C2F2A" stroke-width="16" stroke-linecap="round"/><path d="M128,176 a46,46 0 0 1 76,-46 Z M362,176 a46,46 0 0 0 -76,-46 Z" fill="#C8453C"/><circle cx="245" cy="262" r="124" fill="#C8453C"/><circle cx="245" cy="262" r="98" fill="#FFFDF6"/>'
    import math
    for i in range(12):
        a = math.radians(i * 30); g += f'<path d="M{245 + 78 * math.sin(a):.1f},{262 - 78 * math.cos(a):.1f} L{245 + 90 * math.sin(a):.1f},{262 - 90 * math.cos(a):.1f}" stroke="#3A2A20" stroke-width="6" stroke-linecap="round"/>'
    g += '<path d="M245,262 V198 M245,262 L209,304" stroke="#3A2A20" stroke-width="10" stroke-linecap="round"/><circle cx="245" cy="262" r="9" fill="#C8453C"/><path d="M96,120 q-18,16 -20,40 M394,120 q12,10 16,26" fill="none" stroke="#C98A2E" stroke-width="7" stroke-linecap="round"/>'
    return svg(g)


def cave():
    """A cave in a rocky mountain."""
    g = sky("#F3DFBE", "#FBF1DC") + sun(540, 84, 0.7)
    g += '<path d="M0,480 L0,300 Q70,220 130,236 Q190,110 300,96 Q390,80 440,190 Q520,200 640,330 V480 Z" fill="#A88963"/><path d="M130,236 Q190,110 300,96 Q260,170 200,250 Q150,330 0,400 V300 Q70,220 130,236 Z" fill="#8F7250"/><path d="M440,190 Q450,290 560,400" fill="none" stroke="#8F7250" stroke-width="8"/>'
    g += '<path d="M236,420 Q226,300 300,270 Q382,262 404,420 Z" fill="#3A2C20"/><path d="M262,420 Q258,322 306,298 Q360,300 376,420 Z" fill="#241A12"/><path d="M0,480 V420 Q160,396 320,418 Q480,430 640,404 V480 Z" fill="#CBAA7C"/><path d="M180,430 q24,-40 60,-4 Z M410,428 q34,-50 74,0 Z" fill="#8F7250"/>'
    return svg(g)


M = {"u1_smoke": smoke(), "u1_sleep": sleep(), "u1_clock": clock(), "u1_debate": two(room(), "man3", "man1", "talk", "stand"),
     "u1_mecca": svg(kaaba_scene()), "u1_cave": cave(), "u1_medina": svg(nabawi_scene())}
