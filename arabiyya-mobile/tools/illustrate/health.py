"""Health for Unit 15: body parts and organs, doctors and clinics, symptoms, medicine, check-ups, tens/hundred/thousand, dialogue scenes."""
import math
import random
import sys; sys.path.insert(0, '.')
from hajj import *  # noqa
from hajj import T_, P, sparkle, plate_no, split
from art import two
from art import CAST, person, svg, room, GOLD, GOLD2, BLACK, SKIN, label, _shade
from kit import card
from daily import clock, sleeper, newspaper, car
from work import clinic_bg, hospital, nurse_cap
from study import classroom, desk
from food import fruit_basket, salad, tomato, scale_dial, apple, orange, banana, grapes, cup_small
from weather import thermo, sky
from home import sofa, bed, living

CAST.update({
    "masud": dict(g="m", skin="m", top="shirt", cloth="#5A4E7A", hair="black", beard="short"),
    "mahmud15": dict(g="m", skin="l", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="short"),
    "student15": dict(g="m", skin="t", top="polo", cloth="#2E7D6B", hair="black", beard="none"),
    "wife15": dict(g="f", skin="m", top="abaya", cloth="#2A2A2E", hijab="#2A2A2E"),
    "husband15": dict(g="m", skin="l", top="shirt", cloth="#E8E2D2", hair="grey", beard="short", wide=24),
    "badr15": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="none"),
    "omar15": dict(g="m", skin="m", top="polo", cloth="#2E5E8C", hair="black", beard="none"),
    "fatima15": dict(g="f", skin="m", top="dress", cloth="#7B2D3B", hijab="#F3EBD8"),
    "jadd": dict(g="m", skin="t", top="thobe", cloth="#F3EBD8", head="cap", hair="grey", beard="full"),
    "grandson": dict(g="m", skin="t", top="shirt", cloth="#2E5E8C", hair="black", beard="none"),
})
RED = "#C8323C"


def glow(cx, cy, r, c=GOLD):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" opacity=".22"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="6" stroke-dasharray="14 10"/>')


def pain_marks(cx, cy, r=60, c=RED, n=5):
    g = ""
    for i in range(n):
        a = math.radians(-150 + i * (120 / max(1, n - 1)))
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        dx, dy = math.cos(a) * 22, math.sin(a) * 22
        g += f'<path d="M{x:.0f},{y:.0f} l{dx*0.5-dy*0.3:.0f},{dy*0.5+dx*0.3:.0f} l{dx*0.5+dy*0.3:.0f},{dy*0.5-dx*0.3:.0f}" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return g


# ---------------------------------------------------------------- organs and parts
def ear_big(x=320, y=240, s=1.0, skin=SKIN["m"]):
    d = _shade(skin, 0.8)
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,-120 C40,-170 120,-90 100,0 C90,60 40,70 30,120 C20,170 -50,170 -60,110 C-66,70 -30,60 -40,20 C-60,-30 -110,-90 -60,-120 Z" fill="{skin}"/>'
            f'<path d="M-30,-80 C30,-110 80,-60 68,0 C60,40 20,50 10,90" stroke="{d}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M-10,-30 C20,-40 30,0 0,20" stroke="{d}" stroke-width="12" fill="none" stroke-linecap="round"/></g>')


def nose_profile(x=320, y=240, s=1.0, skin=SKIN["m"]):
    d = _shade(skin, 0.82)
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-200,-260 L-20,-260 Q10,-120 90,10 Q110,50 70,70 Q40,90 10,70 L-20,90 Q-40,150 -20,260 L-200,260 Z" fill="{skin}"/>'
            f'<path d="M10,70 Q30,40 60,50" stroke="{d}" stroke-width="8" fill="none" stroke-linecap="round"/><ellipse cx="30" cy="62" rx="16" ry="8" fill="{d}"/></g>')


def mouth_teeth(x=320, y=250, s=1.0, skin=SKIN["m"]):
    t = "".join(f'<rect x="{-130 + i*37}" y="-34" width="33" height="44" rx="8" fill="#FFFFFF" stroke="#E6E0D4" stroke-width="2"/>' for i in range(7))
    b = "".join(f'<rect x="{-112 + i*37}" y="22" width="33" height="34" rx="8" fill="#FFFFFF" stroke="#E6E0D4" stroke-width="2"/>' for i in range(6))
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-200" width="520" height="400" fill="{skin}"/>'
            f'<path d="M-180,-40 Q0,-90 180,-40 Q150,120 0,130 Q-150,120 -180,-40 Z" fill="#7A2A2A"/>{t}{b}'
            f'<path d="M-180,-40 Q0,-90 180,-40" stroke="#B0584E" stroke-width="18" fill="none" stroke-linecap="round"/>'
            f'<path d="M-180,-40 Q-150,120 0,130 Q150,120 180,-40" stroke="#B0584E" stroke-width="18" fill="none" stroke-linecap="round"/></g>')


def heart_organ(x=320, y=250, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-90 L-40,-150 M10,-100 L10,-160 M50,-90 Q80,-140 110,-130" stroke="#3E6FB0" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="M0,-80 C-60,-140 -150,-90 -130,0 C-115,70 -40,120 10,150 C60,110 130,60 130,-10 C130,-90 50,-120 0,-80 Z" fill="#C8323C"/>'
            f'<path d="M-60,-60 C-90,-20 -80,40 -40,80" stroke="#E0675F" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M20,-60 Q10,20 50,90" stroke="#9E2229" stroke-width="6" fill="none"/></g>')


def kidney(x, y, s=1.0, flip=1):
    return (f'<g transform="translate({x},{y}) scale({s*flip},{s})"><path d="M-10,-110 C-90,-110 -100,0 -80,60 C-60,120 30,130 40,70 C46,30 10,20 20,-10 C30,-40 60,-50 50,-80 C40,-110 20,-110 -10,-110 Z" fill="#A8453E"/>'
            f'<path d="M30,-10 Q70,0 110,-10" stroke="#3E6FB0" stroke-width="12" fill="none"/><path d="M28,10 Q70,30 110,30" stroke="#C8323C" stroke-width="12" fill="none"/>'
            f'<path d="M40,20 Q50,90 30,160" stroke="#E8C266" stroke-width="10" fill="none"/></g>')


def w_ear():
    return svg(card("#E9E4D8") + ear_big(320, 240, 1.2))


def w_nose():
    return svg(card("#E9E4D8") + '<g transform="translate(0,0)">' + nose_profile(320, 240, 0.85) + '</g>')


def w_teeth():
    return svg('<rect width="640" height="480" fill="#D9A47A"/>' + mouth_teeth(320, 240, 1.3))


def w_heart():
    return svg('<rect width="640" height="480" fill="#F3EBD8"/>' + heart_organ(320, 260, 1.25))


def w_kidney():
    return svg(card("#E9E4D8") + kidney(240, 250, 1.1, 1) + kidney(400, 250, 1.1, -1))


def w_throat():
    g = card("#E9E4D8") + person("masud", 320, 690, 1.8, "stand", 1)
    return svg(g + glow(320, 690 - 211 * 1.8, 58))


def w_chest():
    g = card("#E9E4D8") + person("husband15", 320, 560, 1.3, "stand", 1)
    return svg(g + glow(320, 560 - 140 * 1.3, 95))


PARTS = {"head": (-270, 0, 52), "ear": (-266, 38, 22), "nose": (-262, 0, 16), "heart": (-150, 24, 26), "chest": (-150, 0, 58)}


def body_spot(part):
    """Whole figure (hips up) with one part circled: for 'find it on the body'."""
    base, s = 470, 1.25
    g = '<rect width="640" height="480" fill="#EAF1F2"/>' + person("student15", 320, base + 30, s, "stand", 1)
    yy, dx, r = PARTS[part]
    cx, cy = 320 + dx * s, base + 30 + yy * s
    if part == "heart":
        g += f'<g transform="translate({cx},{cy}) scale(.22)">{heart_organ(0, 0, 1)}</g>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r*s}" fill="none" stroke="{RED}" stroke-width="6"/>'
    g += f'<line x1="{cx + r*s*0.7}" y1="{cy - r*s*0.7}" x2="560" y2="70" stroke="{RED}" stroke-width="4"/><circle cx="560" cy="70" r="26" fill="{RED}"/>' + T_(560, 82, "؟", 32, "#FFFFFF")
    return svg(g)


# ---------------------------------------------------------------- people, places
def dentist_chair(x=200, y=400):
    return (f'<g transform="translate({x},{y})"><rect x="-20" y="-60" width="40" height="60" fill="#9AA3AD"/><path d="M-150,-60 L120,-60 L120,-100 L-60,-100 L-160,-200 L-190,-180 Z" fill="#3E8E8A"/>'
            f'<line x1="140" y1="-300" x2="140" y2="-60" stroke="#9AA3AD" stroke-width="8"/><path d="M60,-300 L140,-300" stroke="#9AA3AD" stroke-width="8"/><ellipse cx="60" cy="-290" rx="36" ry="18" fill="#F8D25A"/></g>')


def lying_head(x, y, p, s=1.0):
    q = CAST[p]
    skin = SKIN[q["skin"]]
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="38" fill="{skin}"/><path d="M-38,-6 Q-34,-44 0,-40 Q34,-44 38,-6 Q24,-26 0,-28 Q-24,-26 -38,-6 Z" fill="#1E1A17" transform="rotate(-60)"/>'
            f'<ellipse cx="4" cy="14" rx="14" ry="10" fill="#7A2A2A"/><circle cx="-12" cy="-6" r="3.5" fill="#1E1A17"/><circle cx="14" cy="-10" r="3.5" fill="#1E1A17"/></g>')


def w_dentist():
    g = clinic_bg() + dentist_chair(250, 400) + lying_head(130, 230, "boy", 1.0)
    g += '<path d="M150,260 L380,300 L380,330 L150,300 Z" fill="#E2B85A"/>'
    g += P("doctor_m", 470, 520, 1.0, "point", -1, turn=-1)
    g += '<line x1="340" y1="230" x2="170" y2="236" stroke="#9AA3AD" stroke-width="6"/><circle cx="168" cy="236" r="10" fill="#C9D3DB" stroke="#9AA3AD" stroke-width="3"/>'
    g += '<g transform="translate(560,110) scale(.5)"><path d="M-50,-60 Q0,-90 50,-60 Q70,0 40,80 Q25,100 15,40 Q0,20 -15,40 Q-25,100 -40,80 Q-70,0 -50,-60 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="6"/></g>'
    return svg(g)


def head_mirror(x, base, s):
    return f'<g transform="translate({x},{base}) scale({s})"><path d="M-38,-300 Q0,-318 38,-300" stroke="#2A2620" stroke-width="6" fill="none"/><circle cx="0" cy="-312" r="16" fill="#E8EEF2" stroke="#9AA3AD" stroke-width="4"/></g>'


def w_ent():
    g = clinic_bg() + '<g transform="translate(470,145) scale(.35)">' + ear_big(0, 0, 1) + '</g>'
    g += P("masud", 180, 500, 1.0, "stand", 1, turn=1) + P("doctor_m", 430, 500, 1.0, "point", -1, turn=-1) + head_mirror(430, 500, 1.0)
    return svg(g)


def w_left():
    g = card("#E9E4D8") + clock(320, 240, 170, 9, 30)
    g += '<path d="M320,240 L320,70 A170,170 0 0 1 320,410 Z" fill="none"/>'
    g += f'<path d="M320,240 L320,410 A170,170 0 0 1 320,70 Z" fill="{GOLD}" opacity=".28"/>'
    return svg(g)


def w_appointment():
    g = card("#E9E4D8") + '<rect x="120" y="100" width="240" height="280" rx="18" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/><rect x="120" y="100" width="240" height="60" rx="18" fill="' + RED + '"/>'
    g += "".join(f'<rect x="{150 + c*44}" y="{190 + r*44}" width="32" height="30" rx="5" fill="{GOLD if (r, c) == (1, 2) else "#E8E2D2"}"/>' for r in range(4) for c in range(4))
    g += clock(450, 300, 90, 10)
    return svg(g)


def ouch(p, x=320, base=520, s=1.15, spot="cheek", bg="living", extra=""):
    g = room(bg) + person(p, x, base, s, "self", 1)
    hy = base - 270 * s
    if spot == "cheek":
        g += pain_marks(x + 30 * s, hy, 70 * s)
    elif spot == "head":
        g += pain_marks(x, hy - 30 * s, 75 * s, n=7)
    elif spot == "chest":
        g += pain_marks(x, base - 150 * s, 80 * s)
    elif spot == "ear":
        g += pain_marks(x + 40 * s, hy, 60 * s)
    return svg(g + extra)


def hand_on(x, y, skin):
    return f'<ellipse cx="{x}" cy="{y}" rx="18" ry="22" fill="{skin}" stroke="{_shade(skin,0.85)}" stroke-width="2"/>'


def w_severe():
    return ouch("masud", spot="ear", extra=hand_on(320 + 40 * 1.15, 520 - 266 * 1.15, SKIN["m"]))


def w_pain():
    return ouch("mahmud15", spot="cheek", extra=hand_on(320 + 26 * 1.15, 520 - 250 * 1.15, SKIN["l"]))


def w_headache():
    return ouch("husband15", spot="head", extra=hand_on(320, 520 - 300 * 1.15, SKIN["l"]))


def tissue(x, y, s=1.0):
    return f'<g transform="translate({x},{y}) scale({s})"><path d="M-30,-26 L30,-30 L34,26 L-28,30 Z" fill="#FFFFFF" stroke="#D8D6D0" stroke-width="3"/></g>'


def w_cold():
    g = room("living") + person("mahmud15", 300, 520, 1.15, "drink", 1)
    g = g.replace('fill="#CFE3EE" stroke="#FFFFFF"', 'fill="#FFFFFF" stroke="#D8D6D0"')
    g += "".join(f'<circle cx="{380 + i*18}" cy="{180 + (i % 3) * 14}" r="5" fill="#9FC3D8"/>' for i in range(8))
    return svg(g)


def ambulance(x=320, y=400, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-230" y="-230" width="300" height="200" rx="16" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="5"/>'
            f'<path d="M70,-170 L160,-170 L220,-100 L220,-30 L70,-30 Z" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="5"/><path d="M90,-160 L150,-160 L196,-104 L90,-104 Z" fill="#BFDDEB"/>'
            f'<rect x="-230" y="-120" width="450" height="24" fill="{RED}"/><rect x="-110" y="-205" width="26" height="70" fill="{RED}"/><rect x="-132" y="-183" width="70" height="26" fill="{RED}"/>'
            f'<rect x="-60" y="-250" width="60" height="22" rx="6" fill="#3E6FB0"/><rect x="0" y="-250" width="30" height="22" rx="6" fill="{RED}"/>'
            f'<circle cx="-140" cy="-30" r="36" fill="#2A2620"/><circle cx="-140" cy="-30" r="14" fill="#9AA3AD"/><circle cx="140" cy="-30" r="36" fill="#2A2620"/><circle cx="140" cy="-30" r="14" fill="#9AA3AD"/></g>')


def w_ambulance():
    return svg(sky("#CFE6F2") + '<rect y="380" width="640" height="100" fill="#C9C2B4"/>' + ambulance(320, 430, 1.05))


def w_meets():
    return two("masud", "doctor_m", "shake", "clinic")


def pills(x, y, s=1.0):
    cols = ["#C8323C", "#F2C230", "#3E6FB0", "#FFFFFF", "#2E8B57"]
    return f'<g transform="translate({x},{y}) scale({s})">' + "".join(
        f'<rect x="{-50 + (i % 4)*28}" y="{-14 + (i // 4)*22}" width="24" height="12" rx="6" fill="{cols[i % 5]}" stroke="#9AA3AD" stroke-width="1.5" transform="rotate({(i*37) % 60 - 30},{-38 + (i % 4)*28},{-8 + (i // 4)*22})"/>' for i in range(8)) + '</g>'


def w_taking():
    g = room("living") + person("husband15", 300, 520, 1.15, "drink", 1) + '<rect x="470" y="330" width="140" height="70" fill="#8E5A32"/>' + pills(540, 310, 1.0)
    return svg(g)


def bandage_head(x, base, s):
    hy = -270
    return f'<g transform="translate({x},{base}) scale({s})"><path d="M-40,{hy-22} Q0,{hy-40} 40,{hy-22} L40,{hy-6} Q0,{hy-24} -40,{hy-6} Z" fill="#FFFFFF" stroke="#D8D6D0" stroke-width="2"/><rect x="10" y="{hy-30}" width="16" height="16" fill="{RED}" opacity=".7"/></g>'


def w_injured():
    g = room("clinic") + person("omar15", 320, 520, 1.15, "hold", 1) + bandage_head(320, 520, 1.15)
    g = g.replace(f'fill="{GOLD}"/><rect x="4" y="4" width="28" height="42" fill="#F3EBD8"/><rect x="36" y="4" width="28" height="42" fill="#F3EBD8"/>', f'fill="#FFFFFF"/>')
    g += f'<path d="M{320-50},{520-200} L{320+40},{520-90}" stroke="#FFFFFF" stroke-width="16" opacity=".9"/>'
    return svg(g)


def report(x=320, y=240, s=1.0, title="تَقْريرٌ طِبِّيٌّ"):
    g = f'<g transform="translate({x},{y}) scale({s})"><rect x="-160" y="-200" width="320" height="400" rx="12" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/>'
    g += f'<rect x="-120" y="-176" width="26" height="70" fill="{RED}"/><rect x="-142" y="-154" width="70" height="26" fill="{RED}"/>'
    g += T_(40, -130, title, 30, "#15120D")
    g += "".join(f'<rect x="-130" y="{-70 + i*40}" width="{220 - (i*37) % 90}" height="10" rx="5" fill="#C9BFA8"/>' for i in range(6))
    g += f'<path d="M40,160 q20,-30 40,0 t40,0" stroke="#2E5E8C" stroke-width="4" fill="none"/></g>'
    return g


def w_report():
    return svg(card("#E9E4D8") + report(300, 240, 1.0) + f'<g transform="translate(470,330) rotate(30)"><rect x="-8" y="-110" width="16" height="200" rx="6" fill="#2E5E8C"/><path d="M-8,90 L8,90 L0,116 Z" fill="#2A2620"/></g>')


def w_advises():
    g = room("clinic") + person("doctor_f", 190, 520, 1.05, "talk", 1, turn=1) + person("masud", 470, 520, 1.05, "stand", -1, turn=-1)
    g += (f'<rect x="210" y="40" width="200" height="90" rx="22" fill="#FFFFFF" stroke="{GOLD}" stroke-width="4"/><path d="M240,128 L222,160 L268,128 Z" fill="#FFFFFF" stroke="{GOLD}" stroke-width="4"/>'
          f'<rect x="236" y="120" width="36" height="12" fill="#FFFFFF"/>' + f'<g transform="translate(270,86) scale(.16)">{bed(0, 80, 1)}</g>' + pills(370, 86, 0.6))
    return svg(g)


def w_rest():
    return svg(sleeper("husband15"))


def medicine_box(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-90" y="-60" width="180" height="120" rx="8" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="4"/>'
            f'<rect x="-90" y="-60" width="180" height="34" rx="8" fill="#3E8E8A"/><rect x="-14" y="-10" width="28" height="60" fill="{RED}"/><rect x="-30" y="6" width="60" height="28" fill="{RED}"/></g>')


def bottle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-130" width="80" height="130" rx="14" fill="#B5652A" opacity=".85"/><rect x="-30" y="-160" width="60" height="34" rx="6" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="3"/>'
            f'<rect x="-36" y="-90" width="72" height="50" fill="#FFFFFF"/></g>')


def w_medicine():
    return svg(card("#E9E4D8") + medicine_box(230, 300, 1.2) + bottle(440, 380, 1.2) + pills(330, 420, 1.0))


def w_rose():
    g = card("#E9E4D8") + thermo(280, 250, 1.1, 0.92)
    g += f'<path d="M440,380 L440,120 M400,170 L440,120 L480,170" stroke="{RED}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(g)


def w_absent():
    g = classroom("") + desk(150, 430) + desk(320, 430) + desk(490, 430)
    g += person("student15", 150, 470, 0.65, "stand", 1) + person("boy", 490, 470, 0.65, "stand", -1)
    g += f'<circle cx="320" cy="360" r="90" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="14 10"/>' + T_(320, 380, "؟", 70, RED)
    return svg(g)


def tick_badge(x, y, r=46):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#2E8B57"/><path d="M{x-r*0.45},{y} L{x-r*0.1},{y+r*0.35} L{x+r*0.5},{y-r*0.35}" stroke="#FFFFFF" stroke-width="{r*0.2}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'


def w_healthy():
    return svg(sky("#CFE6F2") + '<rect y="380" width="640" height="100" fill="#8DBE62"/>' + person("student15", 300, 520, 1.15, "wave", -1) + tick_badge(500, 120))


def stethoscope_on(x, y):
    return f'<path d="M{x},{y} Q{x+40},{y-60} {x+90},{y-40}" stroke="#3A3F4A" stroke-width="6" fill="none"/><circle cx="{x}" cy="{y}" r="12" fill="#9AA3AD" stroke="#3A3F4A" stroke-width="3"/>'


def w_examines():
    g = room("clinic") + person("husband15", 200, 520, 1.05, "stand", 1, turn=1) + person("doctor_m", 470, 520, 1.05, "shake", -1, turn=-1)
    g += stethoscope_on(250, 380)
    return svg(g)


def gauge(x=320, y=250, s=1.0, val=0.6):
    a = math.radians(-220 + val * 260)
    ticks = "".join(f'<line x1="{x + 110*s*math.cos(math.radians(-220 + i*26)):.0f}" y1="{y + 110*s*math.sin(math.radians(-220 + i*26)):.0f}" x2="{x + 128*s*math.cos(math.radians(-220 + i*26)):.0f}" y2="{y + 128*s*math.sin(math.radians(-220 + i*26)):.0f}" stroke="#2A2620" stroke-width="4"/>' for i in range(11))
    return (f'<circle cx="{x}" cy="{y}" r="{150*s}" fill="#3A3F4A"/><circle cx="{x}" cy="{y}" r="{138*s}" fill="#FFFFFF"/>{ticks}'
            f'<path d="M{x + 120*s*math.cos(math.radians(30)):.0f},{y + 120*s*math.sin(math.radians(30)):.0f} A{120*s},{120*s} 0 0 0 {x + 120*s*math.cos(math.radians(-20)):.0f},{y + 120*s*math.sin(math.radians(-20)):.0f}" stroke="{RED}" stroke-width="10" fill="none"/>'
            f'<line x1="{x}" y1="{y}" x2="{x + 100*s*math.cos(a):.0f}" y2="{y + 100*s*math.sin(a):.0f}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="{12*s}" fill="#2A2620"/>')


def w_pressure():
    return svg(card("#E9E4D8") + gauge(300, 240, 1.15, 0.72) + '<path d="M450,300 Q540,320 560,420" stroke="#3A3F4A" stroke-width="10" fill="none"/><ellipse cx="560" cy="430" rx="30" ry="40" fill="#2A2620"/>')


def w_result():
    g = card("#E9E4D8") + '<rect x="150" y="70" width="340" height="340" rx="12" fill="#FFFFFF" stroke="#D8CFB8" stroke-width="4"/>'
    for i, (v, c) in enumerate(((0.8, "#2E8B57"), (0.55, "#2E8B57"), (0.92, RED), (0.4, "#2E8B57"), (0.7, "#E2B85A"))):
        g += f'<rect x="180" y="{110 + i*58}" width="250" height="30" rx="8" fill="#EFE9DC"/><rect x="180" y="{110 + i*58}" width="{250*v:.0f}" height="30" rx="8" fill="{c}"/>'
    return svg(g + tick_badge(470, 380, 40))


def w_weight():
    return svg(room("living") + person("fatman", 260, 500, 1.05, "stand", 1) + scale_dial(96, 490, 360, 0.75))


def w_scale():
    return svg(card("#E9E4D8") + scale_dial(82, 320, 250, 1.4))


def candy(x, y, c, r=0):
    return (f'<g transform="translate({x},{y}) rotate({r})"><path d="M-46,0 L-70,-20 L-70,20 Z M46,0 L70,-20 L70,20 Z" fill="{c}"/><ellipse rx="44" ry="26" fill="{c}"/>'
            f'<path d="M-20,-20 Q0,0 -20,20 M10,-24 Q30,0 10,24" stroke="#FFFFFF" stroke-width="5" fill="none" opacity=".7"/></g>')


def lolly(x, y, c):
    return f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+120}" stroke="#F3EBD8" stroke-width="8"/><circle cx="{x}" cy="{y}" r="48" fill="{c}"/><path d="M{x},{y} m-30,0 a30,30 0 1 1 30,30 a20,20 0 1 1 -20,-20" stroke="#FFFFFF" stroke-width="6" fill="none"/>'


def w_sweets():
    g = card("#E9E4D8") + lolly(200, 190, "#C8323C") + lolly(450, 170, "#2E8B57")
    for x, y, c, r in ((180, 360, "#E2B85A", -10), (300, 330, "#7B2D3B", 20), (420, 370, "#3E6FB0", -25), (310, 410, "#E98A2B", 5), (520, 330, "#C8323C", 30)):
        g += candy(x, y, c, r)
    return svg(g)


def carrot(x, y, r=0):
    return f'<g transform="translate({x},{y}) rotate({r})"><path d="M-18,-80 L18,-80 L0,80 Z" fill="#E98A2B"/><path d="M-6,-80 L-20,-120 M0,-80 L0,-126 M6,-80 L20,-120" stroke="#2E8B57" stroke-width="8" stroke-linecap="round"/></g>'


def cucumber(x, y, r=0):
    return f'<g transform="translate({x},{y}) rotate({r})"><rect x="-90" y="-22" width="180" height="44" rx="22" fill="#4F8A3C"/><rect x="-80" y="-14" width="160" height="8" rx="4" fill="#6FAA58"/></g>'


def pepper(x, y, c="#C8323C"):
    return f'<g transform="translate({x},{y})"><path d="M-40,-30 Q0,-56 40,-30 Q56,30 20,70 Q0,80 -20,70 Q-56,30 -40,-30 Z" fill="{c}"/><path d="M0,-40 L6,-70" stroke="#2E8B57" stroke-width="10" stroke-linecap="round"/></g>'


def vegetables(x=320, y=300, s=1.0):
    return (f'<g transform="translate({x - 320},{y - 300}) ">' + '<ellipse cx="320" cy="400" rx="250" ry="40" fill="#8E5A32"/>'
            + cucumber(250, 360, -8) + carrot(180, 290, -30) + carrot(220, 300, -14) + pepper(440, 320) + pepper(520, 340, "#F2C230") + tomato(340, 320, 1.4) + '</g>')


def w_vegetables():
    return svg(card("#E9E4D8") + vegetables())


def w_fruit():
    return svg(card("#E9E4D8") + fruit_basket(320, 340, 1.2))


def w_healthy_food():
    return svg(card("#E9E4D8") + vegetables())


def w_measures():
    g = room("clinic") + person("masud", 190, 520, 1.05, "shake", 1, turn=1) + person("doctor_m", 480, 520, 1.05, "stand", -1, turn=-1)
    g += '<rect x="250" y="390" width="60" height="40" rx="8" fill="#3A3F4A"/>' + gauge(400, 380, 0.35, 0.5)
    return svg(g)


# ---------------------------------------------------------------- numbers
def tens(n):
    g = card("#F3EBD8")
    if n < 100:
        k = n // 10
        rows = (k + 4) // 5
        for i in range(k):
            r, c = divmod(i, 5)
            x = 320 - (min(k, 5) - 1) * 50 + c * 100
            y0 = 240 - rows * 90 + r * 180 + 5
            g += "".join(f'<rect x="{x-20}" y="{y0 + j*17}" width="40" height="15" rx="3" fill="{GOLD if r % 2 == 0 else "#2E5E8C"}"/>' for j in range(10))
    elif n == 100:
        g += "".join(f'<rect x="{180 + c*28}" y="{100 + r*28}" width="25" height="25" rx="3" fill="{GOLD if r < 5 else "#2E5E8C"}"/>' for r in range(10) for c in range(10))
    else:
        for i in range(10):
            g += f'<g transform="translate({140 + i*18},{80 + i*14}) scale(.62)">' + "".join(
                f'<rect x="{c*28}" y="{r*28}" width="25" height="25" rx="3" fill="{GOLD if i % 2 == 0 else "#2E5E8C"}" stroke="#F3EBD8" stroke-width="2"/>' for r in range(10) for c in range(10)) + '</g>'
    return svg(g)


def ap_clock(h):
    return svg(card("#E9E4D8") + clock(300, 240, 160, h) + f'<g transform="translate(520,400) scale(.55)">{medicine_box(0, 0, 1)}</g>')


# ---------------------------------------------------------------- scenes
def waiting_bg():
    g = clinic_bg() + '<rect x="0" y="330" width="640" height="16" fill="#9AA3AD"/>'
    g += "".join(f'<rect x="{x}" y="346" width="70" height="54" rx="8" fill="#3E8E8A"/>' for x in (20, 560))
    return g


def d1():
    g = waiting_bg() + person("masud", 180, 500, 1.0, "talk", 1, turn=1) + person("mahmud15", 470, 500, 1.0, "self", -1, turn=-1)
    g += clock(560, 70, 50, 9, 30)
    return svg(g)


def d2():
    g = classroom("") + person("teacher", 190, 500, 1.0, "talk", 1, turn=1) + person("student15", 460, 500, 1.0, "hold", -1, turn=-1)
    g = g.replace(f'<rect width="68" height="50" rx="4" fill="{GOLD}"/>', '<rect width="68" height="50" rx="4" fill="#FFFFFF" stroke="#9AA3AD" stroke-width="3"/>', 1)
    return svg(g)


def d3():
    g = room("living") + person("wife15", 190, 500, 1.0, "talk", 1, turn=1) + person("husband15", 460, 500, 1.05, "stand", -1, turn=-1)
    g += f'<g transform="translate(560,380) scale(.45)">{fruit_basket(0, 0, 1)}</g>'
    return svg(g)


def badr(k):
    if k == 1:
        g = room("living") + person("badr15", 300, 520, 1.15, "drink", 1)
        g = g.replace('<path d="M-11,-30 L11,-30 L8,14 L-8,14 Z" fill="#CFE3EE" stroke="#FFFFFF" stroke-width="2.5" opacity=".95"/>', '<circle r="22" fill="#C8323C"/><line x1="0" y1="20" x2="0" y2="60" stroke="#F3EBD8" stroke-width="6"/>')
        return svg(g + candy(500, 400, "#E2B85A", 10))
    if k == 2:
        return ouch("badr15", spot="cheek", extra=hand_on(320 + 26 * 1.15, 520 - 250 * 1.15, SKIN["m"]))
    if k == 3:
        return svg(waiting_bg() + person("badr15", 300, 520, 1.1, "self", 1) + clock(560, 70, 50, 10))
    if k == 4:
        return w_dentist()
    if k == 5:
        g = room("living") + sofa(320, 420, 1.3) + person("badr15", 320, 470, 0.95, "hold", 1)
        g = g.replace(f'<rect width="68" height="50" rx="4" fill="{GOLD}"/>', '<rect width="68" height="50" rx="4" fill="#E8E2D2"/>', 1)
        return svg(g)
    g = sky("#CFE6F2") + '<rect y="380" width="640" height="100" fill="#8DBE62"/>' + person("badr15", 300, 520, 1.15, "wave", -1) + sparkle(480, 120, 20) + sparkle(150, 160, 14)
    return svg(g)


def r_omar():
    left = svg(clinic_bg() + dentist_chair(250, 400) + lying_head(130, 230, "omar15", 1.0) + '<path d="M150,260 L380,300 L380,330 L150,300 Z" fill="#2E5E8C"/>' + P("doctor_m", 470, 520, 1.0, "point", -1, turn=-1))
    right = svg(clinic_bg() + person("fatima15", 190, 520, 1.0, "stand", 1, turn=1) + person("doctor_f", 470, 520, 1.0, "shake", -1, turn=-1) + stethoscope_on(230, 380))
    return split(left, right, "عُمَرُ", "فاطِمَةُ")


def r_grandpa():
    g = '<rect width="640" height="480" fill="#1F2A3D"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#FFFFFF"/>' for x, y in ((40, 40), (600, 30), (580, 120), (60, 140)))
    g += hospital().replace('<rect width="640" height="480"', '<rect width="0" height="0"', 1)
    g += person("jadd", 220, 520, 0.85, "self", 1, turn=1) + person("grandson", 400, 520, 0.7, "stand", -1, turn=-1)
    return svg(g)
