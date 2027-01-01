"""Hair and head-wear variants for art.person() (owner 2026-12-24: likes the people, not their hair and
head-wear). art.HEADS picks the look: "a" = first version, "b" = neat, "c" = fuller.
Each function returns (behind_face, over_face) SVG for a head centred at (0, hy); t = turn (-1, 0, 1)."""

INK = "#151515"


def _sh(c, k):
    c = c.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(v * k))) for v in (r, g, b))


def men_hair(v, hc, hy, t):
    """Short hair hugging the head; b = side part, c = fuller wavy top with shorter sides."""
    s = t * 3
    if v == "b":
        d = (f"M{-36+s},{hy-2} L{-38+s},{hy-18} C{-42+s},{hy-52} {-22+s},{hy-62} {0+s},{hy-60} C{20+s},{hy-64} {44+s},{hy-52} {38+s},{hy-18} "
             f"L{36+s},{hy-2} L{32+s},{hy-4} L{31+s},{hy-20} C{24+s},{hy-34} {10+s},{hy-34} {-2+s},{hy-36} C{-14+s},{hy-38} {-26+s},{hy-30} {-31+s},{hy-20} L{-32+s},{hy-4} Z")
        part = f'<path d="M{-14+s},{hy-54} Q{-12+s},{hy-42} {-4+s},{hy-31}" stroke="{_sh(hc,1.6)}" stroke-width="2.5" fill="none" stroke-linecap="round" opacity=".7"/>'
        shine = f'<path d="M{8+s},{hy-52} Q{22+s},{hy-50} {28+s},{hy-40}" stroke="{_sh(hc,1.9)}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".45"/>'
        return "", f'<path d="{d}" fill="{hc}"/>{part}{shine}'
    # c: short sides, volume and a wave on top
    sides = (f'<path d="M{-36+s},{hy-4} L{-38+s},{hy-24} C{-38+s},{hy-38} {-30+s},{hy-46} {-18+s},{hy-48} L{18+s},{hy-48} C{30+s},{hy-46} {38+s},{hy-38} {38+s},{hy-24} '
             f'L{36+s},{hy-4} L{32+s},{hy-6} L{31+s},{hy-24} L{-31+s},{hy-24} L{-32+s},{hy-6} Z" fill="{hc}"/>')
    top = (f'<path d="M{-33+s},{hy-20} C{-38+s},{hy-56} {-14+s},{hy-70} {8+s},{hy-66} C{20+s},{hy-74} {44+s},{hy-58} {35+s},{hy-22} '
           f'C{30+s},{hy-34} {20+s},{hy-36} {12+s},{hy-32} C{6+s},{hy-40} {-6+s},{hy-42} {-12+s},{hy-34} C{-20+s},{hy-38} {-28+s},{hy-32} {-33+s},{hy-20} Z" fill="{hc}"/>')
    wave = f'<path d="M{-10+s},{hy-58} Q{2+s},{hy-66} {14+s},{hy-58} T{34+s},{hy-46}" stroke="{_sh(hc,1.9)}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".45"/>'
    return "", sides + top + wave


def ghutra(v, red, hy, t, skin):
    """Ghutra with agal. b = cloth framing the face with a peak over the forehead, agal as a ring on the
    crown, ends falling to the chest; c = the same with one end thrown back and the agal's tassel."""
    s = t * 5
    pat = (lambda d: f'<path d="{d}" fill="url(#check)"/>') if red else (lambda d: "")
    col = "#FFFFFF"
    fold = "#DCD8D0"
    back = (f"M{-46+s},{hy-8} C{-50+s},{hy-62} {-24+s},{hy-76} {s},{hy-76} C{24+s},{hy-76} {50+s},{hy-62} {46+s},{hy-8} "
            f"L{58},-200 L{30},-186 L{34+s},{hy+18} L{-34+s},{hy+18} L{-30},-186 L{-58},-200 Z")
    if v == "c":  # right end thrown back over the shoulder: shorter on that side
        back = (f"M{-46+s},{hy-8} C{-50+s},{hy-62} {-24+s},{hy-76} {s},{hy-76} C{24+s},{hy-76} {50+s},{hy-62} {46+s},{hy-8} "
                f"L{52},{-214} L{34+s},{hy+18} L{-34+s},{hy+18} L{-30},-186 L{-58},-200 Z")
    behind = f'<path d="{back}" fill="{col}"/>' + pat(back)
    behind += f'<path d="M{-40+s},{hy+10} L{-48},-196 M{40+s},{hy+10} L{48},-200" stroke="{fold}" stroke-width="3" fill="none"/>'
    # cloth over the forehead, with the peak in the middle
    cx = s + t * 6
    brow = (f"M{-37+s},{hy-8} Q{-22+cx},{hy-34} {cx},{hy-18} Q{22+cx},{hy-34} {37+s},{hy-8} "
            f"L{38+s},{hy-62} L{-38+s},{hy-62} Z")
    over = f'<path d="{brow}" fill="{col}"/>' + pat(brow)
    over += f'<path d="M{-37+s},{hy-8} Q{-22+cx},{hy-34} {cx},{hy-18} Q{22+cx},{hy-34} {37+s},{hy-8}" stroke="{fold}" stroke-width="3" fill="none"/>'
    # agal: two black cords around the crown (front arcs thick, back arcs thin)
    w = 8 if v == "c" else 6
    for dy in ((0, 8) if v == "b" else (2,)):
        y = hy - 50 + dy
        over += (f'<path d="M{-38+s},{y} Q{s},{y-14} {38+s},{y}" stroke="{INK}" stroke-width="{w-2}" fill="none" stroke-linecap="round" opacity=".85"/>'
                 f'<path d="M{-39+s},{y} Q{s},{y+12} {39+s},{y}" stroke="{INK}" stroke-width="{w}" fill="none" stroke-linecap="round"/>')
    return behind, over


def hijab(v, hj, hy, t):
    """b = fitted around the face with a light under-scarf band and a wrap under the chin;
    c = fuller: volume at the back, a pinned side drape falling over the shoulder."""
    s = t * 5
    dark = _sh(hj, 0.82)
    if v == "b":
        back = (f'<path d="M-60,-192 Q-66,{hy-38} {-38+s},{hy-58} Q{s},{hy-74} {38+s},{hy-58} Q66,{hy-38} 60,-192 '
                f'Q30,-166 0,-164 Q-30,-166 -60,-192 Z" fill="{hj}"/>')
        band = (f'<path d="M{-31+s},{hy-12} Q{-28+s},{hy-38} {s+t*3},{hy-40} Q{28+s},{hy-38} {31+s},{hy-12} '
                f'Q{24+s},{hy-26} {s+t*3},{hy-28} Q{-24+s},{hy-26} {-31+s},{hy-12} Z" fill="#F3EBD8"/>')
        frame = (f'<path d="M{-40+s},{hy+40} Q{-44+s},{hy-46} {s},{hy-50} Q{44+s},{hy-46} {40+s},{hy+40} '
                 f'L{33+s},{hy+20} Q{36+s},{hy-36} {s},{hy-40} Q{-36+s},{hy-36} {-33+s},{hy+20} Z" fill="{hj}"/>')
        chin = (f'<path d="M{34+s},{hy+18} Q{20+s},{hy+56} {-44},{hy+66} L-56,-194 Q-30,-176 0,-178 Q34,-178 50,-196 Z" fill="{hj}"/>'
                f'<path d="M{30+s},{hy+30} Q{6+s},{hy+58} {-40},{hy+66}" stroke="{dark}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        return back, band + frame + chin
    back = (f'<ellipse cx="{-t*16}" cy="{hy-28}" rx="52" ry="48" fill="{hj}"/>'
            f'<path d="M-62,-190 Q-70,{hy-30} {-40+s},{hy-56} Q{s},{hy-72} {40+s},{hy-56} Q70,{hy-30} 62,-190 '
            f'Q30,-164 0,-162 Q-30,-164 -62,-190 Z" fill="{hj}"/>')
    band = (f'<path d="M{-32+s},{hy-14} Q{-30+s},{hy-40} {s},{hy-42} Q{30+s},{hy-40} {32+s},{hy-14} '
            f'Q{26+s},{hy-34} {s},{hy-35} Q{-26+s},{hy-34} {-32+s},{hy-14} Z" fill="{dark}"/>')
    frame = (f'<path d="M{-42+s},{hy+44} Q{-48+s},{hy-50} {s},{hy-54} Q{48+s},{hy-50} {42+s},{hy+44} '
             f'L{33+s},{hy+20} Q{37+s},{hy-38} {s},{hy-42} Q{-37+s},{hy-38} {-33+s},{hy+20} Z" fill="{hj}"/>')
    side = -1 if t >= 0 else 1  # drape falls on the side away from the look
    drape = (f'<path d="M{side*36+s},{hy-10} Q{side*66},{hy+40} {side*58},-150 L{side*30},-140 Q{side*40},{hy+40} {side*30+s},{hy+20} Z" fill="{hj}"/>'
             f'<path d="M{side*44+s},{hy+10} Q{side*58},{hy+60} {side*48},-148" stroke="{dark}" stroke-width="3" fill="none"/>'
             f'<circle cx="{side*34+s}" cy="{hy+8}" r="4.5" fill="#D4A437"/>')
    chin = (f'<path d="M{34+s},{hy+18} Q{s},{hy+58} {-34+s},{hy+18} L-54,-194 Q0,-170 54,-194 Z" fill="{hj}"/>')
    return back, band + frame + chin + drape


def cap(v, hy, t):
    s = t * 3
    if v == "b":
        return "", (f'<path d="M{-35+s},{hy-20} Q{-34+s},{hy-62} {s},{hy-62} Q{34+s},{hy-62} {35+s},{hy-20} Q{s},{hy-28} {-35+s},{hy-20} Z" fill="#FAF6EC"/>'
                    + "".join(f'<circle cx="{x+s}" cy="{hy-24-abs(x)*0.05}" r="1.6" fill="#CFC6B2"/>' for x in range(-28, 30, 8)))
    return "", (f'<path d="M{-36+s},{hy-20} L{-34+s},{hy-58} Q{s},{hy-66} {34+s},{hy-58} L{36+s},{hy-20} Q{s},{hy-28} {-36+s},{hy-20} Z" fill="#F3EBD8"/>'
                f'<path d="M{-34+s},{hy-34} Q{s},{hy-42} {34+s},{hy-34}" stroke="#D4A437" stroke-width="5" fill="none"/>'
                + "".join(f'<path d="M{x+s},{hy-52} l4,6 l-4,6 l-4,-6 Z" fill="#B8873A"/>' for x in range(-20, 24, 10)))
