"""People exactly in the look of the owner's sample picture (2026-12-24, "точно такие же"):
flat shapes with NO outline, folds and seams in a darker tone of the same colour, a rounded head with small
tall eyes, thick short brows and a filled smile, a big dark mass of hair with a fringe swept aside, a beard
hugging the jaw, a stand collar with a long placket, tapered sleeves with a cuff, soft mitten hands.
As in the sample: a handshake is right hand to right hand (the arm starts at the shoulder on the left of
the picture), a talking gesture uses the arm nearest to the partner, a wave uses the outer arm.
Arms turn only around the shoulder, so they never come off."""
import math
import art
from art import _shade, GOLD

SKIN2 = {"l": "#F9CD9B", "m": "#F6C28B", "t": "#DDA574", "d": "#AC7850"}
HAIR2 = {"black": "#3A2A28", "brown": "#5C3A2A", "grey": "#A39C95"}
MOUTH = "#8E3A3A"
EYE = "#1F1614"


def _rot(inner, angles, px, py, dur, begin=0.0):
    if not art.ANIM:
        return inner
    vals = ";".join(f"{a} {px:.1f} {py:.1f}" for a in angles)
    return (f'<g>{inner}<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/></g>')


def _taper(p0, c, p1, w0, w1, n=16):
    """A sleeve: a band along a curve, wide at the shoulder (w0), narrower at the cuff (w1), flat at the cuff."""
    left, right = [], []
    for i in range(n + 1):
        u = i / n
        x = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * c[0] + u * u * p1[0]
        y = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * c[1] + u * u * p1[1]
        dx = 2 * (1 - u) * (c[0] - p0[0]) + 2 * u * (p1[0] - c[0])
        dy = 2 * (1 - u) * (c[1] - p0[1]) + 2 * u * (p1[1] - c[1])
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = (w0 + (w1 - w0) * u) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    pts = left + right[::-1]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    cuff = (left[-2], right[-2])
    return d, cuff


def _sleeve(p0, c, p1, col, w0=62, w1=46):
    d, cuff = _taper(p0, c, p1, w0, w1)
    dark = _shade(col, 0.84)
    return (f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="{w0/2}" fill="{col}"/>'
            f'<path d="{d}" fill="{col}" stroke="{dark}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="{w0/2-2.2}" fill="{col}"/>'
            f'<path d="M{cuff[0][0]:.1f},{cuff[0][1]:.1f} L{cuff[1][0]:.1f},{cuff[1][1]:.1f}" stroke="{dark}" stroke-width="3" stroke-linecap="round"/>')


def _bent(p0, elbow, p1, col, w=54):
    """A bent arm (upper arm, elbow, forearm) as one soft band with a cuff line."""
    dark = _shade(col, 0.84)
    d = f"M{p0[0]:.1f},{p0[1]:.1f} L{elbow[0]:.1f},{elbow[1]:.1f} L{p1[0]:.1f},{p1[1]:.1f}"
    dx, dy = p1[0] - elbow[0], p1[1] - elbow[1]
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    cx, cy = p1[0] - dx / L * 6, p1[1] - dy / L * 6
    return (f'<path d="{d}" fill="none" stroke="{dark}" stroke-width="{w+5}" stroke-linecap="butt" stroke-linejoin="round"/>'
            f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="{w/2+2.5}" fill="{dark}"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="butt" stroke-linejoin="round"/>'
            f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="{w/2}" fill="{col}"/>'
            f'<path d="M{cx+nx:.1f},{cy+ny:.1f} L{cx-nx:.1f},{cy-ny:.1f}" stroke="{dark}" stroke-width="3" stroke-linecap="round"/>')


def hand_palm(skin, x, y, ang, flip=1, k=1.25):
    """Palm turned to us (waving): a soft mitten, fingers marked by three short lines, thumb to the side."""
    dk = _shade(skin, 0.88)
    d = ("M-17,4 L-19,-30 C-20,-44 -16,-58 -11,-58 C-8,-58 -7,-54 -6,-50 C-6,-60 -3,-66 2,-66 C6,-66 7,-60 8,-54 "
         "C9,-62 12,-64 15,-63 C19,-62 19,-54 19,-48 C21,-52 24,-52 26,-50 C29,-46 26,-30 25,-20 C24,-4 18,6 4,7 Z")
    thumb = "M-16,-6 C-28,-10 -36,-22 -37,-34 C-37,-42 -30,-42 -27,-36 C-24,-28 -20,-24 -16,-22 Z"
    lines = f'<path d="M-6,-50 L-5,-28 M8,-54 L8,-30 M19,-48 L18,-30" fill="none" stroke="{dk}" stroke-width="2.4" stroke-linecap="round"/>'
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang}) scale({flip*k},{k})">'
            f'<path d="{thumb}" fill="{skin}"/><path d="{d}" fill="{skin}"/>{lines}</g>')


def hand_offer(skin, x, y, face=1, k=1.2):
    """Open hand held out to the partner, palm up (talking, pointing): thumb up, fingers forward."""
    dk = _shade(skin, 0.88)
    d = ("M-4,10 C-10,0 -8,-12 2,-18 L16,-40 C20,-46 27,-42 25,-35 L19,-20 L52,-26 C60,-27 61,-18 54,-16 "
         "C60,-15 60,-7 53,-6 C57,-3 55,3 49,3 L24,10 C14,14 4,16 -4,10 Z")
    lines = f'<path d="M30,-17 L52,-21 M30,-9 L52,-11 M29,-1 L48,-2" fill="none" stroke="{dk}" stroke-width="2.4" stroke-linecap="round"/>'
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({face*k},{k})"><path d="{d}" fill="{skin}"/>{lines}</g>'


def hand_shake(skin, x, y, face=1, k=1.3):
    """Hand in a handshake: fingers wrapped around the partner's hand."""
    dk = _shade(skin, 0.86)
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({face*k},{k})">'
            f'<path d="M-26,-13 C-12,-22 8,-22 20,-14 C30,-8 30,6 22,13 C14,20 -6,18 -24,14 Z" fill="{skin}"/>'
            f'<path d="M-4,-18 C6,-28 20,-24 22,-14 C14,-12 6,-12 -4,-18 Z" fill="{skin}"/>'
            f'<path d="M-2,-17 C8,-12 16,-13 22,-14 M8,-2 C16,-1 22,2 25,5 M5,6 C13,7 18,10 21,13 M0,13 C6,14 10,16 13,18" fill="none" stroke="{dk}" stroke-width="2.4" stroke-linecap="round"/></g>')


def person(p, x, base, s=1.0, pose="stand", face=1, badge=None, turn=0):
    if isinstance(p, str):
        p = art.CAST[p]
    skin = SKIN2[p["skin"]]
    sk_dk = _shade(skin, 0.88)
    cloth = p["cloth"]
    top = p["top"]
    t = turn
    t0 = art._t(x)
    o = [f'<g transform="translate({x:.1f},{base:.1f}) scale({s:.3f})">']
    sh = 116 + p.get("wide", 0)   # half shoulder width
    sy = -184                     # shoulder line
    white = cloth.upper() in ("#FFFFFF", "#FAFAF7")
    col = "#F7F4F2" if (white or top == "coat") else cloth
    fold = "#D9D4DA" if (white or top == "coat") else _shade(col, 0.84)
    c = t * 12                    # collar and placket follow the turn of the head
    woman = p["g"] == "f"

    # --- torso: one flat shape with soft sloping shoulders; resting arms are part of it (seam lines)
    body = (f"M{-sh-8},70 L{-sh},{sy+96} C{-sh},{sy+40} {-sh+14},{sy+18} {-70},{sy+6} L{-34+c},{sy-14} L{34+c},{sy-14} L70,{sy+6} "
            f"C{sh-14},{sy+18} {sh},{sy+40} {sh},{sy+96} L{sh+8},70 Z")
    o.append(f'<path d="{body}" fill="{col}"/>')
    for side in (-1, 1):
        o.append(f'<path d="M{side*(sh-30)},{sy+34} C{side*(sh-46)},{sy+70} {side*(sh-44)},{sy+110} {side*(sh-40)},70" fill="none" stroke="{fold}" stroke-width="3" stroke-linecap="round"/>')
    if top in ("jacket", "coat"):
        inner = p.get("inner", "#FFFFFF") if top == "jacket" else cloth
        o.append(f'<path d="M{-26+c},{sy-14} L{-14+c},70 L{14+c},70 L{26+c},{sy-14} Z" fill="{inner}"/>')
        o.append(f'<path d="M{-28+c},{sy-12} L{-54+c},{sy+36} L{-36+c},{sy+46} L{-48+c},{sy+56} L{-12+c},{sy+190} '
                 f'M{28+c},{sy-12} L{54+c},{sy+36} L{36+c},{sy+46} L{48+c},{sy+56} L{12+c},{sy+190}" fill="none" stroke="{fold}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
    elif not woman:
        o.append(f'<path d="M{-36+c},{sy-20} Q{c},{sy+4} {36+c},{sy-20} L{38+c},{sy+2} Q{c},{sy+30} {-38+c},{sy+2} Z" fill="{col}"/>')
        o.append(f'<path d="M{-38+c},{sy+2} Q{c},{sy+30} {38+c},{sy+2}" fill="none" stroke="{fold}" stroke-width="3" stroke-linecap="round"/>')
        o.append(f'<path d="M{c-9},{sy+16} L{c-9},{sy+150} Q{c},{sy+160} {c+9},{sy+150} L{c+9},{sy+16}" fill="none" stroke="{fold}" stroke-width="3" stroke-linecap="round"/>')
        if top in ("kameez", "shirt", "polo"):
            o.append("".join(f'<circle cx="{c}" cy="{sy+50+i*32}" r="3.4" fill="{_shade(col,1.5)}"/>' for i in range(3)))
        if top == "vest":
            o.append(f'<path d="M{-sh+14},{sy+18} L-26,{sy+10} L-26,70 L{-sh},70 Z M{sh-14},{sy+18} L26,{sy+10} L26,70 L{sh},70 Z" fill="#E98A2B"/>')
    else:
        o.append(f'<path d="M{c-5},{sy+70} L{c-5},70 M{c+5},{sy+70} L{c+5},70" stroke="{GOLD}" stroke-width="2.2" opacity=".85" fill="none"/>')
        if top == "vest":
            o.append(f'<path d="M{-sh+14},{sy+18} L-26,{sy+10} L-26,70 L{-sh},70 Z M{sh-14},{sy+18} L26,{sy+10} L26,70 L{sh},70 Z" fill="#E98A2B"/>')
    if p.get("steth"):
        o.append(f'<path d="M-24,{sy} Q-34,{sy+80} 0,{sy+96} Q34,{sy+80} 24,{sy}" fill="none" stroke="#3A3F4A" stroke-width="5"/><circle cx="0" cy="{sy+102}" r="10" fill="#9AA3AD"/>')
    if p.get("bag"):
        o.append(f'<path d="M{-sh+24},{sy+16} L{sh-40},70" stroke="#4A382E" stroke-width="10" stroke-linecap="round"/>')
    if badge:
        o.append(f'<g transform="translate({sh-68},{sy+58}) scale(.4)">{art.flag(badge, 0, 0, 80)}</g>')

    # --- neck and head (the head nods a little while talking)
    hy = -262
    hx = t * 6
    head_d = (f"M{-49+hx},{hy-6} C{-50+hx},{hy-46} {-30+hx},{hy-60} {hx},{hy-60} C{30+hx},{hy-60} {50+hx},{hy-46} {49+hx},{hy-6} "
              f"C{49+hx},{hy+34} {32+hx},{hy+58} {hx},{hy+58} C{-32+hx},{hy+58} {-49+hx},{hy+34} {-49+hx},{hy-6} Z")
    h = [f'<path d="M-21,{hy+40} L-22,{sy-8} Q0,{sy+10} 22,{sy-8} L21,{hy+40} Z" fill="{skin}"/>'
         f'<path d="M-21,{hy+44} L21,{hy+44} L21.6,{hy+62} Q0,{hy+84} -21.6,{hy+62} Z" fill="{sk_dk}"/>']
    hc = HAIR2.get(p.get("hair", "black"), "#3A2A28")
    head = p.get("head")
    if woman:
        hj = p.get("hijab", "#7B2D3B")
        hd = _shade(hj, 0.84)
        h.append(f'<path d="M-88,{sy+46} C-98,{hy-10} {-60+hx},{hy-76} {hx},{hy-80} C{60+hx},{hy-76} 98,{hy-10} 88,{sy+46} Q44,{sy+80} 0,{sy+82} Q-44,{sy+80} -88,{sy+46} Z" fill="{hj}"/>')
        fx_ = hx + t * 4
        h.append(f'<path d="M{-43+fx_},{hy-2} C{-44+fx_},{hy-40} {-26+fx_},{hy-50} {fx_},{hy-50} C{26+fx_},{hy-50} {44+fx_},{hy-40} {43+fx_},{hy-2} '
                 f'C{43+fx_},{hy+34} {28+fx_},{hy+56} {fx_},{hy+56} C{-28+fx_},{hy+56} {-43+fx_},{hy+34} {-43+fx_},{hy-2} Z" fill="{skin}"/>')
        h.append(f'<path d="M{-43+fx_},{hy-2} C{-44+fx_},{hy-44} {-26+fx_},{hy-54} {fx_},{hy-54} C{26+fx_},{hy-54} {44+fx_},{hy-44} {43+fx_},{hy-2} '
                 f'C{38+fx_},{hy-30} {22+fx_},{hy-38} {fx_},{hy-38} C{-22+fx_},{hy-38} {-38+fx_},{hy-30} {-43+fx_},{hy-2} Z" fill="{hd}"/>')
        h.append(f'<path d="M{40+hx},{hy+36} Q{hx},{hy+96} -58,{sy+42}" fill="none" stroke="{hd}" stroke-width="3.2" stroke-linecap="round"/>')
    else:
        red = p.get("ghutra") == "red"
        gfill = "url(#check2)" if red else "#FBFAF8"
        gfold = "#F2C9CC" if red else "#DDD9DE"
        if head == "ghutra":
            # cloth behind the head: long on the side away from the look, short on the other
            a = -1 if t >= 0 else 1
            gp = (f"M{-56+hx},{hy-10} C{-60+hx},{hy-66} {-30+hx},{hy-84} {hx},{hy-84} C{30+hx},{hy-84} {60+hx},{hy-66} {56+hx},{hy-10} "
                  f"L{-a*64},{sy+14} L{-a*40},{sy+8} L{-a*40+hx},{hy+30} L{a*40+hx},{hy+30} L{a*44},{sy+150} L{a*86},{sy+170} "
                  f"C{a*112},{sy+90} {a*100},{sy+20} {a*84},{hy+40} Z")
            h.append(f'<path d="{gp}" fill="{gfill}"/>'
                     f'<path d="M{a*52},{sy+146} L{a*82},{sy+162}" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>'
                     f'<path d="M{a*60+hx},{hy+36} C{a*74},{sy+30} {a*78},{sy+90} {a*66},{sy+150}" fill="none" stroke="{gfold}" stroke-width="3" stroke-linecap="round"/>')
        h.append(f'<path d="{head_d}" fill="{skin}"/>')
        beard = p.get("beard", "none")
        bc = hc if p.get("hair") else "#2A2221"
        f8 = hx + t * 8
        if beard != "none":
            thick = 46 if beard == "full" else 42
            h.append(f'<path d="M{-50+hx},{hy-6} L{-41+hx},{hy} C{-41+hx},{hy+30} {-22+f8},{hy+thick} {f8},{hy+thick} C{22+f8},{hy+thick} {41+hx},{hy+30} {41+hx},{hy} L{50+hx},{hy-6} '
                     f'C{52+hx},{hy+38} {34+hx},{hy+64} {hx},{hy+64} C{-34+hx},{hy+64} {-52+hx},{hy+38} {-50+hx},{hy-6} Z" fill="{bc}"/>')
        if head == "ghutra":
            dome = (f"M{-56+hx},{hy-24} C{-58+hx},{hy-68} {-30+hx},{hy-84} {hx},{hy-84} C{30+hx},{hy-84} {58+hx},{hy-68} {56+hx},{hy-24} "
                    f"L{51+hx},{hy+2} L{46+hx},{hy-30} Q{hx},{hy-40} {-46+hx},{hy-30} L{-51+hx},{hy+2} Z")
            h.append(f'<path d="{dome}" fill="{gfill}"/>')
            for dy in (0, 13):
                h.append(f'<path d="M{-55+hx},{hy-50+dy} Q{hx},{hy-62+dy} {55+hx},{hy-50+dy}" fill="none" stroke="#211C1C" stroke-width="10.5" stroke-linecap="round"/>')
        elif head == "cap":
            h.append(f'<path d="M{-49+hx},{hy-26} C{-50+hx},{hy-66} {-30+hx},{hy-82} {hx},{hy-82} C{30+hx},{hy-82} {50+hx},{hy-66} {49+hx},{hy-26} Q{hx},{hy-40} {-49+hx},{hy-26} Z" fill="#FBF7EE"/>'
                     f'<path d="M{-47+hx},{hy-30} Q{hx},{hy-44} {47+hx},{hy-30}" fill="none" stroke="#E2D9C6" stroke-width="3"/>')
        elif head == "police":
            h.append(f'<path d="M{-58+hx},{hy-28} Q{-60+hx},{hy-98} {hx},{hy-100} Q{60+hx},{hy-98} {58+hx},{hy-28} Z" fill="#1F2E4A"/>'
                     f'<path d="M{-54+hx},{hy-26} Q{hx},{hy-8} {54+hx},{hy-26} L{50+hx},{hy-38} L{-50+hx},{hy-38} Z" fill="#0B0B0B"/><circle cx="{hx}" cy="{hy-66}" r="9" fill="{GOLD}"/>')
        elif not p.get("helmet"):
            # hair: a big dark mass, fuller at the back, with a fringe swept across the forehead
            m = -1 if t < 0 else 1
            hair = (f"M-56,{hy+2} C-72,{hy-40} -62,{hy-82} -24,{hy-88} C-6,{hy-104} 40,{hy-100} 54,{hy-76} C66,{hy-62} 62,{hy-30} 50,{hy-10} "
                    f"C50,{hy-26} 46,{hy-38} 38,{hy-46} C30,{hy-54} 18,{hy-52} 8,{hy-46} C-4,{hy-38} -20,{hy-36} -32,{hy-40} "
                    f"C-40,{hy-30} -43,{hy-14} -44,{hy+2} Z")
            h.append(f'<g transform="translate({hx},0) scale({m},1)"><path d="{hair}" fill="{hc}"/></g>')
        if head != "ghutra":
            for side in ((-1, 1) if t == 0 else (-t,)):
                h.append(f'<ellipse cx="{side*51+hx}" cy="{hy+12}" rx="11" ry="14" fill="{skin}"/>'
                         f'<path d="M{side*52+hx},{hy+5} q{side*5},7 0,13" fill="none" stroke="{sk_dk}" stroke-width="2.4" stroke-linecap="round"/>')
        if p.get("helmet"):
            h.append(f'<path d="M{-58+hx},{hy-22} Q{-56+hx},{hy-100} {hx},{hy-102} Q{56+hx},{hy-100} {58+hx},{hy-22} Z" fill="#F2C230"/><rect x="{-64+hx}" y="{hy-28}" width="128" height="12" rx="6" fill="#E0AE1E"/>')
    if woman and p.get("helmet"):
        h.append(f'<path d="M-60,{hy-32} Q-58,{hy-106} 0,{hy-108} Q58,{hy-106} 60,{hy-32} Z" fill="#F2C230"/><rect x="-66" y="{hy-38}" width="132" height="12" rx="6" fill="#E0AE1E"/>')
    # face: small tall eyes, thick short brows, a filled smile
    fx = hx + t * 10
    ey = hy + (8 if woman else 2)
    blink = (f'<animate attributeName="ry" values="6.8;6.8;1;6.8" keyTimes="0;.94;.97;1" dur="{3.6 + t0:.2f}s" repeatCount="indefinite"/>' if art.ANIM else "")
    brow_c = "#3A2A28"
    for k in (-1, 1):
        ex = fx + k * 17
        h.append(f'<ellipse cx="{ex}" cy="{ey}" rx="4.7" ry="6.8" fill="{EYE}">{blink}</ellipse>')
        h.append(f'<path d="M{ex-11},{ey-17} Q{ex-1},{ey-25} {ex+10},{ey-19}" fill="none" stroke="{brow_c}" stroke-width="5" stroke-linecap="round" transform="rotate({k*6} {ex} {ey-20})"/>')
    my = ey + 24
    h.append(f'<path d="M{fx-14},{my} Q{fx},{my+15} {fx+14},{my} Q{fx},{my+6} {fx-14},{my} Z" fill="{MOUTH}" stroke="{MOUTH}" stroke-width="2" stroke-linejoin="round"/>')
    if p.get("glasses"):
        h.append(f'<g fill="none" stroke="#3A2A22" stroke-width="3"><circle cx="{fx-17}" cy="{ey}" r="14"/><circle cx="{fx+17}" cy="{ey}" r="14"/><line x1="{fx-3}" y1="{ey}" x2="{fx+3}" y2="{ey}"/></g>')
    hs = "".join(h)
    if art.ANIM and pose in ("talk", "shake", "wave"):
        amp = 4 if pose == "talk" else 2
        hs = (f'<g>{hs}<animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" '
              f'dur="{1.6 if pose == "talk" else 2.2}s" begin="{t0}s" repeatCount="indefinite"/></g>')
    o.append(hs)

    # --- the moving arm (it only turns around its shoulder)
    py = sy + 34
    if pose == "wave":
        side = face                       # callers pass the outer side, as in the sample
        px = side * (sh - 28)
        end = (px + side * 54, py - 56)
        arm = _bent((px, py), (px + side * 58, py + 52), end, col) + hand_palm(skin, end[0] + side * 1, end[1] - 4, side * 4, -side)
        o.append(_rot(arm, (-7, 8, -7), px, py, 1.1, t0))
    elif pose == "shake":
        px = -(sh - 28)                   # the right arm
        tx = face * 150 / s               # the middle between the two people (they stand 300 apart)
        end = (tx - face * 34, py + 64)
        ctrl = ((px + end[0]) / 2 - 10, py + 120) if face == 1 else ((px + end[0]) / 2, py + 96)
        arm = _sleeve((px, py), ctrl, end, col) + hand_shake(skin, tx - face * 9, py + 62 - face * 3, face)
        o.append(_rot(arm, (0, -2.5, 0, 2.5, 0), px, py, 0.9))
    elif pose in ("talk", "point"):
        px = face * (sh - 28)             # the arm nearest to the partner, as in the sample
        end = (px + face * 58, py + (62 if pose == "talk" else 30))
        arm = _bent((px, py), (px + face * 14, py + 96), end, col, 52) + hand_offer(skin, end[0] + face * 2, end[1] - 2, face, 1.05)
        o.append(_rot(arm, (0, -face * 6, 0), px, py, 1.6 if pose == "talk" else 1.3, t0))
    elif pose in ("self", "pray", "hold", "drink"):
        px = -(sh - 28)
        end = (-30, py + 62)
        arm = _sleeve((px, py), (px - 20, py + 126), end, col) + hand_offer(skin, -26, py + 64, 1, 1.0)
        o.append(_rot(arm, (0, 4, 0), px, py, 1.5, t0))
        if pose == "hold":
            o.append(f'<g transform="translate(-44,{py+34}) rotate(-6)"><rect width="88" height="62" rx="5" fill="{GOLD}"/><rect x="5" y="5" width="36" height="52" fill="#F8F1DF"/><rect x="47" y="5" width="36" height="52" fill="#F8F1DF"/></g>')
    o.append("</g>")
    return "".join(o)


def defs():
    """Ghutra cloth of the sample: white diamonds on red."""
    return ('<pattern id="check2" width="13" height="13" patternUnits="userSpaceOnUse">'
            '<rect width="13" height="13" fill="#E35B66"/><path d="M6.5,1.6 L11.4,6.5 L6.5,11.4 L1.6,6.5 Z" fill="#FFFFFF"/></pattern>')


def glow(x, y, rx, ry):
    """The sample's mark for the person spoken to: a pale light with a dashed orange line."""
    a = ('<animate attributeName="opacity" values=".45;.9;.45" dur="2.2s" repeatCount="indefinite"/>' if art.ANIM else '')
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#FBEFC6" opacity=".7">{a}</ellipse>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#F3B63E" stroke-width="5" stroke-dasharray="15 13" stroke-linecap="round"/>')


def _plant(x, y, k=1.0):
    leaves = "".join(
        f'<path d="M0,0 C-22,-30 -20,-80 0,-104 C20,-80 22,-30 0,0 Z" fill="{c}" transform="rotate({a})"/>'
        for a, c in ((-62, "#6C9A57"), (-30, "#7CA866"), (2, "#6C9A57"), (34, "#84AE6E"), (64, "#6C9A57")))
    return (f'<g transform="translate({x},{y}) scale({k})">{leaves}'
            f'<path d="M-36,0 L36,0 L29,64 Q0,72 -29,64 Z" fill="#F1DDBD"/><rect x="-39" y="-7" width="78" height="14" rx="7" fill="#F6E7CD"/></g>')


def room(kind):
    """Warm pastel rooms of the sample; other kinds keep the first drawing (None)."""
    if kind == "living":
        return ('<rect width="640" height="480" fill="#F3E9DE"/><rect y="410" width="640" height="70" fill="#DECBB0"/>'
                '<rect x="424" y="36" width="190" height="176" rx="5" fill="#FFFFFF"/><rect x="434" y="46" width="80" height="156" fill="#B7D0EE"/><rect x="524" y="46" width="80" height="156" fill="#B7D0EE"/>'
                '<rect x="262" y="70" width="124" height="100" rx="3" fill="#C9965A"/><rect x="272" y="80" width="104" height="80" fill="#FBEBD0"/><rect x="284" y="92" width="80" height="56" fill="#F6E0BE"/>'
                '<path d="M290,148 L318,112 L334,132 L348,114 L366,148 Z" fill="#C8A873"/>'
                '<rect x="24" y="232" width="226" height="200" rx="26" fill="#3F4E74"/><rect x="6" y="300" width="72" height="132" rx="24" fill="#4A5A82"/>'
                '<rect x="28" y="428" width="12" height="14" fill="#3A2A22"/>'
                + _plant(598, 374, 0.9))
    if kind == "office":
        return ('<rect width="640" height="480" fill="#F1E9E0"/><rect y="410" width="640" height="70" fill="#D9CBB8"/>'
                '<rect x="40" y="50" width="560" height="210" rx="5" fill="#FFFFFF"/>'
                + "".join(f'<rect x="{x}" y="60" width="126" height="190" fill="#B7D0EE"/>' for x in (50, 186, 322, 458))
                + '<path d="M50,250 L120,170 L176,220 L186,208 L186,250 Z M186,250 L186,208 L270,140 L312,186 L312,250 Z M322,250 L322,196 L360,214 L440,150 L448,158 L448,250 Z M458,250 L458,168 L520,220 L584,180 L584,250 Z" fill="#9DBADB"/>'
                + _plant(598, 374, 0.8))
    if kind == "street":
        win = "".join(f'<path d="M{x},{y+46} L{x},{y+16} Q{x+16},{y-8} {x+32},{y+16} L{x+32},{y+46} Z" fill="#CDB08A"/>'
                      for x, y in ((66, 190), (128, 190), (248, 150), (312, 150), (280, 260), (498, 200), (562, 200), (530, 300)))
        return ('<rect width="640" height="480" fill="#F3E8DC"/><rect y="410" width="640" height="70" fill="#DBC9AE"/>'
                '<rect x="36" y="150" width="156" height="260" fill="#EADBC6"/><rect x="218" y="100" width="156" height="310" rx="4" fill="#E7D5BC"/><rect x="468" y="160" width="156" height="250" fill="#EADBC6"/>'
                + win + '<circle cx="404" cy="372" r="50" fill="#7A9A62"/><circle cx="446" cy="392" r="34" fill="#7A9A62"/>')
    return None
