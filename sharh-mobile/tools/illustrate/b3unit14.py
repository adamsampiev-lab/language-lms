"""Level 3, Unit 14: pictures u14_*."""
from b3kit import *
from b3unit10 import bird, cow
from food import fish


def life():
    """Water gives life: a river, trees, a cow, a bird and a fish."""
    g = sky() + sun(560, 70, 0.7) + cloud(120, 76, 0.9) + '<path d="M0,290 Q160,236 330,284 T640,262 V480 H0 Z" fill="#A8C586"/>'
    g += leafy_tree(70, 320, 0.9) + leafy_tree(590, 300, 0.7)
    g += '<path d="M300,284 Q250,340 340,380 Q440,420 300,480 H640 V380 Q470,380 420,330 Q390,300 372,280 Z" fill="#6FA8D0"/><path d="M420,420 q24,-14 48,0 M520,440 q24,-14 48,0 M390,360 q18,-10 36,0" stroke="#D5E9F5" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return svg(g + bird(300, 130, 0.7) + f'<g transform="translate(180,360) scale(.72)">{cow(0, 0, 1)}</g><g transform="translate(540,440) scale(.36)">{fish(0, 0, 1)}</g>')


def rain():
    """Rain falls on the fields."""
    g = sky("#9DB4C6", "#DCE8EE") + cloud(140, 80, 1.3) + cloud(330, 60, 1.5) + cloud(530, 84, 1.3)
    g += "".join(f'<path d="M{40 + 52 * i},{150 + 40 * (i * 7 % 4)} l-10,32" stroke="#5E95C2" stroke-width="5" stroke-linecap="round"/><path d="M{66 + 52 * i},{250 - 30 * (i * 5 % 3)} l-10,32" stroke="#5E95C2" stroke-width="5" stroke-linecap="round"/>' for i in range(12))
    g += '<path d="M0,330 Q320,290 640,330 V480 H0 Z" fill="#8FB56B"/>' + "".join(f'<path d="M{320 + (x - 320) * .5},318 L{x},480" stroke="#7A5638" stroke-width="12"/>' for x in range(-280, 940, 120))
    g += "".join(f'<path d="M{x},{y} q-4,-22 -16,-28 M{x},{y} q2,-26 2,-36 M{x},{y} q6,-22 18,-26" stroke="#4F7F3A" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((90, 400), (200, 440), (262, 380), (370, 400), (440, 452), (530, 396), (600, 440)))
    return svg(g)


def dam():
    """A dam keeps the water."""
    g = sky() + cloud(470, 70, 0.9) + '<path d="M0,300 L90,130 L180,250 L230,190 L300,300 Z" fill="#8C8F82"/><path d="M350,300 L440,160 L520,250 L580,150 L640,240 V300 Z" fill="#9A9D8E"/>'
    g += '<rect y="240" width="640" height="110" fill="#5E95C2"/><path d="M60,280 q24,-12 48,0 M240,270 q24,-12 48,0 M430,284 q24,-12 48,0" stroke="#D5E9F5" stroke-width="5" fill="none" stroke-linecap="round"/>'
    g += '<path d="M60,300 H580 L610,480 H30 Z" fill="#C9C6BC"/><rect x="50" y="288" width="540" height="20" rx="4" fill="#A9A69A"/>' + "".join(f'<path d="M{x},308 l{(x - 320) * .06},172" stroke="#AFAC9F" stroke-width="5"/>' for x in (130, 210, 430, 510))
    g += "".join(f'<rect x="{x}" y="346" width="34" height="26" fill="#3F5F7A"/><path d="M{x + 2},372 Q{x - 10},430 {x - 14},480 H{x + 50} Q{x + 46},430 {x + 32},372 Z" fill="#DDEEF8"/>' for x in (262, 344))
    return svg(g + '<path d="M0,480 V330 L44,300 L30,480 Z M640,480 V330 L596,300 L610,480 Z" fill="#7C8A5A"/>')


M = {"u14_life": life(), "u14_rain": rain(), "u14_dam": dam()}
