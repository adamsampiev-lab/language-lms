"""People copied from the owner's prototype picture (2026-12-24: «именно скопируй их»).
The shapes are the prototype's own (proto/parts.json, taken from proto/prototype.png by proto/sprites.py):
four heads (plain, bearded, brown-bearded, ghutra) and bodies in the prototype's poses (talking, waving,
shaking hands, standing in a jacket) plus a standing body made from the waving one. Here they are put
together, recoloured (cloth, hair, skin) and moved (head nods, eyes blink, the waving / talking arm turns
around its shoulder). Women are not in the prototype: they get the same face with a hijab drawn in the same manner."""
import json, os
import art
from art import _shade, GOLD

P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proto', 'parts.json')))
SKIN3 = {"l": "#F9C993", "m": "#F8C68C", "t": "#DDA574", "d": "#AC7850"}
HAIR3 = {"black": "#3A2A28", "brown": "#5A3628", "grey": "#A39C95"}
K = 0.70          # prototype pixels -> picture units


def _paint(name, col, skip=()):
    out = []
    for role, d in P.get(name, []):
        if role in skip:
            continue
        if role.endswith("_ext"):
            x0, x1, y = d
            out.append(f'<rect x="{x0:.1f}" y="{y-22:.1f}" width="{x1-x0:.1f}" height="280" fill="{col[role[:-4]]}"/>')
            continue
        fill = col.get(role)
        if fill:
            out.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd"/>')
    return "".join(out)


def _rot(inner, angles, px, py, dur, begin=0.0):
    if not art.ANIM:
        return inner
    vals = ";".join(f"{a} {px} {py}" for a in angles)
    return (f'<g>{inner}<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/></g>')


# head sprite -> (the way it looks in the prototype: 1 right, -1 left), eye line y, hat line y
HEADS = {"h_plain": (1, -78, -112), "h_plain2": (1, -80, -112), "h_plain3": (-1, -84, -116), "h_beard": (-1, -82, -118),
         "h_brown": (-1, -84, -120), "h_ghutra": (1, -83, -120)}
# body sprite -> the side of its moving arm in the prototype (1 right, -1 left), shoulder pivot
ARMS = {"b_talk": (1, (104, 96)), "b_wave": (-1, (-76, 84)), "b_wave2": (1, (84, 56))}


def person(p, x, base, s=1.0, pose="stand", face=1, badge=None, turn=0):
    if isinstance(p, str):
        p = art.CAST[p]
    woman = p["g"] == "f"
    skin = SKIN3[p["skin"]]
    cloth = p["cloth"]
    white = cloth.upper() in ("#FFFFFF", "#FAFAF7") or p["top"] == "coat"
    ccol = "#F7F4F2" if white else cloth
    hair = HAIR3.get(p.get("hair", "black"), "#3A2A28")
    col = {"skin": skin, "skin_dk": _shade(skin, 0.9), "hair": hair, "beard": hair if p.get("hair") else "#2B2222",
           "mouth": "#8E3A3A", "eye": "#1F1614", "cloth": ccol, "fold": "#D8D3DA" if white else _shade(ccol, 0.84),
           "white": p.get("inner", "#F7F4F2"), "button": _shade(ccol, 1.45), "ghutra": "url(#check2)" if p.get("ghutra") == "red" else "#FBFAF8",
           "agal": "#211C1C"}
    t0 = art._t(x)
    k = K * s
    o = [f'<g transform="translate({x:.1f},{base - 190 * s:.1f}) scale({k:.3f})">']

    # --- which body
    top = p["top"]
    look = turn or face
    if pose == "shake":
        bname, bdir = ("b_shakeL", 1) if face == 1 else ("b_shakeR", 1)
    elif pose in ("talk", "point"):
        bname, bdir = "b_talk", face           # the arm nearest to the partner
    elif pose == "wave":
        bname, bdir = "b_wave", -face          # callers pass the outer side
    elif top in ("jacket", "coat") and not woman:
        bname, bdir = "b_jacket", (1 if look < 0 else -1)
    else:
        bname, bdir = "b_kurta", 1
    # --- which head
    if woman:
        hname = "h_plain"
    elif p.get("head") == "ghutra":
        hname = "h_ghutra"
    elif p.get("beard", "none") != "none":
        hname = "h_brown" if p.get("hair") in ("brown", "grey") else "h_beard"
    else:
        hname = ("h_plain", "h_plain2", "h_plain3")[int(x) % 3]
    hdir = (look or 1) * HEADS[hname][0]

    def flip(inner, d):
        return inner if d == 1 else f'<g transform="scale(-1,1)">{inner}</g>'

    # --- neck and head (it nods while talking), then the body over the neck
    hat = ""
    ey, hy = HEADS[hname][1], HEADS[hname][2]
    if woman:
        hj = p.get("hijab", "#7B2D3B")
        hd = _shade(hj, 0.84)
        face_svg = _paint(hname, col, skip=("hair",))
        shape = "M-94,72 C-106,-40 -66,-180 26,-182 C114,-180 140,-40 120,72 C60,102 -40,102 -94,72 Z"
        hole = "M34,-130 C66,-130 86,-102 86,-64 C86,-22 64,-2 34,-2 C4,-2 -16,-22 -16,-64 C-16,-102 2,-130 34,-130 Z"
        back = f'<path d="{shape}" fill="{hj}"/>'
        front = (f'<path d="{shape} {hole}" fill="{hj}" fill-rule="evenodd"/>'
                 f'<path d="M-16,-66 C-16,-104 2,-132 34,-132 C66,-132 86,-104 86,-66 C80,-100 62,-114 34,-114 C6,-114 -10,-100 -16,-66 Z" fill="{hd}"/>'
                 f'<path d="M72,-30 C40,36 -40,66 -100,56" fill="none" stroke="{hd}" stroke-width="5" stroke-linecap="round"/>')
        head_svg = flip(back + face_svg + front, hdir)
    elif hname == "h_ghutra":
        head_svg = flip(_paint(hname, col), hdir)
    else:
        skip = ("hair",) if p.get("head") in ("cap", "police") or p.get("helmet") else ()
        head_svg = flip(_paint(hname, col, skip=skip), hdir)
        if p.get("head") == "cap":
            hat = f'<path d="M-66,{hy+22} C-70,{hy-40} -36,{hy-64} 2,{hy-64} C40,{hy-64} 72,{hy-40} 68,{hy+22} C30,{hy+6} -30,{hy+6} -66,{hy+22} Z" fill="#FBF7EE"/><path d="M-62,{hy+12} C-30,{hy-4} 30,{hy-4} 64,{hy+12}" fill="none" stroke="#E2D9C6" stroke-width="4"/>'
        elif p.get("head") == "police":
            hat = (f'<path d="M-76,{hy+16} C-80,{hy-66} -40,{hy-84} 2,{hy-84} C44,{hy-84} 82,{hy-66} 78,{hy+16} Z" fill="#1F2E4A"/>'
                   f'<path d="M-70,{hy+18} C-30,{hy+40} 30,{hy+40} 72,{hy+18} L66,{hy+2} L-64,{hy+2} Z" fill="#0B0B0B"/><circle cx="2" cy="{hy-36}" r="12" fill="{GOLD}"/>')
    if p.get("helmet"):
        hat = f'<path d="M-76,{hy+24} C-78,{hy-70} -40,{hy-90} 2,{hy-90} C44,{hy-90} 80,{hy-70} 78,{hy+24} Z" fill="#F2C230"/><rect x="-84" y="{hy+16}" width="172" height="16" rx="8" fill="#E0AE1E"/>'
    if p.get("glasses"):
        gx = 6 * hdir * HEADS[hname][0]
        hat += f'<g fill="none" stroke="#3A2A22" stroke-width="4"><circle cx="{gx-22}" cy="{ey}" r="19"/><circle cx="{gx+24}" cy="{ey}" r="19"/><line x1="{gx-3}" y1="{ey}" x2="{gx+5}" y2="{ey}"/></g>'
    head_svg += hat
    if art.ANIM and pose in ("talk", "shake", "wave"):
        amp = 5 if pose == "talk" else 3
        head_svg = (f'<g>{head_svg}<animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" '
                    f'dur="{1.6 if pose == "talk" else 2.2}s" begin="{t0}s" repeatCount="indefinite"/></g>')
    body_svg = _paint(bname, col)
    if bname == "b_jacket":
        body_svg = f'<g transform="scale(1.12)">{body_svg}</g>'
    if hname == "h_brown":
        head_svg = f'<g transform="scale(1.12)">{head_svg}</g>'
    arm_svg = ""
    if bname in ARMS:
        side, (px, py) = ARMS[bname]
        arm = _paint(bname + "_arm", col)
        if pose == "wave":
            arm_svg = _rot(arm, (-6 * side, 7 * side, -6 * side), px, py, 1.1, t0)
        else:
            arm_svg = _rot(arm, (0, -5 * side, 0), px, py, 1.6 if pose == "talk" else 1.3, t0)
    clasp = _paint("clasp", col) if bname == "b_shakeL" else ""
    if woman and bname in ("b_kurta",):
        body_svg += f'<path d="M-6,40 L-6,300 M6,40 L6,300" stroke="{GOLD}" stroke-width="3.2" opacity=".85" fill="none"/>'
    extras = ""
    if p.get("steth"):
        extras += '<path d="M-34,24 Q-48,130 0,150 Q48,130 34,24" fill="none" stroke="#3A3F4A" stroke-width="7"/><circle cx="0" cy="158" r="14" fill="#9AA3AD"/>'
    if p.get("bag"):
        extras += '<path d="M-120,40 L96,300" stroke="#4A382E" stroke-width="14" stroke-linecap="round"/>'
    if p["top"] == "vest":
        extras += '<path d="M-150,60 L-36,30 L-36,300 L-170,300 Z M150,60 L36,30 L36,300 L170,300 Z" fill="#E98A2B"/>'
    if badge:
        extras += f'<g transform="translate(60,110) scale(.56)">{art.flag(badge, 0, 0, 80)}</g>'
    if hname == "h_ghutra" or woman:
        # cloth of the head lies over the shoulders
        o.append(flip(body_svg + arm_svg, bdir) + extras + head_svg + flip(clasp, bdir))
    else:
        o.append(head_svg + flip(body_svg + arm_svg + clasp, bdir) + extras)
    o.append("</g>")
    return "".join(o)
