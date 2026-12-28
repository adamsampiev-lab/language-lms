"""Flat vector illustrations for Yusr, in the Arabic Talk palette (black, gold, cream).

Everything is drawn in code so the same characters look the same in every picture.
A picture is 640 x 480 (4:3). `scene(...)` returns a full SVG string.
"""
from __future__ import annotations

W, H = 640, 480
# "Живая мини-сцена" (owner 2026-12-24): small looping SMIL animations inside the SVG (arms wave and
# shake, heads nod while talking, eyes blink, bubbles pop in, the addressee glows). SMIL works in the
# app's inline SVG and keeps local coordinates. ANIM = False gives the old still pictures.
ANIM = True
LOOK = 3  # 3 = people3.py (owner's sample people, approved 2026-12-24); 2 = people2.py; 1 = the first people
HEADS = "a"  # hair / head-wear look, see heads.py
_seq = [0]
def _t(x: float) -> float:
    """A start offset so that people in one picture don't move in step."""
    _seq[0] += 1
    return round(((x * 7 + _seq[0] * 37) % 100) / 100 * 1.2, 2)
def _rot(inner: str, vals: str, dur: float, begin: float) -> str:
    return f'<g>{inner}<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>'
def _move(inner: str, vals: str, dur: float, begin: float) -> str:
    return f'<g>{inner}<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></g>'
def pop(inner: str, delay: float = 0.4) -> str:
    """Appears once (bubbles, labels): fades in and rises a little, then stays."""
    if not ANIM:
        return inner
    return (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" dur=".45s" begin="{delay}s" fill="freeze"/>'
            f'<animateTransform attributeName="transform" type="translate" from="0 14" to="0 0" dur=".45s" begin="{delay}s" fill="freeze"/>{inner}</g>')
def glow(x: float, y: float, rx: float, ry: float) -> str:
    """A soft pulsing light behind the person spoken to."""
    if LOOK >= 2:
        import people2
        return people2.glow(x, y, rx, ry)
    a = (f'<animate attributeName="opacity" values=".35;.75;.35" dur="2.2s" repeatCount="indefinite"/>' if ANIM else '')
    return (f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#F3D27A" opacity=".45">{a}</ellipse>'
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round"/>')
def gender(g: str, x: float, y: float) -> str:
    """♀ / ♂ sign: who is spoken to (كَ / كِ)."""
    col = "#C0567A" if g == "f" else "#2F6BB0"
    if g == "f":  # circle with a cross under it
        mark = f'<circle cx="{x}" cy="{y-5}" r="8" fill="none" stroke="#FFF" stroke-width="3.5"/><path d="M{x},{y+3} V{y+15} M{x-6},{y+9} H{x+6}" stroke="#FFF" stroke-width="3.5" stroke-linecap="round"/>'
    else:  # circle with an arrow up-right
        mark = f'<circle cx="{x-4}" cy="{y+4}" r="8" fill="none" stroke="#FFF" stroke-width="3.5"/><path d="M{x+2},{y-2} L{x+11},{y-11} M{x+3},{y-11} H{x+11} V{y-3}" stroke="#FFF" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return pop(f'<circle cx="{x}" cy="{y}" r="22" fill="{col}"/>{mark}', 0.9)
GOLD, GOLD2, CREAM, BLACK = "#D4A437", "#E8C266", "#F3EBD8", "#0B0B0B"

SKIN = {"l": "#F1C7A0", "m": "#D9A47A", "t": "#B97E57", "d": "#8A5A3C"}
HAIR = {"black": "#1E1A17", "brown": "#4A3020", "grey": "#8C8680"}

# ---------------------------------------------------------------- cast
# Every named person in the book keeps one look throughout.
CAST: dict[str, dict] = {
    # men
    "khalid": dict(g="m", skin="m", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="red", beard="full"),
    "khalil": dict(g="m", skin="l", top="shirt", cloth="#3E6E9E", hair="black", beard="short"),
    "muhammad": dict(g="m", skin="t", top="thobe", cloth="#FFFFFF", head="ghutra", ghutra="white", beard="full"),
    "ali": dict(g="m", skin="t", top="kameez", cloth="#8DA67A", head="cap", beard="full"),
    "ahmad": dict(g="m", skin="m", top="shirt", cloth="#C9783B", hair="black", beard="none"),
    "mahmud": dict(g="m", skin="l", top="jacket", cloth="#2F3B4C", inner="#FFFFFF", hair="brown", beard="short"),
    "said": dict(g="m", skin="t", top="polo", cloth="#2E7D6B", hair="black", beard="short"),
    "iqbal": dict(g="m", skin="t", top="kameez", cloth="#D8CFB8", hair="black", beard="full"),
    "anwar": dict(g="m", skin="m", top="shirt", cloth="#7A5C99", hair="black", beard="short"),
    "brother": dict(g="m", skin="m", top="sweater", cloth="#5D7B5A", hair="black", beard="short"),
    "friend": dict(g="m", skin="m", top="shirt", cloth="#B2453B", hair="brown", beard="none"),
    "teacher": dict(g="m", skin="m", top="jacket", cloth="#3A3F4A", inner="#E8E2D2", hair="grey", beard="full", glasses=True),
    "engineer": dict(g="m", skin="t", top="vest", cloth="#4D6E8F", hair="black", beard="short", helmet=True),
    "doctor_m": dict(g="m", skin="l", top="coat", cloth="#9FC3D8", hair="brown", beard="short", steth=True),
    "student_m": dict(g="m", skin="m", top="hoodie", cloth="#2E5E8C", hair="black", beard="none", bag=True),
    "turk_m": dict(g="m", skin="l", top="jacket", cloth="#6B2E2E", inner="#FFFFFF", hair="brown", beard="short"),
    "egypt_m": dict(g="m", skin="t", top="shirt", cloth="#E2B85A", hair="black", beard="none"),
    "syria_m": dict(g="m", skin="l", top="sweater", cloth="#3F5D4B", hair="black", beard="short"),
    "pak_m": dict(g="m", skin="t", top="kameez", cloth="#E8E2D2", head="cap", beard="full"),
    # women
    "khawla": dict(g="f", skin="l", top="abaya", cloth="#2A2A2E", hijab="#7B2D3B"),
    "khadija": dict(g="f", skin="m", top="abaya", cloth="#1F2A3D", hijab="#C9A15B"),
    "fatima": dict(g="f", skin="m", top="dress", cloth="#5B4E7A", hijab="#E7D9C0"),
    "sister": dict(g="f", skin="m", top="dress", cloth="#2F5F5A", hijab="#D9C8A6"),
    "friend_f": dict(g="f", skin="l", top="dress", cloth="#A2513E", hijab="#2F3B4C"),
    "teacher_f": dict(g="f", skin="m", top="dress", cloth="#3A3F4A", hijab="#B8873A", glasses=True),
    "doctor_f": dict(g="f", skin="l", top="coat", cloth="#9FC3D8", hijab="#2E5E8C", steth=True),
    "engineer_f": dict(g="f", skin="t", top="vest", cloth="#4D6E8F", hijab="#E7D9C0", helmet=True),
    "student_f": dict(g="f", skin="m", top="dress", cloth="#6B7F4A", hijab="#E2B85A", bag=True),
    "turk_f": dict(g="f", skin="l", top="dress", cloth="#8C2F39", hijab="#E7D9C0"),
    "egypt_f": dict(g="f", skin="t", top="dress", cloth="#C9783B", hijab="#1F2A3D"),
    "syria_f": dict(g="f", skin="l", top="dress", cloth="#3F5D4B", hijab="#D4A437"),
    "pak_f": dict(g="f", skin="t", top="dress", cloth="#2E7D6B", hijab="#E8C266"),
}


def _shade(hexc: str, k: float) -> str:
    h = hexc.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    f = (lambda c: int(max(0, min(255, c * k))))
    return f"#{f(r):02X}{f(g):02X}{f(b):02X}"


# ---------------------------------------------------------------- person
def person(p: dict | str, x: float, base: float, s: float = 1.0, pose: str = "stand", face: int = 1, badge: str | None = None, turn: int = 0) -> str:
    """One person, front view, from the hips up. (x, base) is the bottom centre.
    pose: stand, wave, point, shake, self, hold (book), talk.  face: 1 looks right, -1 left (arm side).
    turn: 0 front view; 1 / -1 head in three-quarter view looking right / left."""
    if LOOK == 2:
        import people2
        return people2.person(p, x, base + 8 * s, s * 0.88, pose, face, badge, turn)
    if LOOK == 3:
        import people3
        return people3.person(p, x, base, s, pose, face, badge, turn)
    if isinstance(p, str):
        p = CAST[p]
    skin = SKIN[p["skin"]]
    cloth = p["cloth"]
    dark = _shade(cloth, 0.82)
    out = [f'<g transform="translate({x:.1f},{base:.1f}) scale({s:.3f})">']
    # torso: from y=-200 (shoulders) to 0
    shoulder = (62 if p["g"] == "m" else 54) + p.get("wide", 0)
    if p["top"] in ("thobe", "kameez", "abaya", "dress"):
        out.append(f'<path d="M{-shoulder},-196 Q0,-212 {shoulder},-196 L{shoulder+14},0 L{-shoulder-14},0 Z" fill="{cloth}"/>')
    else:
        out.append(f'<path d="M{-shoulder},-196 Q0,-212 {shoulder},-196 L{shoulder+6},0 L{-shoulder-6},0 Z" fill="{cloth}"/>')
    # clothing details
    t = p["top"]
    if t == "thobe":
        out.append(f'<path d="M-10,-196 L0,-150 L10,-196" fill="none" stroke="{_shade(cloth,0.85)}" stroke-width="3"/>')
        out.append(f'<line x1="0" y1="-150" x2="0" y2="-60" stroke="{_shade(cloth,0.88)}" stroke-width="2"/>')
    elif t == "kameez":
        out.append(f'<path d="M-12,-198 L0,-160 L12,-198" fill="none" stroke="{dark}" stroke-width="3"/>')
        for yy in (-150, -130, -110):
            out.append(f'<circle cx="0" cy="{yy}" r="3" fill="{dark}"/>')
    elif t in ("shirt", "polo"):
        out.append(f'<path d="M-22,-200 L0,-178 L22,-200 L14,-206 L0,-192 L-14,-206 Z" fill="{_shade(cloth,1.12)}"/>')
        out.append(f'<line x1="0" y1="-180" x2="0" y2="0" stroke="{dark}" stroke-width="2"/>')
    elif t == "jacket":
        inner = p.get("inner", "#FFFFFF")
        out.append(f'<path d="M-24,-204 L0,-120 L24,-204 Z" fill="{inner}"/>')
        out.append(f'<path d="M-24,-204 L-6,-120 L-30,-150 Z M24,-204 L6,-120 L30,-150 Z" fill="{dark}"/>')
        out.append(f'<line x1="0" y1="-120" x2="0" y2="0" stroke="{dark}" stroke-width="3"/>')
    elif t == "sweater":
        out.append(f'<path d="M-26,-204 Q0,-180 26,-204" fill="none" stroke="{dark}" stroke-width="7"/>')
    elif t == "hoodie":
        out.append(f'<path d="M-40,-204 Q0,-160 40,-204" fill="none" stroke="{dark}" stroke-width="10"/>')
        out.append(f'<line x1="-10" y1="-180" x2="-12" y2="-140" stroke="#FFFFFF" stroke-width="3"/><line x1="10" y1="-180" x2="12" y2="-140" stroke="#FFFFFF" stroke-width="3"/>')
    elif t == "vest":
        out.append(f'<path d="M{-shoulder+8},-190 L-16,-190 L-16,0 L{-shoulder-4},0 Z M{shoulder-8},-190 L16,-190 L16,0 L{shoulder+4},0 Z" fill="#E98A2B"/>')
        out.append(f'<rect x="{-shoulder}" y="-90" width="{2*shoulder}" height="10" fill="#F3EBD8" opacity=".85"/>')
    elif t == "coat":
        out.append(f'<path d="M{-shoulder},-196 Q0,-212 {shoulder},-196 L{shoulder+10},0 L{-shoulder-10},0 Z" fill="#FAFAF7"/>')
        out.append(f'<path d="M-20,-204 L0,-140 L20,-204 Z" fill="{cloth}"/>')
        out.append(f'<path d="M-20,-204 L-4,-140 L-26,-160 Z M20,-204 L4,-140 L26,-160 Z" fill="#E6E4DE"/>')
        out.append('<line x1="0" y1="-140" x2="0" y2="0" stroke="#D8D6D0" stroke-width="2"/>')
        out.append('<rect x="22" y="-120" width="22" height="16" rx="3" fill="none" stroke="#D8D6D0" stroke-width="2"/>')
    elif t == "abaya":
        out.append(f'<path d="M-8,-190 L0,-60 L8,-190" fill="none" stroke="{GOLD}" stroke-width="2.5" opacity=".8"/>')
    elif t == "dress":
        out.append(f'<path d="M-30,-150 Q0,-140 30,-150" fill="none" stroke="{dark}" stroke-width="3"/>')

    # arms
    arm_w = 26
    sleeve = "#FAFAF7" if t == "coat" else cloth
    def arm(side: int, kind: str) -> str:
        sx = side * (shoulder - 6)
        if kind == "down":
            d = f"M{sx},-186 Q{sx + side*20},-110 {sx + side*12},-40"
            hand = (sx + side * 12, -40)
        elif kind == "wave":
            d = f"M{sx},-186 Q{sx + side*48},-200 {sx + side*56},-270"
            hand = (sx + side * 56, -276)
        elif kind == "point":
            d = f"M{sx},-186 Q{sx + side*50},-170 {sx + side*110},-178"
            hand = (sx + side * 116, -178)
        elif kind == "shake":
            d = f"M{sx},-186 Q{sx + side*36},-120 {sx + side*88},-112"
            hand = (sx + side * 94, -112)
        elif kind == "shakex":  # the far-side arm reaches across the body (right hand of a person facing right)
            hx = -side * (shoulder - 6 + 94)
            d = f"M{sx},-186 Q{-side*10},-104 {hx - side*6},-112"
            hand = (hx, -112)
        elif kind == "self":
            d = f"M{sx},-186 Q{sx + side*30},-120 {-side*6},-150"
            hand = (-side * 4, -150)
        elif kind == "fold":
            d = f"M{sx},-186 Q{sx + side*26},-130 {side*10},-142"
            hand = (side * 8, -142)
        elif kind == "hold":
            d = f"M{sx},-186 Q{sx + side*20},-110 {side*6},-96"
            hand = (side * 10, -96)
        elif kind == "drink":
            d = f"M{sx},-186 Q{sx + side*46},-150 {side*48},-222"
            hand = (side * 48, -224)
        elif kind == "talk":
            d = f"M{sx},-186 Q{sx + side*44},-120 {sx + side*40},-130"
            hand = (sx + side * 42, -134)
        else:
            raise ValueError(kind)
        return (
            f'<path d="{d}" fill="none" stroke="{_shade(sleeve,0.92)}" stroke-width="{arm_w}" stroke-linecap="round"/>'
            f'<circle cx="{hand[0]:.0f}" cy="{hand[1]:.0f}" r="13" fill="{skin}"/>'
        )

    front = {"stand": "down", "wave": "wave", "point": "point", "shake": "shake", "self": "self", "hold": "hold", "talk": "talk", "pray": "fold", "drink": "drink"}[pose]
    back = "hold" if pose == "hold" else "fold" if pose == "pray" else "down"
    # Handshake is always right hand to right hand (owner 2026-12-24). The body is drawn from the front, so
    # the person's right arm is on the left of the picture: a person facing right reaches across with it.
    cross = pose == "shake" and face == 1
    out.append(arm(face if cross else -face, "down" if cross else back))
    fa = arm(-face, "shakex") if cross else arm(face, front)
    if ANIM:
        sx, b0 = face * (shoulder - 6), _t(x)
        if front == "wave":
            fa = _rot(fa, f"{-face*10} {sx} -186;{face*14} {sx} -186;{-face*10} {sx} -186", 1.1, b0)
        elif front == "shake":
            px = -sx if cross else sx
            fa = _rot(fa, f"0 {px} -186;{-face*3} {px} -186;0 {px} -186;{face*3} {px} -186;0 {px} -186", 0.9, 0)
        elif front == "talk":
            fa = _rot(fa, f"0 {sx} -186;{-face*14} {sx} -186;0 {sx} -186", 1.6, b0)
        elif front == "point":
            fa = _rot(fa, f"0 {sx} -186;{-face*5} {sx} -186;0 {sx} -186", 1.3, b0)
        elif front == "self":
            fa = _rot(fa, f"0 {sx} -186;{face*5} {sx} -186;0 {sx} -186", 1.4, b0)
        # (arms only ever turn around the shoulder, so they stay attached: owner 2026-12-24)
        elif front == "drink":
            fa = _rot(fa, f"0 {sx} -186;{face*6} {sx} -186;0 {sx} -186", 2.4, b0)
    out.append(fa)
    if pose == "hold":
        out.append(f'<g transform="translate(-34,-128) rotate(-6)"><rect width="68" height="50" rx="4" fill="{GOLD}"/><rect x="4" y="4" width="28" height="42" fill="{CREAM}"/><rect x="36" y="4" width="28" height="42" fill="{CREAM}"/></g>')
    if p.get("bag") and pose != "hold":
        out.append(f'<path d="M{-shoulder+10},-196 L{shoulder-20},-40" stroke="#2A2620" stroke-width="7"/>')
    if p.get("steth"):
        out.append('<path d="M-16,-196 Q-26,-130 0,-120 Q26,-130 16,-196" fill="none" stroke="#3A3F4A" stroke-width="5"/><circle cx="0" cy="-116" r="8" fill="#9AA3AD"/>')

    # neck + head
    head_at = len(out)
    out.append(f'<rect x="-14" y="-226" width="28" height="30" fill="{_shade(skin,0.9)}"/>')
    hy = -270  # head centre
    if p["g"] == "f" and p.get("long_hair"):
        hc = HAIR.get(p.get("hair", "brown"), p.get("hair", "#4A3020"))
        out.append(f'<path d="M-44,{hy-10} Q-50,{hy-62} 0,{hy-60} Q50,{hy-62} 44,{hy-10} L50,-200 L-50,-200 Z" fill="{hc}"/>')
        out.append(f'<ellipse cx="{turn*4}" cy="{hy+2}" rx="34" ry="40" fill="{skin}"/>')
        out.append(f'<path d="M-38,{hy-8} Q-30,{hy-52} 0,{hy-48} Q30,{hy-52} 38,{hy-8} Q30,{hy-36} 0,{hy-38} Q-30,{hy-36} -38,{hy-8} Z" fill="{hc}"/>')
    elif p["g"] == "f" and HEADS != "a":
        import heads
        b_, o_ = heads.hijab(HEADS, p.get("hijab", "#7B2D3B"), hy, turn)
        out.append(b_)
        out.append(f'<ellipse cx="{turn*5}" cy="{hy+4}" rx="32" ry="38" fill="{skin}"/>')
        out.append(o_)
    elif p["g"] == "f":
        hj = p.get("hijab", "#7B2D3B")
        out.append(f'<path d="M-58,-196 Q-62,-300 0,-322 Q62,-300 58,-196 Q30,-170 0,-168 Q-30,-170 -58,-196 Z" fill="{hj}"/>')
        out.append(f'<ellipse cx="{turn*5}" cy="{hy+4}" rx="33" ry="39" fill="{skin}"/>')
        out.append(f'<path d="M-38,{hy-8} Q0,{hy-58} 38,{hy-8} Q34,{hy-34} 0,{hy-46} Q-34,{hy-34} -38,{hy-8} Z" fill="{_shade(hj,0.85)}"/>')
    else:
        out.append(f'<ellipse cx="{turn*3}" cy="{hy}" rx="36" ry="42" fill="{skin}"/>')
        if turn:
            out.append(f'<ellipse cx="{-turn*25}" cy="{hy+4}" rx="7" ry="11" fill="{_shade(skin,0.9)}"/>')
        if not turn:
            out.append(f'<ellipse cx="-36" cy="{hy+4}" rx="7" ry="11" fill="{skin}"/><ellipse cx="36" cy="{hy+4}" rx="7" ry="11" fill="{skin}"/>')
        hc = HAIR.get(p.get("hair", "black"), "#1E1A17")
        head = p.get("head")
        if HEADS != "a" and head in (None, "ghutra", "cap"):
            import heads
            if head == "ghutra":
                b_, o_ = heads.ghutra(HEADS, p.get("ghutra") == "red", hy, turn, skin)
                # the face sits between the cloth behind and the cloth over the forehead
                o_ = f'<ellipse cx="{turn*5}" cy="{hy+4}" rx="32" ry="38" fill="{skin}"/>' + o_
            elif head == "cap":
                b_, o_ = heads.cap(HEADS, hy, turn)
            else:
                b_, o_ = heads.men_hair(HEADS, hc, hy, turn)
            out.append(b_ + o_)
            head = "done"
        if head == "ghutra":
            col = "#FFFFFF"
            gp = f"M-46,{hy-14} C-48,{hy-58} -26,{hy-70} 0,{hy-70} C26,{hy-70} 48,{hy-58} 46,{hy-14} L64,-188 L38,-200 L36,{hy+10} L-36,{hy+10} L-38,-200 L-64,-188 Z"
            out.append(f'<path d="{gp}" fill="{col}"/>')
            if p.get("ghutra") == "red":
                out.append(f'<path d="{gp}" fill="url(#check)"/>')
            out.append(f'<path d="M-40,{hy-34} Q0,{hy-46} 40,{hy-34}" fill="none" stroke="#151515" stroke-width="7" stroke-linecap="round"/>')
            out.append(f'<path d="M-40,{hy-26} Q0,{hy-38} 40,{hy-26}" fill="none" stroke="#151515" stroke-width="7" stroke-linecap="round"/>')
            out.append(f'<ellipse cx="{turn*5}" cy="{hy+4}" rx="32" ry="38" fill="{skin}"/>')
        elif head == "police":
            out.append(f'<path d="M-38,{hy-6} Q-42,{hy-40} 0,{hy-40} Q40,{hy-40} 38,{hy-6} Z" fill="{hc}"/>')
            out.append(f'<path d="M-44,{hy-30} Q-46,{hy-78} 0,{hy-80} Q46,{hy-78} 44,{hy-30} Z" fill="#1F2E4A"/><rect x="-46" y="{hy-36}" width="92" height="12" rx="3" fill="#0F1A2E"/>'
                       f'<path d="M-40,{hy-24} Q0,{hy-12} 40,{hy-24} L36,{hy-30} L-36,{hy-30} Z" fill="#0B0B0B"/><circle cx="0" cy="{hy-56}" r="8" fill="#D4A437"/>')
        elif head == "cap":
            out.append(f'<path d="M-34,{hy-26} Q0,{hy-64} 34,{hy-26} Z" fill="#F3EBD8" stroke="{GOLD}" stroke-width="3"/>')
        elif head != "done":
            out.append(f'<path d="M-38,{hy-6} Q-42,{hy-56} 0,{hy-50} Q40,{hy-58} 38,{hy-6} Q30,{hy-30} 0,{hy-34} Q-24,{hy-34} -38,{hy-6} Z" fill="{hc}"/>')
        beard = p.get("beard", "none")
        bc = HAIR.get(p.get("hair", "black"), "#1E1A17") if p.get("hair") != "grey" else "#9A948C"
        out.append(f'<g transform="translate({turn*7},0)">')
        if beard == "full":
            out.append(f'<path d="M-32,{hy+2} Q-30,{hy+50} 0,{hy+54} Q30,{hy+50} 32,{hy+2} Q20,{hy+30} 0,{hy+30} Q-20,{hy+30} -32,{hy+2} Z" fill="{bc}"/>')
        elif beard == "short":
            out.append(f'<path d="M-30,{hy+8} Q-26,{hy+42} 0,{hy+44} Q26,{hy+42} 30,{hy+8} Q20,{hy+32} 0,{hy+32} Q-20,{hy+32} -30,{hy+8} Z" fill="{bc}" opacity=".75"/>')
        out.append("</g>")
        if p.get("helmet"):
            out.append(f'<path d="M-42,{hy-18} Q-40,{hy-76} 0,{hy-78} Q40,{hy-76} 42,{hy-18} Z" fill="#F2C230"/><rect x="-48" y="{hy-22}" width="96" height="9" rx="4" fill="#E0AE1E"/>')
    if p["g"] == "f" and p.get("helmet"):
        out.append(f'<path d="M-44,{hy-26} Q-42,{hy-84} 0,{hy-86} Q42,{hy-84} 44,{hy-26} Z" fill="#F2C230"/><rect x="-50" y="{hy-30}" width="100" height="9" rx="4" fill="#E0AE1E"/>')
    # face (shifted toward the side the head turns to)
    ey = hy - 2
    out.append(f'<g transform="translate({turn*11},0)">')
    if turn:
        out.append(f'<path d="M{turn*2},{ey+4} L{turn*9},{hy+12} L{turn*1},{hy+13}" stroke="{_shade(skin,0.78)}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    blink = (f'<animate attributeName="r" values="3.6;3.6;0.6;3.6" keyTimes="0;.94;.97;1" dur="{3.6 + _t(x):.2f}s" repeatCount="indefinite"/>' if ANIM else '')
    out.append(f'<circle cx="-13" cy="{ey}" r="3.6" fill="#1E1A17">{blink}</circle><circle cx="13" cy="{ey}" r="3.6" fill="#1E1A17">{blink}</circle>')
    out.append(f'<path d="M-20,{ey-12} Q-13,{ey-16} -6,{ey-12} M6,{ey-12} Q13,{ey-16} 20,{ey-12}" stroke="#2A211B" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    out.append(f'<path d="M-10,{hy+18} Q0,{hy+26} 10,{hy+18}" stroke="#7A3B2E" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if p.get("glasses"):
        out.append(f'<g fill="none" stroke="#2A2620" stroke-width="2.5"><circle cx="-13" cy="{ey}" r="10"/><circle cx="13" cy="{ey}" r="10"/><line x1="-3" y1="{ey}" x2="3" y2="{ey}"/></g>')
    out.append("</g>")
    if ANIM and pose in ("talk", "shake", "wave"):
        head = "".join(out[head_at:])
        del out[head_at:]
        amp = 4 if pose == "talk" else 2
        out.append(_move(head, f"0 0;0 {amp};0 0", 1.6 if pose == "talk" else 2.2, _t(x)))
    if pose == "drink":
        out.append(f'<g transform="translate({face*46},-236) rotate({-face*28})"><path d="M-11,-30 L11,-30 L8,14 L-8,14 Z" fill="{p.get('cup', '#CFE3EE')}" stroke="#FFFFFF" stroke-width="2.5" opacity=".95"/></g>')
    if p.get("wide", 0) > 10:
        out.append(f'<path d="M{-shoulder+10},-70 Q0,-30 {shoulder-10},-70" fill="none" stroke="{dark}" stroke-width="4" opacity=".6"/>')
    if badge:
        out.append(f'<g transform="translate({-shoulder+22},-150) scale(.34)">{flag(badge, 0, 0, 80)}</g>')
    out.append("</g>")
    return "".join(out)


def on_head(x, base, s=1.0, turn=1):
    """Transform for something worn on the head (caps, bandage, headset), drawn around the first look's head
    (centre 0,-270, radius 38 x 42): the look-3 head is bigger, lower and a little to the side it looks to."""
    if LOOK != 3:
        return f"translate({x},{base}) scale({s})"
    return f"translate({x},{base}) scale({s}) translate({7 * (turn or 1)},-238) scale(1.36) translate(0,277)"


# ---------------------------------------------------------------- flags & places
def flag(c: str, x: float, y: float, w: float) -> str:
    h = w * 2 / 3
    g = [f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" rx="{w*0.06}" fill="#fff"/>']
    if c == "pk":
        g.append(f'<rect width="{w*0.25}" height="{h}" fill="#fff"/><rect x="{w*0.25}" width="{w*0.75}" height="{h}" fill="#01411C"/>')
        g.append(f'<circle cx="{w*0.62}" cy="{h*0.5}" r="{h*0.28}" fill="#fff"/><circle cx="{w*0.67}" cy="{h*0.44}" r="{h*0.25}" fill="#01411C"/>')
        g.append(_star(w * 0.72, h * 0.38, h * 0.09, "#fff"))
    elif c == "tr":
        g.append(f'<rect width="{w}" height="{h}" fill="#E30A17"/><circle cx="{w*0.4}" cy="{h*0.5}" r="{h*0.25}" fill="#fff"/><circle cx="{w*0.44}" cy="{h*0.5}" r="{h*0.2}" fill="#E30A17"/>')
        g.append(_star(w * 0.6, h * 0.5, h * 0.12, "#fff"))
    elif c == "eg":
        g.append(f'<rect width="{w}" height="{h/3}" fill="#CE1126"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#000"/><path transform="translate({w/2},{h/2}) scale({h*0.0135})" d="M0,-9 Q3,-9 3,-6 L9,-8 L9,4 L4,2 L4,6 L7,9 L-7,9 L-4,6 L-4,2 L-9,4 L-9,-8 L-3,-6 Q-3,-9 0,-9 Z" fill="#C09300"/>')
    elif c == "sy":
        g.append(f'<rect width="{w}" height="{h/3}" fill="#007A3D"/><rect y="{h*2/3}" width="{w}" height="{h/3}" fill="#000"/>')
        for k in (0.3, 0.5, 0.7):
            g.append(_star(w * k, h / 2, h * 0.1, "#CE1126"))
    g.append("</g>")
    return "".join(g)


def _star(cx: float, cy: float, r: float, fill: str) -> str:
    import math

    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy - rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def landmark(c: str) -> str:
    """A simple landmark for each country, drawn on the 640 x 480 canvas."""
    if c == "eg":  # pyramids in the desert
        return (
            f'<rect width="{W}" height="{H}" fill="#F6E3B4"/><circle cx="500" cy="110" r="48" fill="{GOLD2}"/>'
            '<rect y="330" width="640" height="150" fill="#E9C985"/>'
            '<polygon points="120,340 260,130 400,340" fill="#D9A85B"/><polygon points="260,130 400,340 300,340" fill="#C08F45"/>'
            '<polygon points="360,340 460,190 560,340" fill="#D9A85B"/><polygon points="460,190 560,340 490,340" fill="#C08F45"/>'
        )
    if c == "tr":  # mosque with minarets over the Bosphorus
        return (
            f'<rect width="{W}" height="{H}" fill="#F4D7B0"/><circle cx="130" cy="110" r="44" fill="#F2B880"/>'
            '<rect y="360" width="640" height="120" fill="#4F7FA8"/>'
            '<path d="M200,360 L200,270 Q320,150 440,270 L440,360 Z" fill="#6E5B6E"/><path d="M260,270 Q320,200 380,270 Z" fill="#7F6B80"/>'
            '<rect x="160" y="150" width="14" height="210" fill="#6E5B6E"/><polygon points="160,150 167,110 174,150" fill="#6E5B6E"/>'
            '<rect x="466" y="150" width="14" height="210" fill="#6E5B6E"/><polygon points="466,150 473,110 480,150" fill="#6E5B6E"/>'
            '<path d="M0,390 Q160,375 320,390 T640,390" stroke="#3D6A92" stroke-width="6" fill="none"/>'
        )
    if c == "sy":  # old arches and columns
        return (
            f'<rect width="{W}" height="{H}" fill="#F3DFC2"/><circle cx="520" cy="100" r="40" fill="{GOLD2}"/>'
            '<rect y="370" width="640" height="110" fill="#DCC29A"/>'
            '<path d="M180,370 L180,200 L460,200 L460,370 L400,370 L400,260 Q320,190 240,260 L240,370 Z" fill="#C79A6A"/>'
            '<rect x="170" y="180" width="300" height="24" fill="#B88A5A"/>'
            + "".join(f'<rect x="{x}" y="230" width="18" height="140" fill="#C79A6A"/>' for x in (60, 110, 520, 570))
        )
    if c == "pk":  # minaret tower and hills
        return (
            f'<rect width="{W}" height="{H}" fill="#DCEBD7"/><circle cx="120" cy="100" r="40" fill="{GOLD2}"/>'
            '<path d="M0,380 Q160,300 320,360 T640,330 L640,480 L0,480 Z" fill="#7FA36B"/>'
            '<polygon points="300,380 310,120 330,120 340,380" fill="#E8E2D2"/><path d="M296,170 Q320,140 344,170 Z" fill="#E8E2D2"/>'
            '<polygon points="314,120 320,70 326,120" fill="#E8E2D2"/><rect x="270" y="360" width="100" height="24" fill="#E8E2D2"/>'
        )
    raise ValueError(c)


ARNAME = {"eg": "مِصْر", "tr": "تُرْكِيا", "sy": "سورِيا", "pk": "باكِسْتان"}


# ---------------------------------------------------------------- backgrounds
def room(kind: str = "living") -> str:
    """Modern interiors: living room, office, classroom, clinic, site, street."""
    if LOOK >= 2:
        import people2
        r2 = people2.room(kind)
        if r2:
            return r2
    if kind == "living":
        return (
            f'<rect width="{W}" height="{H}" fill="#EFE6D4"/><rect y="390" width="640" height="90" fill="#C9B18A"/>'
            '<rect x="400" y="70" width="170" height="150" rx="6" fill="#CFE3EE"/><rect x="400" y="70" width="170" height="150" rx="6" fill="none" stroke="#FFFFFF" stroke-width="8"/>'
            '<line x1="485" y1="70" x2="485" y2="220" stroke="#FFFFFF" stroke-width="6"/>'
            '<rect x="20" y="300" width="250" height="70" rx="20" fill="#3E4A57"/><rect x="30" y="260" width="230" height="60" rx="18" fill="#4D5B6A"/>'
            '<rect x="40" y="368" width="8" height="24" fill="#2A2620"/><rect x="242" y="368" width="8" height="24" fill="#2A2620"/>'
            '<rect x="590" y="300" width="34" height="90" rx="6" fill="#B8873A"/><ellipse cx="607" cy="280" rx="34" ry="40" fill="#6E8B5A"/>'
            '<rect x="262" y="54" width="110" height="80" rx="4" fill="#D4A437"/><rect x="270" y="62" width="94" height="64" fill="#F3EBD8"/>'
            '<path d="M282,114 L312,84 L332,104 L352,79 L357,114 Z" fill="#B8873A"/>'
        )
    if kind == "office":
        return (
            f'<rect width="{W}" height="{H}" fill="#E7E3DA"/><rect y="400" width="640" height="80" fill="#B9AE9C"/>'
            '<rect x="40" y="60" width="560" height="200" fill="#CFE0E8"/>'
            + "".join(f'<line x1="{x}" y1="60" x2="{x}" y2="260" stroke="#FFFFFF" stroke-width="6"/>' for x in (180, 320, 460))
            + '<rect x="40" y="60" width="560" height="200" fill="none" stroke="#FFFFFF" stroke-width="8"/>'
            '<path d="M60,260 L120,170 L200,230 L280,140 L360,210 L440,150 L520,220 L580,180 L580,260 Z" fill="#AFC6D2"/>'
            '<ellipse cx="600" cy="330" rx="30" ry="46" fill="#6E8B5A"/><rect x="588" y="360" width="24" height="44" fill="#3A3F4A"/>'
        )
    if kind == "class":
        return (
            f'<rect width="{W}" height="{H}" fill="#EDE6D6"/><rect y="400" width="640" height="80" fill="#BFA67E"/>'
            '<rect x="250" y="70" width="350" height="190" rx="8" fill="#2F3B35"/><rect x="250" y="70" width="350" height="190" rx="8" fill="none" stroke="#B8873A" stroke-width="10"/>'
            '<text x="425" y="185" text-anchor="middle" font-family="Noto Naskh Arabic" font-size="64" fill="#F3EBD8">أ ب ت</text>'
            '<rect x="40" y="90" width="120" height="16" fill="#B8873A"/><rect x="48" y="60" width="18" height="30" fill="#7B2D3B"/><rect x="70" y="56" width="16" height="34" fill="#2E5E8C"/><rect x="90" y="64" width="20" height="26" fill="#D4A437"/>'
        )
    if kind == "clinic":
        return (
            f'<rect width="{W}" height="{H}" fill="#E6EEF0"/><rect y="400" width="640" height="80" fill="#BFCBCF"/>'
            '<rect x="420" y="80" width="150" height="110" rx="6" fill="#FFFFFF"/><rect x="480" y="100" width="30" height="70" fill="#D94C4C"/><rect x="460" y="120" width="70" height="30" fill="#D94C4C"/>'
            '<rect x="40" y="300" width="200" height="100" rx="10" fill="#9FC3D8"/>'
        )
    if kind == "site":
        return (
            f'<rect width="{W}" height="{H}" fill="#DCE8EE"/><rect y="400" width="640" height="80" fill="#BFA67E"/>'
            '<rect x="380" y="90" width="160" height="310" fill="#C9C2B4"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="34" height="34" fill="#9FB7C4"/>' for x in (395, 445, 495) for y in (110, 170, 230, 290))
            + '<line x1="120" y1="40" x2="120" y2="400" stroke="#E0AE1E" stroke-width="12"/><line x1="60" y1="60" x2="340" y2="60" stroke="#E0AE1E" stroke-width="12"/>'
            '<line x1="72" y1="60" x2="72" y2="120" stroke="#555" stroke-width="3"/><rect x="62" y="120" width="20" height="16" rx="3" fill="#777"/>'
        )
    if kind == "street":
        return (
            f'<rect width="{W}" height="{H}" fill="#F2E6CF"/><rect y="400" width="640" height="80" fill="#CDBB9A"/>'
            '<rect x="30" y="140" width="150" height="260" fill="#E3D2B0"/><rect x="200" y="90" width="120" height="310" fill="#D8C29A"/><rect x="470" y="160" width="150" height="240" fill="#E3D2B0"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="26" height="36" rx="13" fill="#B8873A"/>' for x in (60, 120, 230, 280, 500, 560) for y in (200, 280))
            + '<ellipse cx="400" cy="330" rx="40" ry="70" fill="#7FA36B"/><rect x="394" y="360" width="12" height="44" fill="#6B4E32"/>'
        )
    raise ValueError(kind)


def defs() -> str:
    return (
        '<defs><pattern id="check" width="10" height="10" patternUnits="userSpaceOnUse">'
        '<rect width="10" height="10" fill="#FFFFFF"/><path d="M0,0 L10,10 M10,0 L0,10" stroke="#C8323C" stroke-width="2.2"/></pattern>'
        + __import__("people2").defs() + '</defs>'
    )


def _spread(inner: str) -> str:
    """Two people, one of them speaking with an open hand: stand them far enough apart for the hand to be seen."""
    import re
    marks = list(re.finditer(r"<!--P (\S+) (\S+) (\w+) (-?1)--><g transform=\"translate\(([-\d.]+),", inner))
    if len(marks) == 2 and sum(m[3] in ("talk", "point") for m in marks) == 1:
        a, b = sorted(marks, key=lambda m: float(m[1]))
        xa, xb, sa, sb = float(a[1]), float(b[1]), float(a[2]), float(b[2])
        speaker = a if a[3] in ("talk", "point") else b
        gap = 200 * float(speaker[2]) + 98 * (sb if speaker is a else sa)
        if int(speaker[4]) == (1 if speaker is a else -1) and 0 < gap - (xb - xa) < 170:
            mid = min(max((xa + xb) / 2, 104 * sa + gap / 2), 640 - 104 * sb - gap / 2)
            for m, x in sorted(((a, mid - gap / 2), (b, mid + gap / 2)), key=lambda q: -q[0].start()):
                inner = inner[:m.start(5)] + f"{x:.1f}" + inner[m.end(5):]
    return re.sub(r"<!--P [^>]*-->", "", inner)


def svg(body: str) -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs()}{_spread(body)}</svg>'


def _bubble(x: float, y: float, text: str, w: float = 170, tail: int = -1) -> str:
    """Speech bubble with Arabic text; tail points down-left (-1) or down-right (1)."""
    tx = x + (30 if tail < 0 else w - 30)
    return (
        f'<g><rect x="{x}" y="{y}" width="{w}" height="62" rx="20" fill="#FFFFFF" stroke="{GOLD}" stroke-width="3"/>'
        f'<path d="M{tx-10},{y+60} L{tx + tail*-6},{y+84} L{tx+10},{y+60} Z" fill="#FFFFFF" stroke="{GOLD}" stroke-width="3"/>'
        f'<rect x="{tx-12}" y="{y+52}" width="24" height="9" fill="#FFFFFF"/>'
        f'<text x="{x+w/2}" y="{y+42}" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="28" fill="#15120D">{text}</text></g>'
    )


def bubble(x, y, text, w=170, tail=-1):
    return pop(_bubble(x, y, text, w, tail), 0.5)


def _label(text: str, x: float = 320, y: float = 452) -> str:
    return (
        f'<rect x="{x-110}" y="{y-34}" width="220" height="48" rx="24" fill="{BLACK}" opacity=".88"/>'
        f'<text x="{x}" y="{y}" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="28" fill="{GOLD2}">{text}</text>'
    )


def label(text, x=320, y=452):
    return pop(_label(text, x, y), 0.2)


# ---------------------------------------------------------------- scene helpers
def _icon_bubble(x: float, y: float, kind: str, tail: int = -1) -> str:
    """Speech bubble with a language-free icon: name (ID card), mood (smile), from (globe), hello (wave)."""
    w = 120
    tx = x + (28 if tail < 0 else w - 28)
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="22" fill="#FFFFFF" stroke="{GOLD}" stroke-width="3"/>',
         f'<path d="M{tx-10},{y+68} L{tx + tail*-6},{y+92} L{tx+10},{y+68} Z" fill="#FFFFFF" stroke="{GOLD}" stroke-width="3"/>',
         f'<rect x="{tx-12}" y="{y+60}" width="24" height="9" fill="#FFFFFF"/>']
    cx, cy = x + 46, y + 35
    if kind == "name":
        g.append(f'<rect x="{cx-26}" y="{cy-17}" width="52" height="34" rx="5" fill="{GOLD}"/><circle cx="{cx-12}" cy="{cy-3}" r="7" fill="{CREAM}"/><rect x="{cx-22}" y="{cy+6}" width="20" height="6" rx="3" fill="{CREAM}"/><rect x="{cx+2}" y="{cy-8}" width="18" height="4" fill="{CREAM}"/><rect x="{cx+2}" y="{cy}" width="14" height="4" fill="{CREAM}"/>')
    elif kind == "mood":
        g.append(f'<circle cx="{cx}" cy="{cy}" r="20" fill="{GOLD2}"/><circle cx="{cx-7}" cy="{cy-5}" r="3" fill="#2A211B"/><circle cx="{cx+7}" cy="{cy-5}" r="3" fill="#2A211B"/><path d="M{cx-9},{cy+5} Q{cx},{cy+14} {cx+9},{cy+5}" stroke="#2A211B" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif kind == "from":
        g.append(f'<circle cx="{cx}" cy="{cy}" r="20" fill="#7FB3D5"/><path d="M{cx-14},{cy-8} Q{cx-4},{cy-16} {cx+2},{cy-6} Q{cx-2},{cy+4} {cx-10},{cy+2} Z M{cx+4},{cy+6} Q{cx+14},{cy} {cx+16},{cy+8} Q{cx+8},{cy+18} {cx+2},{cy+14} Z" fill="#6E9B5A"/>')
    g.append(f'<text x="{x+92}" y="{y+50}" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="40" fill="#15120D">؟</text>')
    return "".join(g)


def icon_bubble(x, y, kind, tail=-1):
    return pop(_icon_bubble(x, y, kind, tail), 0.5)


def _name_tag(name: str, x: float, y: float) -> str:
    return (f'<rect x="{x-62}" y="{y-26}" width="124" height="46" rx="8" fill="#FFFFFF" stroke="{GOLD}" stroke-width="3"/>'
            f'<text x="{x}" y="{y+8}" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="26" fill="#15120D">{name}</text>')


def name_tag(name, x, y):
    return pop(_name_tag(name, x, y), 0.5)


BG = {"teacher": "class", "teacher_f": "class", "doctor_m": "clinic", "doctor_f": "clinic", "engineer": "site", "engineer_f": "site",
      "student_m": "class", "student_f": "class"}


def one(p: str, pose: str = "stand", bg: str | None = None, badge: str | None = None, extra: str = "") -> str:
    return svg(room(bg or BG.get(p, "office")) + person(p, 320, 490, 1.1, pose, 1, badge=badge) + extra)


def bust(p: str, bg: str | None = None, badge: str | None = None, tag: str | None = None, land: str | None = None, pose: str = "stand") -> str:
    back = landmark(land) if land else room(bg or BG.get(p, "living"))
    body = person(p, 320, 560, 1.3, pose, 1, badge=badge) if LOOK == 3 else person(p, 320, 640, 1.55, pose, 1, badge=badge)
    return svg(back + body + (name_tag(tag, 320, 430) if tag else ""))


def two(a: str, b: str, kind: str = "shake", bg: str = "living", icon: str | None = None, badge: str | None = None) -> str:
    """Two people. kind: shake, talk (a speaks to b), point (a points at b: 'you'), near (side by side)."""
    if kind == "shake":
        xa, xb = (137, 503) if LOOK == 3 else (170, 470)
        pose = "handshake" if LOOK == 3 else "shake"
        body = person(a, xa, 490, 1.05, pose, 1, turn=1) + person(b, xb, 490, 1.05, pose, -1, turn=-1)
    elif kind == "talk":
        xa, xb = (162, 478) if LOOK >= 2 else (190, 450)
        body = person(a, xa, 490, 1.05, "talk", 1, turn=1) + person(b, xb, 490, 1.05, "stand", -1, badge=badge, turn=-1)
    elif kind == "point":
        body = person(a, 170, 490, 1.0, "point", 1, turn=1) + person(b, 470, 490, 1.0, "stand", -1, badge=badge, turn=-1)
    elif kind == "near":
        body = person(a, 230, 490, 1.05, "stand", 1, turn=1) + person(b, 410, 490, 1.05, "stand", -1, turn=-1)
    elif kind == "wave":
        xa, xb = (180, 460) if LOOK >= 2 else (190, 450)
        body = person(a, xa, 490, 1.05, "wave", -1, turn=1) + person(b, xb, 490, 1.05, "wave", 1, turn=-1)
    else:
        raise ValueError(kind)
    # the person spoken to: a soft light and ♀/♂ (كَ / كِ) when a is asking or pointing at b
    hint = ""
    if kind in ("talk", "point"):
        bx = (478 if LOOK >= 2 else 450) if kind == "talk" else 470
        hint = glow(bx, 300, 96, 176)
        body += gender(CAST[b]["g"] if isinstance(b, str) else b["g"], bx + 78, 110)
    return svg(room(bg) + hint + body + (icon_bubble(70, 26, icon) if icon else ""))


def this(pointer: str, target: str, third: str | None = None, bg: str = "living", badge: str | None = None) -> str:
    """'this is ...': the speaker stands beside a listener and points to a third person further away."""
    if third and LOOK == 3:      # room for the pointing hand
        return svg(room(bg) + glow(348, 330, 84, 160) + person(third, 348, 500, 0.8, "stand", 1, turn=-1)
                   + person(target, 542, 490, 0.92, "stand", -1, badge=badge, turn=-1) + person(pointer, 102, 490, 0.82, "point", 1, turn=1))
    body = glow(290, 330, 80, 150) if third else glow(510, 300, 92, 170)
    body += person(pointer, 120, 490, 0.95, "point", 1, turn=1)
    if third:
        body += person(third, 290, 500, 0.8, "stand", 1, turn=-1)
    body += person(target, 510, 490, 1.0, "stand", -1, badge=badge, turn=-1)
    return svg(room(bg) + body)


def country(c: str, named: bool = True) -> str:
    """A country. named = it stands for the country's name in an exercise: its flag, never the name in
    letters (owner 2026-12-28: the caption gave the answer away)."""
    if not named:
        return svg(landmark(c))
    pole = f'<rect x="112" y="60" width="12" height="420" rx="6" fill="#6E6258"/><circle cx="118" cy="56" r="13" fill="{GOLD}"/>'
    edge = '<rect x="124" y="74" width="420" height="280" rx="25" fill="none" stroke="#1E1A17" stroke-opacity=".25" stroke-width="3"/>'
    return svg(landmark(c) + pole + '<clipPath id="cf"><rect x="124" y="74" width="420" height="280" rx="25"/></clipPath><g clip-path="url(#cf)">' + flag(c, 124, 74, 420) + '</g>' + edge)


def from_country(p: str, c: str, tag: str | None = None, pose: str = "stand") -> str:
    return bust(p, land=c, tag=tag, pose=pose)
