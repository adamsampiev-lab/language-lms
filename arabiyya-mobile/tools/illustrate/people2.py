"""People in the look of the owner's sample picture (2026-12-24): big head, soft dark outline, full hair,
band collar with a placket, hands with fingers. Half body, drawn from the front with the head turned.
Rules kept: arms turn only around the shoulder; a handshake and a wave use the RIGHT hand
(the person's right arm is on the left of the picture)."""
import art
from art import _shade, SKIN, HAIR, GOLD

OUT = "#3A2A22"      # outline
SW = 3.2


def _o(w=SW):
    return f' stroke="{OUT}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def _rot(inner, angles, px, py, dur, begin=0.0):
    if not art.ANIM:
        return inner
    vals = ";".join(f"{a} {px} {py}" for a in angles)
    return (f'<g>{inner}<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/></g>')


def hand_open(skin, x, y, ang, flip=1):
    """Open palm with four fingers and a thumb; the wrist is at (x, y), fingers point along ang (0 = up)."""
    f = flip
    fingers = "".join(
        f'<rect x="{fx}" y="{-36-h}" width="9.5" height="{h+14}" rx="4.7" fill="{skin}"{_o(2.6)}/>'
        for fx, h in ((-17, 22), (-7.5, 29), (2, 27), (11.5, 19)))
    thumb = f'<rect x="{-f*14 - 5}" y="-30" width="10" height="26" rx="5" transform="rotate({-f*38} {-f*14} -8)" fill="{skin}"{_o(2.6)}/>'
    palm = f'<rect x="-18" y="-40" width="38" height="42" rx="13" fill="{skin}"{_o(2.6)}/>'
    cover = f'<rect x="-15" y="-37" width="32" height="14" rx="6" fill="{skin}"/>'
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang}) scale(1.25)">{thumb}{fingers}{palm}{cover}</g>'


def hand_fist(skin, x, y, flip=1):
    """Hand in a handshake: a rounded grip with finger lines."""
    f = flip
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale(1.2)"><rect x="-22" y="-16" width="44" height="32" rx="14" fill="{skin}"{_o(2.6)}/>'
            + "".join(f'<path d="M{f*(-4+i*8)},-13 q{f*5},10 0,22" fill="none"{_o(2.2)}/>' for i in range(3))
            + f'<path d="M{-f*12},-18 q{f*10},-8 {f*22},0" fill="{skin}"{_o(2.6)}/></g>')


def _sleeve(d, col, w=46):
    return (f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{w+2*SW}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def person(p, x, base, s=1.0, pose="stand", face=1, badge=None, turn=0):
    if isinstance(p, str):
        p = art.CAST[p]
    skin = SKIN[p["skin"]]
    cloth = p["cloth"]
    dark = _shade(cloth, 0.8)
    top = p["top"]
    t = turn
    t0 = art._t(x)
    o = [f'<g transform="translate({x:.1f},{base:.1f}) scale({s:.3f})">']
    wide = p.get("wide", 0)
    sh = 96 + wide            # half shoulder width
    sy = -176                 # shoulder line
    sleeve = "#FAFAF7" if top == "coat" else _shade(cloth, 0.94)

    # --- arms behind the body: the one that hangs down on the far side
    R = -1                    # the person's right arm is on the left of the picture
    rsx, lsx = R * (sh - 22), -R * (sh - 22)

    def down(sx):
        side = 1 if sx > 0 else -1
        return _sleeve(f"M{sx},{sy+22} Q{sx + side*16},{sy+110} {sx + side*10},40", sleeve)

    right_busy = pose in ("wave", "shake", "talk", "point", "self", "drink", "hold", "pray")
    o.append(down(lsx))
    if not right_busy:
        o.append(down(rsx))

    # --- torso
    body = (f"M{-sh-6},40 L{-sh},{sy+70} Q{-sh+2},{sy+8} {-44},{sy-8} L44,{sy-8} Q{sh-2},{sy+8} {sh},{sy+70} L{sh+6},40 Z")
    o.append(f'<path d="{body}" fill="{"#FAFAF7" if top == "coat" else cloth}"{_o()}/>')
    if top in ("jacket", "coat"):
        inner = p.get("inner", "#FFFFFF") if top == "jacket" else cloth
        o.append(f'<path d="M-30,{sy-8} L0,{sy+150} L30,{sy-8} Z" fill="{inner}"{_o(2.6)}/>')
        lap = dark if top == "jacket" else "#E6E4DE"
        o.append(f'<path d="M-30,{sy-8} L-46,{sy+40} L-22,{sy+52} L0,{sy+150} Z M30,{sy-8} L46,{sy+40} L22,{sy+52} L0,{sy+150} Z" fill="{lap}"{_o(2.6)}/>')
    elif top in ("thobe", "kameez", "shirt", "polo", "abaya", "dress", "sweater", "hoodie", "vest"):
        band = _shade(cloth, 1.06) if cloth != "#FFFFFF" else "#F2F0EC"
        if p["g"] == "m":
            # band collar and placket
            o.append(f'<path d="M-30,{sy-14} Q0,{sy+6} 30,{sy-14} L28,{sy+6} Q0,{sy+24} -28,{sy+6} Z" fill="{band}"{_o(2.6)}/>')
            o.append(f'<path d="M-7,{sy+16} L-7,{sy+120} Q0,{sy+128} 7,{sy+120} L7,{sy+16}" fill="none"{_o(2.4)}/>')
            if top in ("kameez", "shirt", "polo"):
                o.append("".join(f'<circle cx="0" cy="{sy+40+i*28}" r="3" fill="{_shade(cloth,1.5) if cloth != "#FFFFFF" else "#C9C5BC"}"/>' for i in range(3)))
        else:
            o.append(f'<path d="M-4,{sy+30} L-4,40 M4,{sy+30} L4,40" stroke="{GOLD}" stroke-width="2.2" opacity=".8" fill="none"/>')
        if top == "vest":
            o.append(f'<path d="M{-sh+10},{sy+6} L-20,{sy+6} L-20,40 L{-sh},40 Z M{sh-10},{sy+6} L20,{sy+6} L20,40 L{sh},40 Z" fill="#E98A2B"{_o(2.6)}/>')
    if p.get("steth"):
        o.append(f'<path d="M-20,{sy} Q-30,{sy+70} 0,{sy+84} Q30,{sy+70} 20,{sy}" fill="none" stroke="#3A3F4A" stroke-width="5"/><circle cx="0" cy="{sy+90}" r="9" fill="#9AA3AD"{_o(2.4)}/>')
    if p.get("bag"):
        o.append(f'<path d="M{-sh+16},{sy+4} L{sh-30},40" stroke="#2A2620" stroke-width="9"/>')
    if badge:
        o.append(f'<g transform="translate({sh-52},{sy+44}) scale(.36)">{art.flag(badge, 0, 0, 80)}</g>')

    # --- neck and head (the head nods a little while talking)
    hy = -276
    h = [f'<path d="M-24,{hy+40} L-24,{sy-4} Q0,{sy+12} 24,{sy-4} L24,{hy+40} Z" fill="{_shade(skin,0.9)}"{_o(2.6)}/>']
    hx = t * 4
    hc = HAIR.get(p.get("hair", "black"), "#2A211C")
    if hc == "#1E1A17":
        hc = "#2B211D"
    head = p.get("head")
    woman = p["g"] == "f"
    if woman:
        hj = p.get("hijab", "#7B2D3B")
        hd = _shade(hj, 0.84)
        h.append(f'<path d="M-78,{sy+34} Q-88,{hy-20} {-50+hx},{hy-58} Q{hx},{hy-88} {50+hx},{hy-58} Q88,{hy-20} 78,{sy+34} Q40,{sy+62} 0,{sy+64} Q-40,{sy+62} -78,{sy+34} Z" fill="{hj}"{_o()}/>')
        h.append(f'<ellipse cx="{hx+t*4}" cy="{hy+6}" rx="42" ry="50" fill="{skin}"{_o(2.6)}/>')
        h.append(f'<path d="M{-43+hx+t*4},{hy-2} Q{-40+hx},{hy-56} {hx+t*4},{hy-58} Q{40+hx},{hy-56} {43+hx+t*4},{hy-2} Q{30+hx},{hy-40} {hx+t*4},{hy-42} Q{-30+hx},{hy-40} {-43+hx+t*4},{hy-2} Z" fill="{hd}"{_o(2.4)}/>')
        h.append(f'<path d="M{40+hx},{hy+30} Q{hx},{hy+86} {-50},{sy+30}" fill="none" stroke="{hd}" stroke-width="3.2" stroke-linecap="round"/>')
    else:
        if head == "ghutra":
            red = p.get("ghutra") == "red"
            gp = (f"M{-56+hx},{hy-6} C{-62+hx},{hy-70} {-30+hx},{hy-90} {hx},{hy-90} C{30+hx},{hy-90} {62+hx},{hy-70} {56+hx},{hy-6} "
                  f"L{84},{sy+30} Q{70},{sy+60} {52},{sy+70} L{40},{hy+40} L{-40},{hy+40} L{-56},{sy+86} Q{-84},{sy+70} {-88},{sy+30} Z")
            h.append(f'<path d="{gp}" fill="#FFFFFF"{_o()}/>')
            if red:
                h.append(f'<path d="{gp}" fill="url(#check)"/>')
        # ear on the side turned to us
        for side in ((-1, 1) if t == 0 else (-t,)):
            if head != "ghutra":
                h.append(f'<ellipse cx="{side*50+hx}" cy="{hy+8}" rx="10" ry="15" fill="{skin}"{_o(2.6)}/>')
        h.append(f'<ellipse cx="{hx}" cy="{hy}" rx="50" ry="56" fill="{skin}"{_o(2.6)}/>')
        if head == "ghutra":
            red = p.get("ghutra") == "red"
            brow = f"M{-52+hx},{hy-14} Q{hx},{hy-46} {52+hx},{hy-14} L{54+hx},{hy-60} Q{hx},{hy-96} {-54+hx},{hy-60} Z"
            h.append(f'<path d="{brow}" fill="#FFFFFF"/>' + (f'<path d="{brow}" fill="url(#check)"/>' if red else "")
                     + f'<path d="M{-52+hx},{hy-14} Q{hx},{hy-46} {52+hx},{hy-14}" fill="none"{_o(2.6)}/>')
            for dy in (0, 11):
                h.append(f'<path d="M{-55+hx},{hy-50+dy} Q{hx},{hy-74+dy} {55+hx},{hy-50+dy}" fill="none" stroke="#151515" stroke-width="8" stroke-linecap="round"/>')
        elif head == "cap":
            h.append(f'<path d="M{-47+hx},{hy-26} Q{-46+hx},{hy-80} {hx},{hy-80} Q{46+hx},{hy-80} {47+hx},{hy-26} Q{hx},{hy-40} {-47+hx},{hy-26} Z" fill="#FAF6EC"{_o(2.6)}/>')
        elif head == "police":
            h.append(f'<path d="M{-56+hx},{hy-30} Q{-58+hx},{hy-96} {hx},{hy-98} Q{58+hx},{hy-96} {56+hx},{hy-30} Z" fill="#1F2E4A"{_o()}/>'
                     f'<path d="M{-52+hx},{hy-28} Q{hx},{hy-10} {52+hx},{hy-28} L{48+hx},{hy-38} L{-48+hx},{hy-38} Z" fill="#0B0B0B"/><circle cx="{hx}" cy="{hy-66}" r="9" fill="{GOLD}"/>')
        else:
            # full hair swept to one side (mirrored with the turn)
            m = -1 if t < 0 else 1
            hair = (f"M-52,{hy-2} C-66,{hy-62} -34,{hy-84} -6,{hy-76} C14,{hy-92} 66,{hy-76} 54,{hy-22} C52,{hy-12} 50,{hy-6} 48,{hy-2} "
                    f"C46,{hy-26} 30,{hy-40} 6,{hy-36} C-12,{hy-30} -30,{hy-34} -40,{hy-20} L-46,{hy+2} Z")
            h.append(f'<g transform="translate({hx},0) scale({m},1)"><path d="{hair}" fill="{hc}"{_o(2.6)}/>'
                     f'<path d="M-6,{hy-76} Q4,{hy-58} 26,{hy-52}" fill="none" stroke="{_shade(hc,1.7)}" stroke-width="3" stroke-linecap="round" opacity=".5"/></g>')
        if p.get("helmet"):
            h.append(f'<path d="M{-56+hx},{hy-24} Q{-54+hx},{hy-98} {hx},{hy-100} Q{54+hx},{hy-98} {56+hx},{hy-24} Z" fill="#F2C230"{_o()}/><rect x="{-62+hx}" y="{hy-30}" width="124" height="12" rx="5" fill="#E0AE1E"{_o(2.4)}/>')
        beard = p.get("beard", "none")
        bc = hc if p.get("hair") != "grey" else "#9A948C"
        fx0 = hx + t * 8
        if beard != "none":
            dep = 62 if beard == "full" else 54
            h.append(f'<path d="M{-49+hx},{hy+2} C{-50+hx},{hy+dep-8} {-26+fx0},{hy+dep+6} {fx0},{hy+dep+6} C{26+fx0},{hy+dep+6} {50+hx},{hy+dep-8} {49+hx},{hy+2} '
                     f'C{42+hx},{hy+26} {30+fx0},{hy+30} {22+fx0},{hy+28} C{8+fx0},{hy+20} {-8+fx0},{hy+20} {-22+fx0},{hy+28} C{-30+fx0},{hy+30} {-42+hx},{hy+26} {-49+hx},{hy+2} Z" fill="{bc}"{_o(2.4)}/>')
    if woman and p.get("helmet"):
        h.append(f'<path d="M-58,{hy-34} Q-56,{hy-104} 0,{hy-106} Q56,{hy-104} 58,{hy-34} Z" fill="#F2C230"{_o()}/><rect x="-64" y="{hy-40}" width="128" height="12" rx="5" fill="#E0AE1E"{_o(2.4)}/>')
    # face
    fx = hx + t * 12
    ey = hy + (6 if woman else 0)
    blink = (f'<animate attributeName="ry" values="7.5;7.5;1;7.5" keyTimes="0;.94;.97;1" dur="{3.6 + t0:.2f}s" repeatCount="indefinite"/>' if art.ANIM else "")
    for k in (-1, 1):
        h.append(f'<ellipse cx="{fx + k*17}" cy="{ey}" rx="5" ry="7.5" fill="#1E1A17">{blink}</ellipse>')
        h.append(f'<path d="M{fx + k*17 - 11},{ey-19} Q{fx + k*17},{ey-25} {fx + k*17 + 11},{ey-19}" fill="none" stroke="{OUT}" stroke-width="4" stroke-linecap="round"/>')
    if t:
        h.append(f'<path d="M{fx + t*2},{ey+8} q{t*8},10 {-t*1},13" fill="none" stroke="{_shade(skin,0.72)}" stroke-width="2.6" stroke-linecap="round"/>')
    h.append(f'<path d="M{fx-13},{ey+26} Q{fx},{ey+40} {fx+13},{ey+26} Q{fx},{ey+32} {fx-13},{ey+26} Z" fill="#8E3B34" stroke="#8E3B34" stroke-width="2.4" stroke-linejoin="round"/>')
    if p.get("glasses"):
        h.append(f'<g fill="none" stroke="#2A2620" stroke-width="3"><circle cx="{fx-17}" cy="{ey}" r="13"/><circle cx="{fx+17}" cy="{ey}" r="13"/><line x1="{fx-4}" y1="{ey}" x2="{fx+4}" y2="{ey}"/></g>')
    hs = "".join(h)
    if art.ANIM and pose in ("talk", "shake", "wave"):
        amp = 4 if pose == "talk" else 2
        hs = (f'<g>{hs}<animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" '
              f'dur="{1.6 if pose == "talk" else 2.2}s" begin="{t0}s" repeatCount="indefinite"/></g>')
    o.append(hs)

    # --- the right arm in front (always attached at the shoulder: it only turns around it)
    px, py = rsx, sy + 22
    if pose == "wave":
        d = f"M{px},{py} Q{px-52},{py+40} {px-40},{py-70}"
        arm = _sleeve(d, sleeve) + hand_open(skin, px - 40, py - 84, -8, -1)
        o.append(_rot(arm, (-8, 10, -8), px, py, 1.1, t0))
    elif pose == "shake":
        # reach to the partner: straight if the partner is on our right side, across the chest otherwise
        tx = face * (sh + 62)
        d = f"M{px},{py} Q{(px+tx)/2 - face*10},{py+96} {tx - face*20},{py+70}"
        arm = _sleeve(d, sleeve) + hand_fist(skin, tx, py + 70, face)
        o.append(_rot(arm, (0, -3, 0, 3, 0), px, py, 0.9))
    elif pose in ("talk", "point"):
        reach = 70 if pose == "talk" else 96
        tx = face * (sh + reach - 60) if face == 1 else face * (sh + reach - 20)
        ty = py + (44 if pose == "talk" else 6)
        d = f"M{px},{py} Q{(px+tx)/2 - face*24},{py+112} {tx - face*22},{ty+6}"
        arm = _sleeve(d, sleeve) + hand_open(skin, tx - face * 14, ty, face * 72, face)
        o.append(_rot(arm, (0, -face * 7, 0), px, py, 1.6 if pose == "talk" else 1.3, t0))
    elif pose in ("self", "pray", "hold", "drink"):
        d = f"M{px},{py} Q{px-30},{py+110} {-8},{py+56}"
        arm = _sleeve(d, sleeve) + hand_open(skin, 0, py + 50, 60, -1)
        o.append(_rot(arm, (0, 4, 0), px, py, 1.5, t0))
        if pose == "hold":
            o.append(f'<g transform="translate(-40,{py+30}) rotate(-6)"><rect width="80" height="58" rx="5" fill="{GOLD}"{_o(2.6)}/><rect x="5" y="5" width="32" height="48" fill="#F8F1DF"/><rect x="43" y="5" width="32" height="48" fill="#F8F1DF"/></g>')
    o.append("</g>")
    return "".join(o)
