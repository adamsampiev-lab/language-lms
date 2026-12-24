"""People copied from the owner's prototype picture (2026-12-24: «именно скопируй их»).
The shapes are the prototype's own (proto/parts.json, taken from proto/prototype.png by proto/sprites.py):
four heads (plain, bearded, brown-bearded, ghutra) and bodies in the prototype's poses (talking, waving,
shaking hands, standing in a jacket) plus a standing body made from the waving one. Here they are put
together, recoloured (cloth, hair, skin) and moved (head nods, eyes blink, the waving / talking arm turns
around its shoulder). Women are not in the prototype: they get the same face with a hijab drawn in the same manner."""
import json, os, re
import art
from art import _shade, GOLD

P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proto', 'parts.json')))
SKIN3 = {"l": "#F9C993", "m": "#F8C68C", "t": "#DDA574", "d": "#AC7850"}
HAIR3 = {"black": "#3A2A28", "brown": "#5A3628", "grey": "#A39C95"}
K = 0.80          # prototype pixels -> picture units


def _paint(name, col, skip=()):
    out = []
    for role, d in P.get(name, []):
        if role in skip:
            continue
        if role == "joint":
            out.append(f'<circle cx="{d[0]:.1f}" cy="{d[1]:.1f}" r="{d[2]:.1f}" fill="{col["cloth"]}"/>')
            continue
        if role.endswith("_ext"):
            x0, x1, y = d
            out.append(f'<rect x="{x0:.1f}" y="{y-22:.1f}" width="{x1-x0:.1f}" height="280" fill="{col[role[:-4]]}"/>')
            continue
        fill = col.get(role)
        if fill:
            out.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd"/>')
    return "".join(out)


def _box(name, role):
    """Bounds of one role of a sprite: x0, y0, x1, y1."""
    xs, ys = [], []
    for r, d in P.get(name, []):
        if r == role and isinstance(d, str):
            n = [float(v) for v in re.findall(r"-?\d+\.?\d*", d)]
            xs += n[0::2]
            ys += n[1::2]
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None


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
ARMS = {"b_talk": (1, (104, 96)), "b_wave": (-1, (-76, 84)), "b_wave2": (1, (84, 56)), "w_talk": (1, (83, 108))}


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
    col["neck"] = None
    t0 = art._t(x)
    k = K * s
    o = []

    # --- which body
    top = p["top"]
    look = turn or face
    wname = None
    if pose == "shake":
        bname, bdir = ("b_shakeL", 1) if face == 1 else ("b_shakeR", 1)
    elif pose in ("talk", "point"):
        bname, bdir = ("w_talk" if woman else "b_talk"), face           # the arm nearest to the partner
    elif pose == "wave":
        bname, bdir = "b_wave", -face          # callers pass the outer side
    elif woman:
        bname, bdir = ("w_stand", 1) if (look or 1) > 0 else ("w_stand2", 1)
    elif top in ("jacket", "coat"):
        bname, bdir = "b_jacket", (1 if look < 0 else -1)
    else:
        bname, bdir = "b_kurta", 1
    # how high the collar sits: the hands of a handshake must show, and the cut-off bottom of the sample must not
    cy = base - (195 if pose == "shake" else 162) * s
    low = [d[2] for r, d in P[bname] if r == "cloth_ext"]
    if low and base >= 470:
        cy = max(cy, 486 - low[0] * k * (1.12 if bname == "b_jacket" else 1))
    o.append(f'<g transform="translate({x:.1f},{cy:.1f}) scale({k:.3f})">')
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
        col.update(hijab=hj, hijab_dk=_shade(hj, 0.84 if sum(int(hj[i:i + 2], 16) for i in (1, 3, 5)) > 240 else 0.7), trim=GOLD)
        # the scarf sprites: w_talk_h and w_stand_h look right, w_stand2_h looks left
        if bname == "w_talk":
            wh, wd = "w_talk_h", bdir
        elif pose in ("shake", "wave"):
            wh, wd = "w_stand2_h", -(look or 1)   # the compact scarf sits well on any body
        elif (look or 1) > 0:
            wh, wd = "w_stand_h", 1
        else:
            wh, wd = "w_stand2_h", 1
        head_svg = flip(_paint(wh, col), wd)
        ey, hy = -84, -150
    elif hname == "h_ghutra":
        head_svg = flip(_paint(hname, col), hdir)
    else:
        skip = ("hair",) if p.get("head") in ("cap", "police") or p.get("helmet") else ()
        native = (hname == "h_beard" and pose == "shake") or (hname == "h_brown" and bname == "b_jacket")
        if native:
            col["neck"] = col["skin"]
        head_svg = flip(_paint(hname, col, skip=skip), hdir)
        if p.get("head") == "cap":
            hat = f'<path d="M-66,{hy+22} C-70,{hy-40} -36,{hy-64} 2,{hy-64} C40,{hy-64} 72,{hy-40} 68,{hy+22} C30,{hy+6} -30,{hy+6} -66,{hy+22} Z" fill="#FBF7EE"/><path d="M-62,{hy+12} C-30,{hy-4} 30,{hy-4} 64,{hy+12}" fill="none" stroke="#E2D9C6" stroke-width="4"/>'
        elif p.get("head") == "police":
            hat = (f'<path d="M-76,{hy+16} C-80,{hy-66} -40,{hy-84} 2,{hy-84} C44,{hy-84} 82,{hy-66} 78,{hy+16} Z" fill="#1F2E4A"/>'
                   f'<path d="M-70,{hy+18} C-30,{hy+40} 30,{hy+40} 72,{hy+18} L66,{hy+2} L-64,{hy+2} Z" fill="#0B0B0B"/><circle cx="2" cy="{hy-36}" r="12" fill="{GOLD}"/>')
    # where the face really is in this sprite (as drawn: after the flip)
    sprite = wh if woman else hname
    fd = wd if woman else hdir
    eb = _box(sprite, "eye")
    sb = _box(sprite, "skin")
    ecx = (eb[0] + eb[2]) / 2 * fd
    ey = eb[3] - 9
    top = (_box(sprite, "hijab") or _box(sprite, "ghutra") or _box(sprite, "hair") or sb)[1]
    fcx = (sb[0] + sb[2]) / 2 * fd
    if p.get("helmet"):
        hy = (sb[1] - 30) if woman else (top + 62)
        hw = 1.12 if woman else 1.0
        hat = (f'<g transform="translate({fcx - 2 * hw:.1f},0) scale({hw},1)"><path d="M-76,{hy+24} C-78,{hy-70} -40,{hy-90} 2,{hy-90} C44,{hy-90} 80,{hy-70} 78,{hy+24} Z" fill="#F2C230"/>'
               f'<rect x="-84" y="{hy+16}" width="172" height="16" rx="8" fill="#E0AE1E"/></g>')
    elif hat:
        hat = f'<g transform="translate({fcx - 2:.1f},{top + 62 - hy:.1f})">{hat}</g>'
    if p.get("glasses"):
        hat += f'<g fill="none" stroke="#3A2A22" stroke-width="4"><circle cx="{ecx-20:.1f}" cy="{ey+3:.1f}" r="17"/><circle cx="{ecx+20:.1f}" cy="{ey+3:.1f}" r="17"/><line x1="{ecx-3:.1f}" y1="{ey+3:.1f}" x2="{ecx+3:.1f}" y2="{ey+3:.1f}"/></g>'
    head_svg += hat
    hdx = 0.0
    cb = {"b_talk": 14, "b_kurta": 14, "b_wave": -10}.get(bname, 0) * bdir     # the middle of the collar
    if not woman and hname != "h_ghutra" and not native and pose != "shake":
        hdx = cb + 22 * (look or 1) - ecx
        head_svg = f'<g transform="translate({hdx:.1f},-4)">{head_svg}</g>'
    if art.ANIM and pose in ("talk", "shake", "wave"):
        amp = 5 if pose == "talk" else 3
        head_svg = (f'<g>{head_svg}<animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" '
                    f'dur="{1.6 if pose == "talk" else 2.2}s" begin="{t0}s" repeatCount="indefinite"/></g>')
    body_svg = _paint(bname, col)
    if bname == "b_jacket":
        body_svg = f'<g transform="scale(1.12)">{body_svg}</g>'
    if hname == "h_brown":
        head_svg = f'<g transform="scale(1.12)">{head_svg}</g>'
    under = ""
    if not woman:      # the neck between the head and the collar
        under = f'<path d="M{cb-24},-74 L{cb+24},-74 L{cb+28},36 L{cb-28},36 Z" fill="{col["skin_dk"]}"/>'
        if bname == "b_jacket":
            under = f'<g transform="scale(1.12)">{under}</g>'
    arm_svg = ""
    if bname in ARMS:
        side, (px, py) = ARMS[bname]
        jt = [d for r, d in P[bname + "_arm"] if r == "joint"]
        if jt:
            px, py = jt[0][0], jt[0][1]
        arm = _paint(bname + "_arm", col)
        if pose == "wave":
            arm_svg = _rot(arm, (-6 * side, 7 * side, -6 * side), px, py, 1.1, t0)
        else:
            arm_svg = _rot(arm, (0, -5 * side, 0), px, py, 1.6 if pose == "talk" else 1.3, t0)
    clasp = _paint("clasp", col) if bname == "b_shakeL" else ""
    extras = ""
    if p.get("steth"):
        extras += '<path d="M-34,24 Q-48,130 0,150 Q48,130 34,24" fill="none" stroke="#3A3F4A" stroke-width="7"/><circle cx="0" cy="158" r="14" fill="#9AA3AD"/>'
    if p.get("bag"):
        extras += '<path d="M-120,40 L96,300" stroke="#4A382E" stroke-width="14" stroke-linecap="round"/>'
    if p["top"] == "vest":
        extras += '<path d="M-150,60 L-36,30 L-36,300 L-170,300 Z M150,60 L36,30 L36,300 L170,300 Z" fill="#E98A2B"/>'
    if badge:
        extras += f'<g transform="translate(56,72) scale(.56)">{art.flag(badge, 0, 0, 80)}</g>'
    if hname == "h_ghutra" or woman:
        # cloth of the head lies over the shoulders
        o.append(under + flip(arm_svg + body_svg, bdir) + extras + head_svg + flip(clasp, bdir))
    else:
        over = ""
        if hname in ("h_beard", "h_brown") and bname != "b_jacket":
            # the beard lies over the collar, not under it
            over = flip("".join(f'<path d="{d}" fill="{col[r]}" fill-rule="evenodd"/>' for r, d in P[hname] if r in ("beard", "mouth")), hdir)
            over = f'<g transform="translate({hdx:.1f},{-4 if hdx else 0})">{over}</g>'
            if hname == "h_brown":
                over = f'<g transform="scale(1.12)">{over}</g>'
            if art.ANIM and pose in ("talk", "shake", "wave"):
                amp = 5 if pose == "talk" else 3
                over = (f'<g>{over}<animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" '
                        f'dur="{1.6 if pose == "talk" else 2.2}s" begin="{t0}s" repeatCount="indefinite"/></g>')
        o.append(under + head_svg + flip(arm_svg + body_svg + clasp, bdir) + over + extras)
    o.append("</g>")
    return "".join(o)
