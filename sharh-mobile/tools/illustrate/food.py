"""Food and drink (Unit 5 onward): dishes, drinks, fruit, dining table, restaurant, plane cabin, scales."""
from daily import *  # noqa: F401,F403
from daily import person, svg, room, floor, card, GOLD, GOLD2, CREAM, BLACK, WALL, SKY, PAVE, CAST, living, table, plates, tv

CAST.update({
    "qasim": dict(g="m", skin="l", top="sweater", cloth="#B9B4A8", hair="brown", beard="none", wide=-10),
    "salim": dict(g="m", skin="l", top="sweater", cloth="#B9B4A8", hair="brown", beard="short", wide=30),
    "fatman": dict(g="m", skin="m", top="shirt", cloth="#C9783B", hair="black", beard="short", wide=34),
    "thinman": dict(g="m", skin="m", top="shirt", cloth="#5D7B5A", hair="black", beard="none", wide=-16),
    "zaynab": dict(g="f", skin="m", top="dress", cloth="#7B2D3B", hijab="#E7D9C0", wide=30),
    "hostess": dict(g="f", skin="l", top="jacket", cloth="#1F3A5F", inner="#FFFFFF", hijab="#C8323C"),
    "passenger_f": dict(g="f", skin="m", top="dress", cloth="#2F5F5A", hijab="#D9C8A6"),
    "husband": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", hair="black", beard="short"),
    "wife": dict(g="f", skin="m", top="abaya", cloth="#2A2A2E", hijab="#5B4E7A"),
    "waiter": dict(g="m", skin="t", top="jacket", cloth="#1E1A17", inner="#FFFFFF", hair="black", beard="none"),
    "grandpa_f": dict(g="m", skin="l", top="thobe", cloth="#FFFFFF", head="cap", beard="full"),
})

PLATE = '#FFFFFF'


def plate(x, y, s=1.0, rim="#E3DCCD"):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{120*s}" ry="{42*s}" fill="{rim}"/>'
            f'<ellipse cx="{x}" cy="{y-4*s}" rx="{110*s}" ry="{36*s}" fill="{PLATE}"/>'
            f'<ellipse cx="{x}" cy="{y-4*s}" rx="{78*s}" ry="{24*s}" fill="none" stroke="#EDE7DB" stroke-width="{3*s}"/>')


def fish(x=320, y=250, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += ('<path d="M-110,0 Q-40,-56 60,-12 L110,-44 L96,0 L110,44 L60,12 Q-40,56 -110,0 Z" fill="#A9B4BC"/>'
          '<path d="M-100,4 Q-40,40 60,10" fill="none" stroke="#7F8C96" stroke-width="5"/>'
          '<path d="M-50,-28 Q-20,-46 10,-30" fill="#8C99A3"/>'
          '<circle cx="-78" cy="-8" r="8" fill="#FFFFFF"/><circle cx="-78" cy="-8" r="4" fill="#1E1A17"/>'
          '<path d="M-46,-18 Q-56,0 -46,18" fill="none" stroke="#7F8C96" stroke-width="4"/>'
          + "".join(f'<path d="M{xx},-14 L{xx+10},0 L{xx},14" fill="none" stroke="#C47A3C" stroke-width="4"/>' for xx in (-20, 4, 28)))
    return g + '</g>'


def lemon(x, y, s=1.0):
    return (f'<circle cx="{x}" cy="{y}" r="{18*s}" fill="#F2C230"/><circle cx="{x}" cy="{y}" r="{13*s}" fill="#F8E27A"/>'
            + "".join(f'<line x1="{x}" y1="{y}" x2="{x + 12*s*c}" y2="{y + 12*s*d}" stroke="#F2C230" stroke-width="{2*s}"/>' for c, d in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))))


def leaf(x, y, s=1.0, r=0):
    return f'<path transform="translate({x},{y}) rotate({r}) scale({s})" d="M0,0 Q20,-22 44,0 Q20,22 0,0 Z" fill="#5E9E4A"/>'


def tomato(x, y, s=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{16*s}" fill="#D8433A"/><path d="M{x-7*s},{y-14*s} L{x},{y-8*s} L{x+7*s},{y-14*s}" stroke="#4E8A3C" stroke-width="{3*s}" fill="none"/>'


def fish_plate(x=320, y=330, s=1.0):
    return plate(x, y, 1.25 * s) + fish(x, y - 18 * s, 0.85 * s) + lemon(x + 100 * s, y - 20 * s, 0.9 * s) + leaf(x - 150 * s, y - 20 * s, 0.9 * s, -20) + tomato(x + 120 * s, y + 6 * s, 0.8 * s)


def chicken(x=320, y=300, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += ('<ellipse cx="0" cy="0" rx="100" ry="66" fill="#B86A2A"/><ellipse cx="-10" cy="-14" rx="78" ry="44" fill="#D08A3E"/>'
          '<path d="M60,-20 Q120,-40 124,-6 Q124,20 76,18 Z" fill="#B86A2A"/><circle cx="128" cy="-12" r="12" fill="#F3EBD8"/>'
          '<path d="M-60,10 Q-120,0 -122,30 Q-118,56 -70,40 Z" fill="#B86A2A"/><circle cx="-126" cy="34" r="12" fill="#F3EBD8"/>'
          '<path d="M-40,-30 Q0,-50 40,-34" fill="none" stroke="#E7B06A" stroke-width="6" stroke-linecap="round"/>')
    return g + '</g>'


def chicken_plate(x=320, y=340, s=1.0):
    return plate(x, y, 1.25 * s) + chicken(x, y - 40 * s, 0.85 * s) + leaf(x - 140 * s, y - 14 * s, 0.8 * s, 10) + tomato(x + 130 * s, y - 4 * s, 0.8 * s)


def meat(x=320, y=300, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += ('<path d="M-110,-10 Q-100,-70 0,-64 Q100,-70 110,-6 Q104,50 0,52 Q-104,54 -110,-10 Z" fill="#6E3A22"/>'
          '<path d="M-96,-12 Q-88,-56 0,-52 Q88,-56 96,-8 Q90,38 0,40 Q-90,42 -96,-12 Z" fill="#8E4B2A"/>'
          + "".join(f'<line x1="{xx-30}" y1="-40" x2="{xx+30}" y2="30" stroke="#5A2E1A" stroke-width="7" stroke-linecap="round"/>' for xx in (-50, 0, 50))
          + '<path d="M-70,-40 Q-60,-50 -40,-48" stroke="#F3EBD8" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return g + '</g>'


def meat_plate(x=320, y=340, s=1.0):
    return plate(x, y, 1.25 * s) + meat(x, y - 30 * s, 0.85 * s) + leaf(x + 120 * s, y - 20 * s, 0.8 * s, -30) + tomato(x - 128 * s, y - 2 * s, 0.8 * s)


def rice(x=320, y=330, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<path d="M-130,-30 Q-120,70 0,74 Q120,70 130,-30 Z" fill="#2E5E8C"/><path d="M-120,-10 Q0,6 120,-10" stroke="#D4A437" stroke-width="6" fill="none"/>'
    g += '<path d="M-124,-30 Q-100,-120 0,-124 Q100,-120 124,-30 Z" fill="#FBF8EE"/>'
    import random
    rnd = random.Random(5)
    for _ in range(70):
        a, b = rnd.uniform(-105, 105), rnd.uniform(-110, -34)
        if abs(a) > 110 - (b + 124) * 0.2 + 10:
            continue
        g += f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="6" ry="2.6" transform="rotate({rnd.randint(0,180)},{a:.0f},{b:.0f})" fill="#E9E3D2"/>'
    g += '<ellipse cx="0" cy="-30" rx="130" ry="20" fill="none" stroke="#24476B" stroke-width="5"/>'
    return g + '</g>'


def bread(x=320, y=300, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += ('<path d="M-150,50 Q-160,-60 -60,-70 Q0,-90 60,-70 Q160,-60 150,50 Z" fill="#C98A45"/>'
          '<path d="M-150,50 Q-152,0 -120,-30 L120,-30 Q152,0 150,50 Z" fill="#B57534"/>'
          + "".join(f'<path d="M{xx},-56 Q{xx+20},-36 {xx+10},-10" stroke="#8E5626" stroke-width="7" fill="none" stroke-linecap="round"/>' for xx in (-90, -40, 10, 60))
          + '<rect x="-160" y="50" width="320" height="16" rx="8" fill="#9C7A55"/>')
    return g + '</g>'


def salad(x=320, y=330, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<path d="M-150,-20 Q-130,80 0,84 Q130,80 150,-20 Z" fill="#E9DCC0"/><ellipse cx="0" cy="-20" rx="150" ry="26" fill="#D8C7A0"/>'
    import random
    rnd = random.Random(3)
    for _ in range(22):
        g += leaf(rnd.uniform(-140, 100), rnd.uniform(-70, -20), rnd.uniform(.9, 1.4), rnd.randint(-60, 60))
    for xx, yy in ((-80, -40), (10, -60), (90, -36), (-20, -28)):
        g += tomato(xx, yy, 0.9)
    for xx, yy in ((-40, -56), (50, -50), (110, -54)):
        g += f'<circle cx="{xx}" cy="{yy}" r="14" fill="#B5D57A" stroke="#5E9E4A" stroke-width="4"/>'
    return g + '</g>'


def apple(x, y, s=1.0, c="#C8323C"):
    return (f'<path d="M{x},{y-22*s} Q{x+30*s},{y-34*s} {x+30*s},{y} Q{x+26*s},{y+30*s} {x},{y+26*s} Q{x-26*s},{y+30*s} {x-30*s},{y} Q{x-30*s},{y-34*s} {x},{y-22*s} Z" fill="{c}"/>'
            f'<path d="M{x},{y-22*s} L{x+4*s},{y-36*s}" stroke="#5A3A20" stroke-width="{4*s}"/>')


def orange(x, y, s=1.0):
    return f'<circle cx="{x}" cy="{y}" r="{28*s}" fill="#EE8A1E"/><circle cx="{x-8*s}" cy="{y-8*s}" r="{6*s}" fill="#F6B25A"/>'


def banana(x, y, s=1.0, r=0):
    return f'<path transform="translate({x},{y}) rotate({r}) scale({s})" d="M-60,-10 Q0,40 60,-20 Q64,-6 58,4 Q0,56 -62,0 Z" fill="#F2C230" stroke="#C99A16" stroke-width="3"/>'


def grapes(x=320, y=250, s=1.0, c="#6B2E6B"):
    g = f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-90 Q6,-110 20,-118" stroke="#5A3A20" stroke-width="7" fill="none"/>' + leaf(6, -96, 1.1, -30)
    rows = [(-60, 4), (-30, 4), (0, 3), (30, 3), (58, 2), (82, 1)]
    for yy, n in rows:
        for i in range(n):
            xx = (i - (n - 1) / 2) * 30
            g += f'<circle cx="{xx}" cy="{yy}" r="17" fill="{c}"/><circle cx="{xx-5}" cy="{yy-6}" r="5" fill="#FFFFFF" opacity=".35"/>'
    return g + '</g>'


def dates(x=320, y=330, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<path d="M-130,-20 Q-120,70 0,74 Q120,70 130,-20 Z" fill="#E6D3B0"/><ellipse cx="0" cy="-20" rx="130" ry="24" fill="#D4BE96"/>'
    for i, (xx, yy, r) in enumerate([(-90, -40, -20), (-40, -50, 10), (10, -44, -10), (60, -52, 20), (100, -36, -30), (-60, -70, 30), (-10, -78, -5), (40, -80, 15), (0, -24, 0)]):
        g += f'<ellipse cx="{xx}" cy="{yy}" rx="30" ry="17" transform="rotate({r},{xx},{yy})" fill="#6A3216"/><ellipse cx="{xx-6}" cy="{yy-6}" rx="12" ry="5" transform="rotate({r},{xx},{yy})" fill="#9A5A32"/>'
    return g + '</g>'


def fruit_basket(x=320, y=340, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    inner = (orange(-70, -70) + apple(-10, -86, 1.0, "#8DBA3A") + orange(50, -76) + apple(100, -54) + apple(-110, -46)
             + banana(0, -40, 1.0, -8) + grapes(-60, -130, 0.45, "#7FAF3A") + '<path d="M60,-150 L70,-210" stroke="#4E8A3C" stroke-width="5"/>'
             + "".join(f'<path d="M64,-150 L{64+dx},-196" stroke="#4E8A3C" stroke-width="7" stroke-linecap="round"/>' for dx in (-26, -12, 12, 26))
             + '<ellipse cx="64" cy="-128" rx="26" ry="34" fill="#C98A2A"/>')
    g += inner
    g += '<path d="M-150,-30 L150,-30 L120,60 L-120,60 Z" fill="#B57B3E"/>'
    g += "".join(f'<path d="M{xx},-30 L{xx*0.8},60" stroke="#8E5A26" stroke-width="5"/>' for xx in (-120, -80, -40, 0, 40, 80, 120))
    g += '<path d="M-140,0 L140,0 M-130,30 L130,30" stroke="#8E5A26" stroke-width="5"/><rect x="-156" y="-40" width="312" height="16" rx="8" fill="#9C6A32"/>'
    return g + '</g>'


def glass(x=320, y=320, s=1.0, fill="#CFE3EE", level=.8, opaque=False):
    h, top, bot = 150 * s, 50 * s, 40 * s
    ly = y - h * level
    body = f'M{x-top},{y-h} L{x+top},{y-h} L{x+bot},{y} L{x-bot},{y} Z'
    liquid = f'M{x - (bot + (top-bot)*level)},{ly} L{x + (bot + (top-bot)*level)},{ly} L{x+bot},{y} L{x-bot},{y} Z'
    return (f'<path d="{body}" fill="#FFFFFF" opacity=".55" stroke="#9AB3C2" stroke-width="{4*s}"/>'
            f'<path d="{liquid}" fill="{fill}" opacity="{1 if opaque else .85}"/>'
            f'<path d="M{x-top+10*s},{y-h+14*s} L{x-bot+8*s},{y-14*s}" stroke="#FFFFFF" stroke-width="{6*s}" opacity=".7" stroke-linecap="round"/>')


def water(x=320, y=360, s=1.0):
    return glass(x, y, s, "#BFE0F0", .75)


def milk(x=320, y=360, s=1.0):
    return glass(x, y, s, "#FBF8EE", .8, True)


def juice(x=320, y=360, s=1.0, c="#F09A28"):
    return glass(x, y, s, c, .8, True)


def tea(x=320, y=340, s=1.0):
    """Tulip tea glass on a saucer."""
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<ellipse cx="0" cy="10" rx="80" ry="18" fill="#C8323C"/><ellipse cx="0" cy="6" rx="64" ry="12" fill="#E05A52"/>'
    g += '<path d="M-40,-140 Q-20,-90 -36,-50 Q-40,-10 -24,4 L24,4 Q40,-10 36,-50 Q20,-90 40,-140 Z" fill="#FFFFFF" opacity=".6" stroke="#C9B9A0" stroke-width="4"/>'
    g += '<path d="M-33,-118 Q-18,-90 -32,-50 Q-36,-12 -22,0 L22,0 Q36,-12 32,-50 Q18,-90 33,-118 Z" fill="#B0461C"/>'
    g += '<path d="M-26,-110 Q-14,-90 -24,-60" stroke="#FFFFFF" stroke-width="5" opacity=".5" fill="none"/>'
    return g + '</g>'


def coffee(x=320, y=340, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<ellipse cx="0" cy="12" rx="110" ry="24" fill="#F3EBD8" stroke="#2E5E8C" stroke-width="5"/>'
    g += '<path d="M-74,-90 L74,-90 Q70,0 0,6 Q-70,0 -74,-90 Z" fill="#FFFFFF" stroke="#2E5E8C" stroke-width="5"/>'
    g += '<path d="M-60,-60 Q0,-40 60,-60" stroke="#D4A437" stroke-width="6" fill="none"/><path d="M74,-70 Q112,-66 100,-30 Q92,-12 64,-24" fill="none" stroke="#2E5E8C" stroke-width="10"/>'
    g += '<ellipse cx="0" cy="-90" rx="74" ry="16" fill="#6A3A1E"/><ellipse cx="-14" cy="-92" rx="30" ry="6" fill="#8E5A32"/>'
    g += '<path d="M-20,-120 Q-30,-140 -16,-160 M10,-120 Q0,-146 16,-166" stroke="#C9B9A0" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'
    return g + '</g>'


def cup_small(x, y, s=1.0, c="#FFFFFF"):
    return (f'<ellipse cx="{x}" cy="{y+4*s}" rx="{30*s}" ry="{7*s}" fill="#E3DCCD"/>'
            f'<path d="M{x-20*s},{y-30*s} L{x+20*s},{y-30*s} Q{x+18*s},{y} {x},{y+2*s} Q{x-18*s},{y} {x-20*s},{y-30*s} Z" fill="{c}" stroke="#2E5E8C" stroke-width="{3*s}"/>'
            f'<ellipse cx="{x}" cy="{y-30*s}" rx="{20*s}" ry="{4*s}" fill="#6A3A1E"/>')


def scale_dial(kg, x=320, y=300, s=1.0):
    """Bathroom scale seen from the front with a dial showing kg."""
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<rect x="-150" y="-40" width="300" height="150" rx="40" fill="#E8E2D2" stroke="#9A8F7C" stroke-width="5"/>'
    g += '<rect x="-150" y="80" width="300" height="30" rx="14" fill="#BDB3A0"/>'
    g += '<circle cx="0" cy="14" r="56" fill="#FFFFFF" stroke="#2A2620" stroke-width="5"/>'
    for i in range(-4, 5):
        import math
        a = math.radians(-90 + i * 20)
        g += f'<line x1="{44*math.cos(a):.1f}" y1="{14+44*math.sin(a):.1f}" x2="{52*math.cos(a):.1f}" y2="{14+52*math.sin(a):.1f}" stroke="#2A2620" stroke-width="3"/>'
    import math
    a = math.radians(-90 + (kg - 80) * 2)
    g += f'<line x1="0" y1="14" x2="{40*math.cos(a):.1f}" y2="{14+40*math.sin(a):.1f}" stroke="#C8323C" stroke-width="5" stroke-linecap="round"/><circle cx="0" cy="14" r="6" fill="#2A2620"/>'
    g += '</g>'
    return g


def kg_tag(text, x=320, y=110):
    return (f'<rect x="{x-110}" y="{y-44}" width="220" height="74" rx="16" fill="{BLACK}"/>'
            f'<text x="{x}" y="{y+10}" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="42" fill="{GOLD2}">{text}</text>')


# ---------------------------------------------------------------- scenes
def dining(items=(), cloth="#FBF8EE"):
    """Room wall + a long dining table with cloth seen from the front; items: list of (fn, x, scale)."""
    g = ('<rect width="640" height="480" fill="#EFE6D4"/><rect y="400" width="640" height="80" fill="#C9B18A"/>'
         '<rect x="430" y="60" width="160" height="200" rx="6" fill="#8E5A32"/><rect x="446" y="76" width="60" height="168" fill="#CFE3EE" opacity=".6"/><rect x="514" y="76" width="60" height="168" fill="#CFE3EE" opacity=".6"/>')
    return g


def table_front(y=330, cloth="#FBF8EE"):
    return (f'<rect x="20" y="{y}" width="600" height="26" rx="6" fill="{cloth}" stroke="#D8CFBE" stroke-width="3"/>'
            f'<path d="M20,{y+26} L620,{y+26} L610,{y+70} L30,{y+70} Z" fill="{cloth}" opacity=".9"/>'
            f'<rect x="60" y="{y+70}" width="18" height="80" fill="#6E4A2A"/><rect x="562" y="{y+70}" width="18" height="80" fill="#6E4A2A"/>')


def chair_back(x, y=330, c="#8E5A32"):
    return f'<rect x="{x-46}" y="{y-150}" width="92" height="160" rx="14" fill="{c}"/><rect x="{x-34}" y="{y-136}" width="68" height="110" rx="10" fill="{_sh(c)}"/>'


def _sh(c):
    return {"#8E5A32": "#A8703F", "#5E3F25": "#7A5534"}.get(c, c)


def spread(y=330, which=("fish", "chicken", "rice", "salad", "fruit")):
    """Dishes on the table top, small."""
    pos = {1: [320], 2: [220, 420], 3: [150, 320, 490], 4: [110, 250, 390, 530], 5: [90, 205, 320, 435, 550], 6: [80, 180, 280, 380, 480, 570]}[len(which)]
    g = ''
    for k, x in zip(which, pos):
        g += DISH[k](x, y + 6, 0.36)
    return g


def _plate_small(fn):
    return lambda x, y, s: plate(x, y, 0.85 * s / 0.36 * 0.36 * 2.2) + fn(x, y - 14 * s / 0.36 * 0.36 * 2.2, s * 1.6)


DISH = {
    "fish": lambda x, y, s: plate(x, y, s * 1.25) + fish(x, y - 18 * s, s * 0.85),
    "chicken": lambda x, y, s: plate(x, y, s * 1.25) + chicken(x, y - 40 * s, s * 0.85),
    "meat": lambda x, y, s: plate(x, y, s * 1.25) + meat(x, y - 30 * s, s * 0.85),
    "rice": lambda x, y, s: rice(x, y - 30 * s, s * 0.9),
    "salad": lambda x, y, s: salad(x, y - 30 * s, s * 0.85),
    "bread": lambda x, y, s: bread(x, y - 30 * s, s * 0.7),
    "fruit": lambda x, y, s: fruit_basket(x, y - 30 * s, s * 0.75),
    "dates": lambda x, y, s: dates(x, y - 30 * s, s * 0.85),
    "grapes": lambda x, y, s: grapes(x, y - 70 * s, s * 0.9),
    "tea": lambda x, y, s: tea(x, y, s * 1.1),
    "coffee": lambda x, y, s: coffee(x, y, s * 0.9),
    "water": lambda x, y, s: water(x, y, s * 0.9),
    "milk": lambda x, y, s: milk(x, y, s * 0.9),
    "juice": lambda x, y, s: juice(x, y, s * 0.9),
}


def restaurant():
    g = ('<rect width="640" height="480" fill="#2A2620"/><rect y="400" width="640" height="80" fill="#5E3F25"/>'
         '<rect x="0" y="40" width="640" height="56" fill="#1E1A17"/>'
         f'<text x="320" y="80" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="32" fill="{GOLD2}">مَطْعَم</text>')
    for x in (100, 320, 540):
        g += f'<path d="M{x},96 L{x},140" stroke="{GOLD}" stroke-width="3"/><path d="M{x-30},170 Q{x},130 {x+30},170 Z" fill="{GOLD}"/><circle cx="{x}" cy="174" r="10" fill="#FBE7A8"/>'
    g += '<rect x="0" y="200" width="640" height="200" fill="#3A332B"/>'
    return g


def cabin():
    g = '<rect width="640" height="480" fill="#E8EEF2"/><path d="M0,0 L640,0 L640,60 Q320,110 0,60 Z" fill="#D5DEE5"/>'
    for x in (70, 250, 430, 610):
        g += f'<rect x="{x-34}" y="120" width="68" height="90" rx="30" fill="#9FC3D8" stroke="#FFFFFF" stroke-width="8"/>'
    g += '<rect y="400" width="640" height="80" fill="#7F8C96"/><rect y="400" width="640" height="10" fill="#6B7882"/>'
    return g


def seat(x, y=400, c="#2E5E8C"):
    return f'<rect x="{x-60}" y="{y-200}" width="120" height="210" rx="26" fill="{c}"/><rect x="{x-48}" y="{y-196}" width="96" height="40" rx="12" fill="#FFFFFF" opacity=".8"/>'


def tray(x, y, w=150, items=()):
    g = f'<rect x="{x-w/2}" y="{y}" width="{w}" height="14" rx="4" fill="#9AA3AD"/>'
    for i, k in enumerate(items):
        xx = x - w / 2 + (i + 0.5) * w / len(items)
        g += DISH[k](xx, y + 2, 0.22 if k not in ("tea", "coffee", "water", "milk", "juice") else 0.3)
    return g


def trolley(x, y=400, items=("grapes",)):
    g = f'<rect x="{x-50}" y="{y-150}" width="100" height="150" rx="8" fill="#C9CED3" stroke="#9AA3AD" stroke-width="4"/><rect x="{x-56}" y="{y-162}" width="112" height="14" rx="5" fill="#9AA3AD"/>'
    g += f'<circle cx="{x-34}" cy="{y+4}" r="8" fill="#555"/><circle cx="{x+34}" cy="{y+4}" r="8" fill="#555"/>'
    for i, k in enumerate(items):
        g += DISH[k](x - 20 + i * 40, y - 160, 0.3)
    return g


def menu(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-8)"><rect x="-40" y="-56" width="80" height="112" rx="6" fill="{BLACK}"/>'
            f'<rect x="-32" y="-48" width="64" height="96" rx="4" fill="none" stroke="{GOLD}" stroke-width="3"/>'
            + "".join(f'<line x1="-20" y1="{yy}" x2="20" y2="{yy}" stroke="{GOLD2}" stroke-width="4"/>' for yy in (-24, -8, 8, 24)) + '</g>')


def cross(x, y, r=60):
    return f'<path d="M{x-r},{y-r} L{x+r},{y+r} M{x+r},{y-r} L{x-r},{y+r}" stroke="#C8323C" stroke-width="12" stroke-linecap="round"/>'


def tick(x, y, r=30):
    return f'<path d="M{x-r},{y} L{x-r/3},{y+r*.7} L{x+r},{y-r*.7}" stroke="#2E7D6B" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def framed(left, right, cross_right=False):
    """Two framed items side by side (A vs B)."""
    g = card() + '<rect x="30" y="60" width="270" height="340" rx="24" fill="#FFFFFF"/><rect x="340" y="60" width="270" height="340" rx="24" fill="#FFFFFF"/>'
    sc = lambda k: 1.05 if k in ('tea', 'coffee', 'water', 'milk', 'juice') else 0.9 if k in ('fish', 'chicken', 'meat') else 1.1
    g += DISH[left](165, 290 if left not in ('tea', 'coffee', 'water', 'milk', 'juice') else 330, sc(left)) + DISH[right](475, 290 if right not in ('tea', 'coffee', 'water', 'milk', 'juice') else 330, sc(right))
    return g
