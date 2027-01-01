"""Other looks for the people in the pictures (owner asked 2026-12-24: «пару других вариантов человечков»).
Full-body figures in three-quarter view, so a handshake is always right hand to right hand:
a person facing right shakes with the near arm, a person facing left with the far arm.
fig(...) draws one person; STYLES holds the looks; scenes() draws the same three scenes in each look."""
from art import pop, glow, room, svg, bubble, _shade, GOLD, SKIN

# look settings: h = height, hr = head radius, face = none | dots | full, line = outline colour or None,
# shade = soft shadow on the body, legs = slim | short
STYLES = {
    "soft": dict(name="Без лиц", h=320, hr=28, face="none", line=None, shade=True, aw=20, sw=64),
    "round": dict(name="Круглые", h=270, hr=46, face="dots", line=None, shade=False, aw=24, sw=72),
    "slim": dict(name="Стройные", h=330, hr=22, face="full", line=None, shade=True, aw=16, sw=58),
    "ink": dict(name="Контур", h=310, hr=32, face="full", line="#2B2420", shade=False, aw=20, sw=64),
}

INK = "#2B2420"


def _ln(st, w=3):
    return f' stroke="{st["line"]}" stroke-width="{w}" stroke-linejoin="round"' if st["line"] else ""


def _arm(st, x0, y0, x1, y1, cx, cy, col, skin, rot=None, begin=0.0):
    """Arm as a thick curved stroke with a hand; rot = rotation values around the shoulder (stays attached)."""
    w = st["aw"]
    d = f"M{x0},{y0} Q{cx},{cy} {x1},{y1}"
    s = ""
    if st["line"]:
        s += f'<path d="{d}" fill="none" stroke="{st["line"]}" stroke-width="{w+6}" stroke-linecap="round"/>'
    s += f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    s += f'<circle cx="{x1}" cy="{y1}" r="{w*0.55:.1f}" fill="{skin}"{_ln(st,2.5)}/>'
    if rot:
        vals = ";".join(f"{a} {x0} {y0}" for a in rot[0])
        s = (f'<g>{s}<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{rot[1]}s" '
             f'begin="{begin}s" repeatCount="indefinite"/></g>')
    return s


def fig(st, p, x, f, pose="stand", t0=0.0, ground=452):
    """p: dict(g m|f, skin, cloth, head ghutra|hijab|hair, hj colour). f = 1 faces right, -1 left.
    pose: stand, shake (right hand forward), wave (right hand up), talk (right hand gestures)."""
    skin, cloth = SKIN[p["skin"]], p["cloth"]
    dark = _shade(cloth, 0.8)
    H, r, sw, aw = st["h"], st["hr"], st["sw"], st["aw"]
    top = ground - H
    hy = top + r                       # head centre
    sy = hy + r + (6 if st["hr"] > 40 else 14)  # shoulder line
    long = p["g"] == "f" or p.get("thobe", True)
    hem = ground - 14 if long else sy + (H - (sy - top)) * 0.5
    o = []
    # far arm first (behind the body). Right arm = near arm when facing right, far arm when facing left.
    near_x, far_x = x + f * sw * 0.18, x + f * sw * 0.32
    arm_y = sy + 8

    def arm_for(which):
        right = (which == "near") == (f == 1)
        ax = near_x if which == "near" else far_x
        col = _shade(cloth, 0.9 if which == "near" else 0.72)
        if right and pose == "shake":
            return _arm(st, ax, arm_y, x + f * 90, sy + 96, ax + f * 30, sy + 104, col, skin, ([0, -f * 3, 0, f * 3, 0], 0.9), 0)
        if right and pose == "wave":
            return _arm(st, ax, arm_y, ax + f * 34, sy - 92, ax + f * 46, sy - 10, col, skin, ([-f * 8, f * 12, -f * 8], 1.1), t0)
        if right and pose == "talk":
            return _arm(st, ax, arm_y, ax + f * 58, sy + 70, ax + f * 40, sy + 100, col, skin, ([0, -f * 12, 0], 1.6), t0)
        return _arm(st, ax, arm_y, ax + f * 8, sy + 150 * H / 360, ax + f * 22, sy + 80, col, skin)

    o.append(arm_for("far"))
    # legs / feet
    if long:
        o.append(f'<ellipse cx="{x - 14 + f*8}" cy="{ground-4}" rx="16" ry="7" fill="{INK if not st["line"] else "#3A302A"}"/>'
                 f'<ellipse cx="{x + 16 + f*8}" cy="{ground-4}" rx="16" ry="7" fill="{INK}"/>')
    else:
        trous = p.get("trousers", "#3B4252")
        o.append(f'<path d="M{x-24},{hem-4} L{x-22},{ground-8} L{x-4},{ground-8} L{x},{hem+20} L{x+4},{ground-8} L{x+24},{ground-8} L{x+24},{hem-4} Z" fill="{trous}"{_ln(st)}/>')
        o.append(f'<ellipse cx="{x - 12 + f*6}" cy="{ground-4}" rx="15" ry="7" fill="{INK}"/><ellipse cx="{x + 14 + f*6}" cy="{ground-4}" rx="15" ry="7" fill="{INK}"/>')
    # body
    hw = sw / 2 + (16 if long else 4)
    body = (f"M{x - sw/2},{sy+10} Q{x},{sy-8} {x + sw/2},{sy+10} "
            f"L{x + hw},{hem} Q{x},{hem+8} {x - hw},{hem} Z")
    o.append(f'<path d="{body}" fill="{cloth}"{_ln(st)}/>')
    if st["shade"]:
        o.append(f'<path d="M{x - f*sw/2},{sy+10} L{x - f*hw},{hem} Q{x - f*hw*0.6},{hem+4} {x - f*sw*0.18},{hem+2} Q{x - f*sw*0.3},{sy+60} {x - f*sw*0.2},{sy+4} Z" fill="{dark}" opacity=".35"/>')
    if p["g"] == "f":
        o.append(f'<path d="M{x + f*4},{sy+6} L{x + f*4},{hem-6}" stroke="{GOLD}" stroke-width="2" opacity=".7"/>')
    elif p.get("thobe", True):
        o.append(f'<path d="M{x + f*6 - 8},{sy+2} L{x + f*6},{sy+30} L{x + f*6 + 8},{sy+2}" fill="none" stroke="{dark}" stroke-width="2.5"/>')
    # head (nods a little while talking)
    h = []
    h.append(f'<rect x="{x - 9 + f*2}" y="{hy + r - 8}" width="18" height="{sy - hy - r + 14}" fill="{_shade(skin,0.9)}"/>')
    hd = p.get("head", "hair")
    fx = x + f * r * 0.12           # face centre, turned a little
    if hd == "hijab":
        hj = p.get("hj", "#2E3A4E")
        h.append(f'<path d="M{x - r*1.25},{sy+22} Q{x - r*1.45},{hy - r*1.2} {x},{hy - r*1.18} Q{x + r*1.45},{hy - r*1.2} {x + r*1.25},{sy+22} Q{x},{sy+34} {x - r*1.25},{sy+22} Z" fill="{hj}"{_ln(st)}/>')
        h.append(f'<ellipse cx="{fx + f*2}" cy="{hy + r*0.1}" rx="{r*0.78}" ry="{r*0.9}" fill="{skin}"{_ln(st,2)}/>')
    elif hd == "ghutra":
        h.append(f'<ellipse cx="{fx}" cy="{hy}" rx="{r*0.9}" ry="{r}" fill="{skin}"{_ln(st,2)}/>')
        g = p.get("gcol", "#FFFFFF")
        h.append(f'<path d="M{x - r*1.15},{sy+16} L{x - r*1.05},{hy - r*0.4} Q{x},{hy - r*1.35} {x + r*1.05},{hy - r*0.4} L{x + r*1.15},{sy+16} L{x + r*0.6},{sy} L{fx + r*0.82},{hy - r*0.1} Q{fx},{hy - r*0.95} {fx - r*0.82},{hy - r*0.1} L{x - r*0.6},{sy} Z" fill="{g}"{_ln(st,2)}/>')
        if p.get("red"):
            h.append(f'<path d="M{x - r*1.05},{hy - r*0.4} Q{x},{hy - r*1.35} {x + r*1.05},{hy - r*0.4}" fill="none" stroke="#C8323C" stroke-width="3" stroke-dasharray="4 4"/>')
        h.append(f'<path d="M{x - r},{hy - r*0.55} Q{x},{hy - r*0.95} {x + r},{hy - r*0.55}" fill="none" stroke="{INK}" stroke-width="{max(4, r*0.16):.0f}" stroke-linecap="round"/>')
    else:
        h.append(f'<ellipse cx="{fx}" cy="{hy}" rx="{r*0.92}" ry="{r}" fill="{skin}"{_ln(st,2)}/>')
        h.append(f'<path d="M{x - r*0.95},{hy - r*0.1} Q{x - r},{hy - r*1.1} {x + f*r*0.1},{hy - r*1.02} Q{x + r},{hy - r*1.05} {x + r*0.95},{hy - r*0.15} Q{x + f*r*0.3},{hy - r*0.7} {x - r*0.95},{hy - r*0.1} Z" fill="{p.get("hair", "#1E1A17")}"/>')
    # face
    if st["face"] != "none":
        ex = r * 0.32
        ey = hy - r * 0.05
        er = max(2.6, r * 0.09)
        blink = (f'<animate attributeName="ry" values="{er};{er};0.6;{er}" keyTimes="0;.92;.96;1" dur="{3.6 + (x % 7)/10:.1f}s" repeatCount="indefinite"/>')
        for k in (-1, 1):
            h.append(f'<ellipse cx="{fx + f*r*0.12 + k*ex}" cy="{ey}" rx="{er}" ry="{er}" fill="{INK}">{blink}</ellipse>')
        if st["face"] == "dots":
            h.append(f'<ellipse cx="{fx + f*r*0.12 - ex - 4}" cy="{ey + r*0.28}" rx="{r*0.13}" ry="{r*0.08}" fill="#E58A8A" opacity=".55"/>'
                     f'<ellipse cx="{fx + f*r*0.12 + ex + 4}" cy="{ey + r*0.28}" rx="{r*0.13}" ry="{r*0.08}" fill="#E58A8A" opacity=".55"/>')
            h.append(f'<path d="M{fx + f*r*0.12 - r*0.14},{hy + r*0.36} Q{fx + f*r*0.12},{hy + r*0.48} {fx + f*r*0.12 + r*0.14},{hy + r*0.36}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')
        else:
            h.append(f'<path d="M{fx + f*r*0.12 - ex - r*0.14},{ey - r*0.22} q{r*0.14},{-r*0.08} {r*0.28},0 M{fx + f*r*0.12 + ex - r*0.14},{ey - r*0.22} q{r*0.14},{-r*0.08} {r*0.28},0" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
            h.append(f'<path d="M{fx + f*r*0.3},{ey + r*0.05} l{f*r*0.1},{r*0.22} l{-f*r*0.1},{r*0.03}" fill="none" stroke="{_shade(skin,0.72)}" stroke-width="2" stroke-linecap="round"/>')
            h.append(f'<path d="M{fx + f*r*0.12 - r*0.2},{hy + r*0.45} Q{fx + f*r*0.12},{hy + r*0.6} {fx + f*r*0.12 + r*0.2},{hy + r*0.45}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>')
        if p.get("beard") and hd != "hijab":
            h.append(f'<path d="M{fx - r*0.75},{hy + r*0.05} Q{fx - r*0.6},{hy + r*1.05} {fx},{hy + r*1.08} Q{fx + r*0.6},{hy + r*1.05} {fx + r*0.75},{hy + r*0.05} Q{fx + r*0.5},{hy + r*0.75} {fx},{hy + r*0.72} Q{fx - r*0.5},{hy + r*0.75} {fx - r*0.75},{hy + r*0.05} Z" fill="#2A211C"/>')
    elif p.get("beard") and hd != "hijab":
        h.append(f'<path d="M{fx - r*0.75},{hy + r*0.1} Q{fx - r*0.55},{hy + r*1.05} {fx},{hy + r*1.08} Q{fx + r*0.55},{hy + r*1.05} {fx + r*0.75},{hy + r*0.1} Q{fx},{hy + r*0.5} {fx - r*0.75},{hy + r*0.1} Z" fill="#2A211C" opacity=".9"/>')
    head = "".join(h)
    if pose in ("talk", "wave", "shake"):
        head = (f'<g>{head}<animateTransform attributeName="transform" type="translate" values="0 0;0 {3 if pose=="talk" else 2};0 0" '
                f'dur="{1.6 if pose=="talk" else 2.2}s" begin="{t0}s" repeatCount="indefinite"/></g>')
    o.append(head)
    o.append(arm_for("near"))
    return "".join(o)


MEN = [dict(g="m", skin="m", cloth="#FFFFFF", head="ghutra", red=True, beard=True),
       dict(g="m", skin="l", cloth="#3D6EA0", head="hair", beard=True, thobe=False, trousers="#2F3A4A")]
WOMEN = [dict(g="f", skin="m", cloth="#5B4A7A", head="hijab", hj="#E6D7BE"),
         dict(g="f", skin="l", cloth="#A5523E", head="hijab", hj="#2E3A4E")]


def scenes(st):
    """1 men greet (handshake), 2 women talk (light on the one spoken to), 3 a man waves goodbye."""
    s1 = svg(room("living") + fig(st, MEN[0], 230, 1, "shake") + fig(st, MEN[1], 410, -1, "shake", 0.3)
             + bubble(70, 26, "السَّلامُ عَلَيْكُمْ", 210))
    s2 = svg(room("office") + glow(450, 300, 90, 170) + fig(st, WOMEN[0], 200, 1, "talk")
             + fig(st, WOMEN[1], 450, -1, "stand", 0.4) + bubble(60, 26, "كَيْفَ حالُكِ؟", 190))
    s3 = svg(room("street") + fig(st, MEN[1], 220, 1, "wave") + fig(st, MEN[0], 440, -1, "wave", 0.5)
             + bubble(60, 26, "مَعَ السَّلامَةِ", 200))
    return [s1, s2, s3]
