"""People in the look of the owner's sample picture (2026-12-24): big head on a short neck, wide soft
shoulders, thin brown outline, full hair with a swoosh, band collar with a placket, hands with fingers,
warm pastel rooms. Half body, drawn from the front with the head and collar turned to the partner.
Rules kept: arms turn only around the shoulder; a handshake and a wave use the RIGHT hand
(the person's right arm is on the left of the picture)."""
import art
from art import _shade, GOLD

OUT = "#5B3B2E"      # outline
SW = 2.6
SKIN2 = {"l": "#F9CFA2", "m": "#F3BF8D", "t": "#D9A273", "d": "#A8754E"}
HAIR2 = {"black": "#3A2A2A", "brown": "#5E3D2B", "grey": "#9A948C"}
MOUTH = "#A23F3F"


def _o(w=SW):
    return f' stroke="{OUT}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def _rot(inner, angles, px, py, dur, begin=0.0):
    if not art.ANIM:
        return inner
    vals = ";".join(f"{a} {px} {py}" for a in angles)
    return (f'<g>{inner}<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite"/></g>')


def hand_open(skin, x, y, ang, flip=1, k=1.5):
    """Open palm, fingers together, thumb out; the wrist is at (x, y), fingers point along ang (0 = up)."""
    f = flip
    d = ("M-15,2 L-17,-26 Q-17,-33 -13,-33 L-13,-50 Q-13,-56 -8.5,-56 Q-4,-56 -4,-50 L-4,-55 Q-4,-61 0.5,-61 Q5,-61 5,-55 "
         "L5,-52 Q5,-58 9.5,-58 Q14,-58 14,-52 L14,-44 Q14,-50 18,-50 Q22,-50 22,-44 L21,-14 Q20,2 6,4 Z")
    lines = '<path d="M-4,-50 L-4,-32 M5,-52 L5,-32 M14,-44 L14,-30" fill="none"' + _o(2) + '/>'
    thumb = f'<path d="M-15,-6 Q-30,-14 -31,-30 Q-31,-38 -25,-37 Q-20,-36 -19,-28 L-15,-20 Z" fill="{skin}"{_o(2.2)}/>'
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang}) scale({f*k},{k})">{thumb}'
            f'<path d="{d}" fill="{skin}"{_o(2.2)}/>{lines}</g>')


def hand_shake(skin, x, y, flip=1, k=1.35):
    """Hand in a handshake: fingers wrapped around the partner's hand, thumb on top."""
    f = flip
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({f*k},{k})">'
            f'<path d="M-24,-12 Q-6,-20 12,-16 Q26,-12 26,0 Q26,14 10,16 L-22,14 Z" fill="{skin}"{_o(2.2)}/>'
            f'<path d="M4,-17 Q14,-26 22,-18 Q24,-12 16,-10 Z" fill="{skin}"{_o(2.2)}/>'
            f'<path d="M10,-4 Q20,-2 24,2 M8,3 Q18,5 22,9 M5,10 Q13,12 17,14" fill="none"{_o(2)}/></g>')


def _sleeve(d, col, w=52):
    return (f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{w+2*SW}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def person(p, x, base, s=1.0, pose="stand", face=1, badge=None, turn=0):
    if isinstance(p, str):
        p = art.CAST[p]
    skin = SKIN2[p["skin"]]
    cloth = p["cloth"]
    dark = _shade(cloth, 0.8)
    top = p["top"]
    t = turn
    t0 = art._t(x)
    o = [f'<g transform="translate({x:.1f},{base:.1f}) scale({s:.3f})">']
    sh = 114 + p.get("wide", 0)   # half shoulder width
    sy = -186                     # shoulder line
    white = cloth.upper() in ("#FFFFFF", "#FAFAF7")
    body_col = "#FAFAF7" if top == "coat" else ("#F8F6F2" if white else cloth)
    sleeve = body_col
    fold = _shade(body_col, 0.86)
    c = t * 12                    # collar and placket follow the turn of the head
    woman = p["g"] == "f"

    # --- torso with soft sloping shoulders; the arms at rest are part of it (seam lines)
    body = (f"M{-sh-6},70 L{-sh},{sy+92} Q{-sh},{sy+30} {-66},{sy+8} L{-34+c},{sy-12} L{34+c},{sy-12} L66,{sy+8} "
            f"Q{sh},{sy+30} {sh},{sy+92} L{sh+6},70 Z")
    o.append(f'<path d="{body}" fill="{body_col}"{_o()}/>')
    busy = pose in ("wave", "shake", "talk", "point", "self", "drink", "hold", "pray")
    for side in (-1, 1):
        if side == -1 and busy:
            continue
        o.append(f'<path d="M{side*(sh-36)},{sy+70} Q{side*(sh-30)},{sy+150} {side*(sh-34)},70" fill="none" stroke="{fold}" stroke-width="3" stroke-linecap="round"/>')
    if top in ("jacket", "coat"):
        inner = p.get("inner", "#FFFFFF") if top == "jacket" else cloth
        lap = dark if top == "jacket" else "#E6E4DE"
        o.append(f'<path d="M{-30+c},{sy-12} L{c},{sy+170} L{30+c},{sy-12} Z" fill="{inner}"{_o(2.2)}/>')
        o.append(f'<path d="M{-30+c},{sy-12} L{-58+c},{sy+34} L{-30+c},{sy+52} L{c},{sy+170} Z M{30+c},{sy-12} L{58+c},{sy+34} L{30+c},{sy+52} L{c},{sy+170} Z" fill="{lap}"{_o(2.2)}/>')
    elif not woman:
        band = _shade(body_col, 1.08) if not white else "#FFFFFF"
        o.append(f'<path d="M{-36+c},{sy-18} Q{c},{sy+8} {36+c},{sy-18} L{38+c},{sy+4} Q{c},{sy+34} {-38+c},{sy+4} Z" fill="{band}"{_o(2.2)}/>')
        o.append(f'<path d="M{c-9},{sy+24} L{c-9},{sy+132} Q{c},{sy+142} {c+9},{sy+132} L{c+9},{sy+24}" fill="none"{_o(2.2)}/>')
        if top != "thobe":
            o.append("".join(f'<circle cx="{c}" cy="{sy+48+i*30}" r="3.2" fill="{_shade(body_col,1.45) if not white else "#C9C5BC"}"/>' for i in range(3)))
        if top == "vest":
            o.append(f'<path d="M{-sh+14},{sy+16} L-26,{sy+10} L-26,70 L{-sh},70 Z M{sh-14},{sy+16} L26,{sy+10} L26,70 L{sh},70 Z" fill="#E98A2B"{_o(2.2)}/>')
    else:
        o.append(f'<path d="M{c-5},{sy+60} L{c-5},70 M{c+5},{sy+60} L{c+5},70" stroke="{GOLD}" stroke-width="2.2" opacity=".85" fill="none"/>')
        if top == "vest":
            o.append(f'<path d="M{-sh+14},{sy+16} L-26,{sy+10} L-26,70 L{-sh},70 Z M{sh-14},{sy+16} L26,{sy+10} L26,70 L{sh},70 Z" fill="#E98A2B"{_o(2.2)}/>')
    if p.get("steth"):
        o.append(f'<path d="M-24,{sy} Q-34,{sy+80} 0,{sy+96} Q34,{sy+80} 24,{sy}" fill="none" stroke="#3A3F4A" stroke-width="5"/><circle cx="0" cy="{sy+102}" r="10" fill="#9AA3AD"{_o(2.2)}/>')
    if p.get("bag"):
        o.append(f'<path d="M{-sh+22},{sy+14} L{sh-40},70" stroke="#4A382E" stroke-width="10" stroke-linecap="round"/>')
    if badge:
        o.append(f'<g transform="translate({sh-66},{sy+56}) scale(.4)">{art.flag(badge, 0, 0, 80)}</g>')

    # --- neck and head (the head nods a little while talking)
    hy = -266
    hx = t * 5
    h = [f'<path d="M-22,{hy+40} L-23,{sy-6} Q0,{sy+14} 23,{sy-6} L22,{hy+40} Z" fill="{_shade(skin,0.9)}"{_o(2.2)}/>']
    hc = HAIR2.get(p.get("hair", "black"), "#3A2A2A")
    head = p.get("head")
    if woman:
        hj = p.get("hijab", "#7B2D3B")
        hd = _shade(hj, 0.84)
        h.append(f'<path d="M-86,{sy+44} Q-96,{hy-14} {-54+hx},{hy-60} Q{hx},{hy-92} {54+hx},{hy-60} Q96,{hy-14} 86,{sy+44} Q44,{sy+76} 0,{sy+78} Q-44,{sy+76} -86,{sy+44} Z" fill="{hj}"{_o()}/>')
        fx_ = hx + t * 5
        h.append(f'<ellipse cx="{fx_}" cy="{hy+6}" rx="44" ry="51" fill="{skin}"{_o(2.2)}/>')
        h.append(f'<path d="M{-45+fx_},{hy} Q{-44+hx},{hy-58} {fx_},{hy-60} Q{44+hx},{hy-58} {45+fx_},{hy} Q{30+hx},{hy-40} {fx_},{hy-42} Q{-30+hx},{hy-40} {-45+fx_},{hy} Z" fill="{hd}"{_o(2)}/>')
        h.append(f'<path d="M{42+hx},{hy+32} Q{hx},{hy+92} -56,{sy+40}" fill="none" stroke="{hd}" stroke-width="3.2" stroke-linecap="round"/>')
    else:
        red = p.get("ghutra") == "red"
        if head == "ghutra":
            # cloth behind the head: long on the side away from the look, short on the other
            a = -1 if t >= 0 else 1
            gp = (f"M{-58+hx},{hy-4} C{-64+hx},{hy-72} {-30+hx},{hy-92} {hx},{hy-92} C{30+hx},{hy-92} {64+hx},{hy-72} {58+hx},{hy-4} "
                  f"L{-a*70},{sy+20} L{-a*46},{sy+26} L{-a*42+hx},{hy+40} L{a*42+hx},{hy+40} L{a*50},{sy+120} Q{a*86},{sy+110} {a*104},{sy+70} Z")
            h.append(f'<path d="{gp}" fill="#FFFFFF"{_o()}/>' + (f'<path d="{gp}" fill="url(#check)"/>' if red else "")
                     + f'<path d="M{a*56+hx},{hy+30} L{a*78},{sy+84}" fill="none" stroke="{"#E7A0A6" if red else "#DCD8D0"}" stroke-width="3"/>')
        else:
            for side in ((-1, 1) if t == 0 else (-t,)):
                ex = side * 52 + hx
                h.append(f'<ellipse cx="{ex}" cy="{hy+8}" rx="11" ry="16" fill="{skin}"{_o(2.2)}/>'
                         f'<path d="M{ex + side*3},{hy} q{side*-7},8 0,16" fill="none" stroke="{_shade(skin,0.75)}" stroke-width="2.2" stroke-linecap="round"/>')
        h.append(f'<ellipse cx="{hx}" cy="{hy}" rx="52" ry="56" fill="{skin}"{_o(2.2)}/>')
        if head == "ghutra":
            brow = f"M{-54+hx},{hy-12} Q{hx},{hy-44} {54+hx},{hy-12} L{57+hx},{hy-60} Q{hx},{hy-98} {-57+hx},{hy-60} Z"
            h.append(f'<path d="{brow}" fill="#FFFFFF"/>' + (f'<path d="{brow}" fill="url(#check)"/>' if red else "")
                     + f'<path d="M{-54+hx},{hy-12} Q{hx},{hy-44} {54+hx},{hy-12}" fill="none"{_o(2.2)}/>')
            for dy in (0, 12):
                h.append(f'<path d="M{-57+hx},{hy-52+dy} Q{hx},{hy-78+dy} {57+hx},{hy-52+dy}" fill="none" stroke="#1B1717" stroke-width="9" stroke-linecap="round"/>')
        elif head == "cap":
            h.append(f'<path d="M{-49+hx},{hy-24} Q{-48+hx},{hy-82} {hx},{hy-82} Q{48+hx},{hy-82} {49+hx},{hy-24} Q{hx},{hy-40} {-49+hx},{hy-24} Z" fill="#FAF6EC"{_o(2.2)}/>'
                     f'<path d="M{-44+hx},{hy-36} Q{hx},{hy-52} {44+hx},{hy-36}" fill="none" stroke="#D9CFBA" stroke-width="2.4" stroke-dasharray="3 5"/>')
        elif head == "police":
            h.append(f'<path d="M{-58+hx},{hy-28} Q{-60+hx},{hy-98} {hx},{hy-100} Q{60+hx},{hy-98} {58+hx},{hy-28} Z" fill="#1F2E4A"{_o()}/>'
                     f'<path d="M{-54+hx},{hy-26} Q{hx},{hy-8} {54+hx},{hy-26} L{50+hx},{hy-38} L{-50+hx},{hy-38} Z" fill="#0B0B0B"/><circle cx="{hx}" cy="{hy-66}" r="9" fill="{GOLD}"/>')
        else:
            # full hair: a big top with a swoosh to one side, short sides down to the ear (mirrored with the turn)
            m = -1 if t < 0 else 1
            hair = (f"M-53,{hy+2} C-70,{hy-52} -46,{hy-88} -8,{hy-80} C4,{hy-98} 50,{hy-96} 60,{hy-60} C70,{hy-52} 62,{hy-16} 52,{hy+2} "
                    f"L48,{hy-14} C46,{hy-34} 34,{hy-44} 18,{hy-42} C0,{hy-36} -20,{hy-42} -34,{hy-34} C-42,{hy-28} -44,{hy-18} -46,{hy+2} Z")
            sw1 = f"M-8,{hy-80} C2,{hy-62} 22,{hy-56} 44,{hy-58}"
            sw2 = f"M-34,{hy-62} C-22,{hy-52} -10,{hy-50} 0,{hy-52}"
            h.append(f'<g transform="translate({hx},0) scale({m},1)"><path d="{hair}" fill="{hc}"{_o(2.2)}/>'
                     f'<path d="{sw1} {sw2}" fill="none" stroke="{_shade(hc,1.55)}" stroke-width="3" stroke-linecap="round" opacity=".6"/></g>')
        if p.get("helmet"):
            h.append(f'<path d="M{-58+hx},{hy-22} Q{-56+hx},{hy-100} {hx},{hy-102} Q{56+hx},{hy-100} {58+hx},{hy-22} Z" fill="#F2C230"{_o()}/><rect x="{-64+hx}" y="{hy-28}" width="128" height="12" rx="5" fill="#E0AE1E"{_o(2.2)}/>')
        beard = p.get("beard", "none")
        bc = hc
        fx0 = hx + t * 9
        if beard != "none":
            dep = 64 if beard == "full" else 56
            h.append(f'<path d="M{-51+hx},{hy+4} C{-52+hx},{hy+dep-10} {-28+fx0},{hy+dep+6} {fx0},{hy+dep+6} C{28+fx0},{hy+dep+6} {52+hx},{hy+dep-10} {51+hx},{hy+4} '
                     f'C{46+hx},{hy+24} {34+fx0},{hy+24} {24+fx0},{hy+20} C{10+fx0},{hy+13} {-10+fx0},{hy+13} {-24+fx0},{hy+20} C{-34+fx0},{hy+24} {-46+hx},{hy+24} {-51+hx},{hy+4} Z" fill="{bc}"{_o(2.2)}/>')
    if woman and p.get("helmet"):
        h.append(f'<path d="M-60,{hy-32} Q-58,{hy-106} 0,{hy-108} Q58,{hy-106} 60,{hy-32} Z" fill="#F2C230"{_o()}/><rect x="-66" y="{hy-38}" width="132" height="12" rx="5" fill="#E0AE1E"{_o(2.2)}/>')
    # face: tall dark eyes, thin brows, a simple smile
    fx = hx + t * 12
    ey = hy + (8 if woman else 0)
    blink = (f'<animate attributeName="ry" values="8.5;8.5;1;8.5" keyTimes="0;.94;.97;1" dur="{3.6 + t0:.2f}s" repeatCount="indefinite"/>' if art.ANIM else "")
    for k in (-1, 1):
        h.append(f'<ellipse cx="{fx + k*17}" cy="{ey}" rx="5.4" ry="8.5" fill="#2A1F1C">{blink}</ellipse>')
        h.append(f'<path d="M{fx + k*17 - 12},{ey-21} Q{fx + k*17 + k*1},{ey-29} {fx + k*17 + 12},{ey-22}" fill="none" stroke="{OUT}" stroke-width="3" stroke-linecap="round"/>')
    has_beard = (not woman) and p.get("beard", "none") != "none"
    my = ey + (36 if has_beard else 28)
    h.append(f'<path d="M{fx-12},{my} Q{fx},{my+12} {fx+12},{my}" fill="none" stroke="{"#E8A39A" if has_beard else MOUTH}" stroke-width="3.6" stroke-linecap="round"/>')
    if p.get("glasses"):
        h.append(f'<g fill="none" stroke="#3A2A22" stroke-width="3"><circle cx="{fx-17}" cy="{ey}" r="14"/><circle cx="{fx+17}" cy="{ey}" r="14"/><line x1="{fx-3}" y1="{ey}" x2="{fx+3}" y2="{ey}"/></g>')
    hs = "".join(h)
    if art.ANIM and pose in ("talk", "shake", "wave"):
        amp = 4 if pose == "talk" else 2
        hs = (f'<g>{hs}<animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" '
              f'dur="{1.6 if pose == "talk" else 2.2}s" begin="{t0}s" repeatCount="indefinite"/></g>')
    o.append(hs)

    # --- the right arm in front (attached at the shoulder: it only turns around it)
    px, py = -(sh - 26), sy + 34
    if pose == "wave":
        d = f"M{px},{py} Q{px-58},{py+56} {px-46},{py-46}"
        arm = _sleeve(d, sleeve) + hand_open(skin, px - 46, py - 60, -6, 1, 1.2)
        o.append(_rot(arm, (-7, 9, -7), px, py, 1.1, t0))
    elif pose == "shake":
        tx = face * 150 / s       # the middle between the two people (they stand 300 apart)
        d = f"M{px},{py} Q{(px+tx)/2 - face*6},{py+96} {tx - face*30},{py+66}"
        arm = _sleeve(d, sleeve) + hand_shake(skin, tx - face * 4, py + 66, face)
        o.append(_rot(arm, (0, -2.5, 0, 2.5, 0), px, py, 0.9))
    elif pose in ("talk", "point"):
        tx = face * (sh + 34) if face == 1 else face * (sh + 70)
        ty = py + (50 if pose == "talk" else 10)
        d = f"M{px},{py} Q{(px+tx)/2 - face*30},{py+124} {tx - face*30},{ty+10}"
        arm = _sleeve(d, sleeve) + hand_open(skin, tx - face * 22, ty + 6, face * 78, -face, 1.2)
        o.append(_rot(arm, (0, -face * 6, 0), px, py, 1.6 if pose == "talk" else 1.3, t0))
    elif pose in ("self", "pray", "hold", "drink"):
        d = f"M{px},{py} Q{px-34},{py+120} {-14},{py+66}"
        arm = _sleeve(d, sleeve) + hand_open(skin, -6, py + 62, 62, -1, 1.3)
        o.append(_rot(arm, (0, 4, 0), px, py, 1.5, t0))
        if pose == "hold":
            o.append(f'<g transform="translate(-44,{py+34}) rotate(-6)"><rect width="88" height="62" rx="5" fill="{GOLD}"{_o(2.2)}/><rect x="5" y="5" width="36" height="52" fill="#F8F1DF"/><rect x="47" y="5" width="36" height="52" fill="#F8F1DF"/></g>')
    o.append("</g>")
    return "".join(o)


def _plant(x, y, k=1.0):
    leaves = "".join(
        f'<ellipse cx="0" cy="-62" rx="17" ry="48" fill="{c}" transform="rotate({a})"/>'
        for a, c in ((-58, "#6E9A5B"), (-28, "#7FA96A"), (0, "#6E9A5B"), (30, "#86B072"), (60, "#6E9A5B")))
    return (f'<g transform="translate({x},{y}) scale({k})">{leaves}'
            f'<path d="M-34,0 L34,0 L27,62 Q0,70 -27,62 Z" fill="#F0DDBE"/><rect x="-37" y="-6" width="74" height="13" rx="6" fill="#F5E6CC"/></g>')


def room(kind):
    """Warm pastel rooms of the sample; other kinds keep the first drawing (None)."""
    if kind == "living":
        return ('<rect width="640" height="480" fill="#F3E9DD"/><rect y="408" width="640" height="72" fill="#DFCDB2"/>'
                '<rect x="420" y="40" width="190" height="170" rx="4" fill="#FFFFFF"/><rect x="430" y="50" width="80" height="150" fill="#B9D3EF"/><rect x="520" y="50" width="80" height="150" fill="#B9D3EF"/>'
                '<rect x="262" y="70" width="120" height="96" rx="3" fill="#C9965A"/><rect x="272" y="80" width="100" height="76" fill="#FBEBD0"/>'
                '<path d="M284,146 L312,112 L328,130 L344,108 L362,146 Z" fill="#C8A873"/>'
                '<rect x="20" y="236" width="230" height="190" rx="26" fill="#3F4F75"/><rect x="6" y="300" width="70" height="130" rx="22" fill="#4A5B84"/>'
                '<rect x="26" y="424" width="12" height="16" fill="#3A2A22"/>'
                + _plant(596, 372, 0.9))
    if kind == "street":
        win = "".join(f'<path d="M{x},{y+44} L{x},{y+16} Q{x+15},{y-6} {x+30},{y+16} L{x+30},{y+44} Z" fill="#CDB08A"/>'
                      for x, y in ((70, 190), (130, 190), (250, 150), (310, 150), (250, 250), (310, 250), (500, 200), (560, 200), (500, 290), (560, 290)))
        return ('<rect width="640" height="480" fill="#F3E8DB"/><rect y="408" width="640" height="72" fill="#DCCBB0"/>'
                '<rect x="40" y="150" width="150" height="258" fill="#EADBC5"/><rect x="220" y="100" width="150" height="308" fill="#E6D4BA"/><rect x="470" y="160" width="150" height="248" fill="#EADBC5"/>'
                + win + '<ellipse cx="408" cy="380" rx="52" ry="46" fill="#7E9E64"/><ellipse cx="444" cy="396" rx="34" ry="30" fill="#8BAA70"/>')
    return None
