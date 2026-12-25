"""The people of the owner's two sample pictures (proto/prototype.png, proto/women.png), traced by hand as clean curves.
Everything is drawn in ONE frame, the talking man of the sample (his pixels), looking right; left = mirrored.
Eyes, neck and collar sit at the same place for every head and body, so any head fits any body without gaps:
  neck (still, under the clothes) -> body with its collar -> head over it (it nods).
Moving arms turn around the centre of a round shoulder that is also part of the torso, so the joint never opens.
Colours come from art.CAST."""
import art
from art import _shade, GOLD

SKIN3 = {"l": "#F9C993", "m": "#F8C68C", "t": "#DDA574", "d": "#AC7850"}
HAIR3 = {"black": "#3A2A28", "brown": "#5A3628", "grey": "#A39C95"}
K = 0.80                    # sample pixels -> picture units
CX, CY = 357, 700           # the collar centre: person(x) stands here
SHAKE = 222                 # from the collar centre to the middle of the joined hands
SH_B, SH_F = (287, 760), (426, 757)      # shoulder centres: back, front

# ---------------------------------------------------------------- heads
FACE = "M331,600 C326,580 336,556 378,556 C410,556 420,566 422,580 C424,592 422,600 422,606 C424,620 423,636 418,650 C411,672 398,687 379,687 C358,687 342,676 334,660 C329,646 330,622 331,600 Z"
EAR = "M340,600 L322,602 C311,608 306,618 307,630 C306,645 318,655 334,652 Z"
NECK = "M329,630 L386,640 L387,712 C380,724 340,724 328,708 Z"
CHIN = "M343,668 C356,682 370,687 386,686 L387,697 C368,697 352,687 343,668 Z"
HAIR = {
    "a": "M329,667 C310,650 290,630 291,597 C292,577 299,564 309,560 C317,536 342,529 361,535 C380,523 409,529 412,551 C425,553 431,567 430,580 C429,591 424,600 420,606 C417,590 409,576 400,570 C388,569 379,576 368,583 C360,588 352,590 346,591 C345,602 341,611 337,616 C338,624 336,629 333,628 C328,627 327,616 318,616 C307,617 304,630 309,640 C313,650 321,653 329,652 Z",
    "b": "M421,606 C430,592 435,575 430,562 C427,553 420,550 415,551 C416,540 405,536 392,541 C375,533 345,528 325,546 C319,551 316,556 314,561 C298,567 291,590 295,605 C298,625 312,648 329,667 L329,652 C312,652 303,635 309,624 C315,614 326,618 331,628 C335,632 338,628 337,618 C343,606 345,595 345,580 C365,584 395,583 408,576 C415,585 418,595 421,606 Z",
    "c": "M424,607 C433,597 438,580 434,570 C432,564 430,560 428,557 C436,549 433,534 420,535 C405,535 390,523 366,523 C342,523 326,535 321,548 C305,552 299,573 302,588 C303,598 306,606 310,614 C314,607 321,607 326,611 C330,614 331,620 330,632 L342,632 C338,614 343,602 347,592 C351,580 352,571 358,568 C372,566 385,572 398,571 C406,570 411,570 415,569 C421,580 422,594 424,607 Z",
    "d": "M421,606 C430,596 433,581 429,570 C422,551 395,538 366,538 C345,538 326,545 318,562 C303,567 299,588 303,602 C305,611 308,618 311,624 C314,616 321,613 326,616 C330,619 331,624 330,634 L342,634 C338,614 346,604 346,581 C360,578 375,578 390,575 C402,573 410,576 413,583 C417,591 419,598 421,606 Z",
    # what shows under a cap or a helmet
    "side": "M303,590 L346,586 C344,600 339,612 342,634 L330,634 C332,616 328,609 320,609 C314,609 311,612 309,616 C305,608 303,600 303,590 Z",
}
BEARD = "M330,604 C328,630 331,652 342,671 C351,688 364,699 381,699 C398,699 411,688 418,673 C423,662 425,650 424,638 C420,653 410,671 389,672 C376,672 364,665 355,656 C343,645 340,630 342,604 Z"
DRAPE = "M300,560 C276,610 240,660 217,722 C202,756 197,780 201,803 C207,832 199,850 200,874 C204,902 220,915 222,1200 L262,1200 L262,760 C280,728 300,716 330,704 L345,600 Z"
DRAPE_F = "M384,680 L413,668 C413,690 411,712 408,730 L384,716 Z"
GHUTRA = ("M289,560 C298,536 328,521 360,521 C393,521 412,535 418,553 L425,569 C437,574 443,585 438,595 C434,604 429,609 424,613 "
          "C424,600 421,589 417,580 C406,585 392,578 378,580 C354,583 338,600 325,622 C316,640 312,660 310,690 C300,700 285,706 268,712 L246,690 C264,650 279,612 283,580 Z")
CAP = "M302,602 C294,556 322,526 366,526 C411,526 436,556 429,597 C394,582 340,584 302,602 Z"


def _line(d, c, w):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def _fill(d, c):
    return f'<path d="{d}" fill="{c}"/>'


def _eyes(pts, rx, ry, t0):
    out = ""
    for x, y in pts:
        blink = (f'<animate attributeName="ry" values="{ry};{ry};0.8;{ry}" keyTimes="0;0.94;0.97;1" dur="4.2s" begin="{t0}s" repeatCount="indefinite"/>'
                 if art.ANIM else "")
        out += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#1F1614">{blink}</ellipse>'
    return out


def _glasses(a, b, r):
    (x1, y1), (x2, y2) = a, b
    return (f'<g fill="none" stroke="#3A2A22" stroke-width="3.6"><circle cx="{x1}" cy="{y1}" r="{r}"/><circle cx="{x2}" cy="{y2}" r="{r}"/>'
            f'<path d="M{x1+r},{y1-1} L{x2-r},{y2-1} M{x1-r},{y1} L{x1-r-14},{y1-3}"/></g>')


def _helmet(cx, brim, hw):
    return (f'<path d="M{cx-hw+8},{brim} C{cx-hw+4},{brim-62} {cx-46},{brim-84} {cx},{brim-84} C{cx+46},{brim-84} {cx+hw-4},{brim-62} {cx+hw-8},{brim} Z" fill="#F2C230"/>'
            + _line(f"M{cx-16},{brim-81} C{cx-19},{brim-50} {cx-19},{brim-25} {cx-18},{brim-6} M{cx+16},{brim-81} C{cx+19},{brim-50} {cx+19},{brim-25} {cx+18},{brim-6}", "#E0AE1E", 4)
            + f'<rect x="{cx-hw}" y="{brim-7}" width="{2*hw}" height="15" rx="7.5" fill="#E0AE1E"/>')


def _man(p, x, t0):
    """(behind the body, head over the body)"""
    skin, hair = SKIN3[p["skin"]], HAIR3.get(p.get("hair", "black"), HAIR3["black"])
    beard = p.get("beard", "none") != "none"
    kind = p.get("head")
    back, h = "", ""
    if kind == "ghutra":
        g = "url(#check2)" if p.get("ghutra") == "red" else "#FBFAF8"
        sh = "#8E1F2A" if p.get("ghutra") == "red" else "#8C8794"
        back = (_fill(DRAPE, g) + _fill("M330,640 C322,690 290,706 262,760 L262,1200 L240,1200 L240,770 C256,730 296,700 306,650 Z", sh).replace("/>", ' opacity=".28"/>')
                + _fill(DRAPE_F, g) + _fill(DRAPE_F, sh).replace("/>", ' opacity=".28"/>'))
    if p.get("hair") == "shaved":
        h += _fill("M312,640 C296,575 316,531 366,531 C412,531 430,566 422,610 Z", _shade(skin, 0.97))
    h += _fill(EAR, skin) + _fill(FACE, skin)
    if beard:
        h += _fill(BEARD, "#2B2222" if kind == "ghutra" else hair)
    brow = hair if p.get("hair") != "grey" else "#8B847D"
    h += _line("M358,604 C364,598 372,597 380,600 M400,598 C407,595 414,597 419,601", brow, 5)
    h += _eyes([(373.5, 624), (408.5, 622)], 5.4, 7.6, t0) + _line("M374,658 C382,650 395,650 403,658" if p.get("sad") else "M372,651 C381,661 395,661 404,651", "#8E3A3A", 4.4)
    if kind == "ghutra":
        h += _fill(GHUTRA, g)
        if p.get("ghutra") != "red":
            h += _line("M417,580 C406,585 392,578 378,580 C354,583 338,600 325,622 C316,640 312,660 310,690 M300,586 C294,624 280,660 268,690", "#DAD5DC", 3)
        h += _line("M293,562 C330,552 372,548 413,550", "#211C1C", 14) + _line("M289,574 C330,564 376,560 418,562", "#211C1C", 13) + _line("M294,568 C332,558 374,554 414,556", "#4A4345", 1.6)
    elif kind == "cap":
        h += _fill(HAIR["side"], hair) + _fill(CAP, "#FBF7EE") + _line("M305,590 C342,573 394,571 427,585", "#E2D9C6", 3.6)
    elif kind == "police":
        h += (_fill(HAIR["side"], hair) + '<g transform="translate(364,582)"><path d="M-66,12 C-84,-46 -50,-68 2,-68 C54,-68 86,-46 68,12 Z" fill="#1F2E4A"/>'
              f'<path d="M-66,12 C-30,-2 34,-2 68,12 L74,22 C40,8 -30,8 -66,24 Z" fill="#0B0B0B"/><circle cx="4" cy="-26" r="11" fill="{GOLD}"/></g>')
    elif p.get("helmet"):
        h += _fill(HAIR["side"], hair) + _helmet(366, 588, 76)
    else:
        style = ("d" if p.get("hair") in ("brown", "grey") else "c") if beard else ("a" if int(x) % 2 == 0 and x < 320 else "b")
        if p.get("hair") != "shaved":
            h += _fill(HAIR[style], hair)
    if p.get("glasses"):
        h += _glasses((373.5, 625), (408.5, 624), 14.5)
    return back, h


def _hij(d):
    """Scarf curves are kept in the pixels of women.png; bring them into the common frame."""
    import re
    n = iter(re.split(r"(-?\d+\.?\d*)", d))
    out, i = [], 0
    for t in n:
        if re.fullmatch(r"-?\d+\.?\d*", t or ""):
            v = float(t)
            out.append(f"{(v - 375) * .95 + 357:.1f}" if i % 2 == 0 else f"{(v - 229) * .95 + 690:.1f}")
            i += 1
        else:
            out.append(t)
    return "".join(out)


SCARF = _hij("M366,57 C325,58 293,85 277,125 C264,160 258,200 262,238 C256,246 250,264 246,292 C256,281 272,287 292,299 C320,318 348,332 375,332 C408,332 436,314 451,287 C445,266 434,248 428,228 C432,205 441,175 440,140 C438,95 410,57 366,57 Z")
SCARF_LOW = _hij("M264,287 C272,289 282,295 292,301 C320,320 348,335 375,335 C408,335 434,318 449,292")
SCARF_IN = _hij("M325,172 C321,128 345,84 388,84 C424,84 436,122 431,165 C427,205 408,237 378,237 C348,237 328,212 325,172 Z")
SCARF_FACE = _hij("M388,105 C355,105 327,135 327,168 C327,205 352,229 378,229 C408,229 428,195 428,160 C428,125 415,105 388,105 Z")
SCARF_FOLDS = [_hij(d) for d in (
    "M297,158 C301,200 322,232 378,236 C345,247 298,226 297,158 Z",
    "M264,248 C295,240 315,272 350,270 C378,269 398,252 410,234 C400,262 378,279 350,279 C312,279 290,250 264,248 Z",
    "M427,230 C425,264 405,303 345,303 C395,318 432,276 427,230 Z")]


def _woman(p, t0):
    skin, hj = SKIN3[p["skin"]], p.get("hijab", "#7B2D3B")
    dk = _shade(hj, 0.84 if sum(int(hj[i:i + 2], 16) for i in (1, 3, 5)) > 240 else 0.7)
    h = _fill(SCARF, hj) + _fill(SCARF_IN, dk) + "".join(_fill(d, dk) for d in SCARF_FOLDS) + _fill(SCARF_FACE, skin)
    h += _line(_hij("M355,142 C362,135 371,134 379,137 M405,136 C411,132 418,134 423,139"), "#2A1F1D", 4.4)
    h += _eyes([(353.2, 625), (393.1, 624)], 5.6, 7.8, t0) + _line(_hij("M373,202 C381,193 394,193 402,202" if p.get("sad") else "M371,194 C380,204 395,204 404,194"), "#8E3A3A", 4.2)
    if p.get("helmet"):
        h += _helmet(346, 590, 90)
    if p.get("glasses"):
        h += _glasses((353.2, 626), (393.1, 625), 16)
    return "", h


# ---------------------------------------------------------------- bodies
TOP = "M320,700 C322,694 325,689 328,685 C338,701 350,704 362,704 C374,704 383,700 387,692 C390,697 391,700 391,704 "      # the collar's upper edge
F_DOWN = "C412,711 432,718 446,729 C462,743 468,775 473,812 C480,860 486,910 494,1000 L505,1200 "                          # front arm hangs
F_NONE = "C410,710 428,716 440,723.5 C456,732 463,745 463,757 C463,775 452,790 445,800 L445,1200 "                          # front arm is a separate piece
B_DOWN = "L212,1200 C218,1040 222,930 230,825 C234,785 238,752 261,732 C276,720 298,709 320,700 Z"
B_NONE = "L268,1200 L268,810 C254,795 249,775 250,757 C252,738 264,727 276,721 C290,714 305,706 320,700 Z"
COLLAR = "M320,700 C326,714 345,723 363,723 C378,723 389,715 391,704"
ARM_TALK = "M430,722 C452,729 461,752 467,770 C472,786 476,796 480,803 L517,763 C519,782 534,803 553,814 L508,868 C492,889 462,897 445,874 C436,850 420,800 410,770 Z"
HAND_TALK = "M518,768 C526,742 548,729 561,717 C567,712 572,718 568,727 C565,734 561,738 557,741 C575,738 592,733 604,731 C612,730 614,734 611,738 C619,738 620,746 616,748 C620,754 615,760 608,766 C590,782 570,788 547,790 L536,806 C526,794 519,782 518,768 Z"
ARM_WAVE = "M292,722 C268,722 252,740 238,751 L248,707 C240,719 206,717 196,698 C184,740 169,780 169,812 C169,838 184,850 205,847 C232,842 254,830 274,815 L318,790 L312,730 Z"
HAND_WAVE = "M208,716 C207,692 206,672 213,654 C217,640 221,629 226,622 C230,617 236,618 238,622 C241,611 250,611 252,616 C256,610 264,612 264,619 C270,617 275,622 273,631 C271,642 268,652 266,663 C272,657 281,655 284,661 C287,666 279,674 273,682 C266,694 256,702 240,716 Z"
ARM_CROSS = "M252,741 C272,722 300,740 318,768 C338,797 358,820 376,830 L494,861 C493,890 485,915 474,936 C430,933 385,926 346,908 C296,884 258,830 243,790 C240,770 243,752 252,741 Z"
ARM_NEAR = "M436,721 C462,732 484,790 509,830 L588,856 C574,874 566,905 573,929 C535,919 500,908 478,896 C462,887 452,874 444,864 L410,780 Z"
HANDS = "M484,862 C510,866 525,852 544,851 C562,852 577,866 586,880 C594,898 591,911 581,916 C575,921 570,927 562,927 C556,935 547,937 540,935 C530,939 522,933 520,928 C510,927 506,921 506,916 C499,914 496,908 498,903 L478,903 Z"


def _spin(inner, angles, pivot, dur, begin):
    if not art.ANIM:
        return f'<g transform="rotate({angles[0]} {pivot[0]} {pivot[1]})">{inner}</g>'
    vals = ";".join(f"{a} {pivot[0]} {pivot[1]}" for a in angles)
    return (f'<g transform="rotate({vals.split(";")[0]})">{inner}<animateTransform attributeName="transform" type="rotate" values="{vals}" dur="{dur}s" begin="{begin}s" '
            f'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/></g>')


def _nod(inner, amp, dur, begin):
    if not art.ANIM or not amp:
        return inner
    return (f'<g>{inner}<animateTransform attributeName="transform" type="translate" values="0 0;0 {amp};0 0" dur="{dur}s" begin="{begin}s" '
            f'calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/></g>')


_clip = [0]


def _sleeve(pts, c, fold, w=58):
    """A bent sleeve: shoulder, elbow, wrist; the fold line marks its lower edge."""
    (x0, y0), (x1, y1), (x2, y2) = pts
    path = f"M{x0},{y0} L{x1},{y1} L{x2},{y2}"
    return _line(path, fold, w + 5) + _line(path, c, w)


# a loose fist or a flat palm, the wrist at (0, 0), the fingers upwards
FIST = "M-17,4 C-24,-10 -24,-30 -14,-38 C-4,-45 14,-44 20,-34 C26,-24 24,-8 17,4 Z"
PALM = "M-15,4 C-21,-12 -20,-30 -17,-44 C-14,-54 -5,-54 -4,-47 C-2,-57 7,-57 8,-47 C11,-54 18,-51 18,-42 C19,-28 19,-12 15,4 Z"


def _hand(d, x, y, a, skin, skd, lines=""):
    return f'<g transform="translate({x},{y}) rotate({a})">{_fill(d, skin)}{_line(lines, skd, 2.4) if lines else ""}</g>'


FIST_L = "M-12,-26 L-2,-26 M-12,-16 L-2,-16"
PALM_L = "M-4,-46 L-4,-28 M8,-46 L7,-28"


def _bent(pose, p, c, fold, skin, skd, t0, bare=""):
    """(sleeves over the body, hands over the head and the scarf) for the poses with bent arms. The shoulder stays round.
    bare: the arm without a sleeve ("B" or "F"), for a pilgrim."""
    B = lambda pts, w=58: _sleeve(pts, skin, skd, 46) if bare == "B" else _sleeve(pts, c, fold, w)
    F = lambda pts, w=58: _sleeve(pts, skin, skd, 46) if bare == "F" else _sleeve(pts, c, fold, w)
    sb, sf = SH_B, (SH_F[0] + 6, SH_F[1] + 4)
    turn = lambda sleeve, hand, amp, at, dur=2.4: tuple(_spin(q, (0, amp, 0), at, dur, t0) for q in (sleeve, hand))
    if pose == "grip":             # a fist round a pole (umbrella) at (470, 740)
        return F([sf, (506, 852), (474, 762)], 54), _hand(FIST, 471, 754, -8, skin, skd, FIST_L)
    if pose in ("hold", "carry"):  # "carry": the scene lays its own book, paper or box into the hands
        low = 18 if p["g"] == "f" else 0
        book = (f'<g transform="translate(0,{low - 30})"><path d="M296,764 Q328,752 357,766 Q386,752 418,764 L422,842 Q386,830 357,844 Q328,830 292,842 Z" fill="{p.get("book", "#2E5E8C")}"/>'
                '<path d="M303,760 Q330,750 357,763 L357,834 Q330,822 300,832 Z M411,760 Q384,750 357,763 L357,834 Q384,822 414,832 Z" fill="#FFFDF6"/>'
                + _line("M357,763 L357,834", "#D8CFB8", 3) + _line("M314,776 L346,778 M313,790 L346,792 M312,804 L346,806 M368,778 L400,776 M368,792 L401,790 M368,806 L402,804", "#CFC6B4", 3) + "</g>")
        if pose == "carry":
            book = ""
        y = 822 + low
        return (B([sb, (246, y + 38), (290, y)]) + F([sf, (470, y + 38), (426, y)]),
                book + _hand(FIST, 288, y, 24, skin, skd, FIST_L) + _hand(FIST, 429, y, -24, skin, skd, FIST_L))
    if pose == "pray":             # standing in prayer: the right hand over the left, on the chest
        return (F([sf, (470, 852), (392, 816)]) + _hand(PALM, 398, 816, -76, skin, skd) + B([sb, (246, 852), (322, 812)]),
                _hand(PALM, 318, 812, 80, skin, skd, PALM_L))
    if pose == "self":
        return turn(F([sf, (474, 856), (400, 812)]), _hand(PALM, 405, 815, -66, skin, skd, PALM_L), 1.6, SH_F)
    if pose == "belly":            # a hand on a sore stomach
        return turn(F([sf, (486, 890), (404, 906)]), _hand(PALM, 408, 908, -74, skin, skd, PALM_L), 1.4, SH_F)
    if pose == "drink":
        cup = (f'<g transform="translate(424,664) rotate(-24)"><path d="M-19,-34 L19,-34 L15,24 L-15,24 Z" fill="#FFFFFF" stroke="#C9D3DB" stroke-width="2"/>'
               f'<path d="M-16.5,-20 L16.5,-20 L13,20 L-13,20 Z" fill="{p.get("cup", "#CFE3EE")}"/></g>')
        if p.get("in_hand") == "tissue":
            cup = _fill("M398,640 L440,632 L452,676 L430,690 L404,682 Z", "#FFFFFF") + _line("M398,640 L440,632 L452,676 L430,690 L404,682 Z M412,650 L424,676", "#D8D6D0", 2.4)
        elif p.get("in_hand") == "lolly":
            cup = _line("M440,690 L424,664", "#F3EBD8", 6) + '<circle cx="418" cy="656" r="17" fill="#C8323C"/>' + _line("M410,656 A8,8 0 1 1 420,663", "#F2A0A6", 3)
        return turn(F([sf, (500, 836), (462, 704)], 54), cup + _hand(FIST, 456, 696, -38, skin, skd, FIST_L), 3, SH_F, 2.6)
    if pose == "cheek":
        return turn(F([sf, (498, 836), (452, 706)], 54), _hand(PALM, 446, 694, -26, skin, skd, PALM_L), 1.5, SH_F)
    if pose == "head":
        return turn(F([sf, (518, 772), (462, 630)], 54), _hand(PALM, 452, 616, -44, skin, skd, PALM_L), 1.5, SH_F)
    if pose == "phone":
        return (B([sb, (212, 830), (272, 688)], 54), '<rect x="-13" y="-34" width="26" height="66" rx="6" fill="#2A2620" transform="translate(300,634) rotate(12)"/>'
                + _hand(FIST, 280, 676, 22, skin, skd, FIST_L))
    sleeve, hand = B([sb, (212, 826), (262, 686)], 54), _hand(PALM, 268, 672, 18, skin, skd, PALM_L)
    if pose == "ear":
        return turn(sleeve, hand, 1.5, SH_B)
    return sleeve + F([sf, (506, 826), (462, 686)], 54), hand + _hand(PALM, 456, 672, -18, skin, skd, PALM_L)      # "ears": both hands over the ears


def _ihram(torso, skin, skd, look, no_arm):
    """The pilgrim's two white cloths: the left shoulder is covered, the person's right shoulder is bare."""
    _clip[0] += 1
    i = f"wrap{_clip[0]}"
    white, line = "#FBF9F6", "#D8D3DA"
    wrap = "M392,690 L520,690 L520,1200 L200,1200 L200,872 C262,846 322,792 392,690 Z"
    folds = "M404,712 C346,800 286,852 214,884 M424,730 C372,816 306,872 232,908 M440,770 C404,836 350,884 290,918"
    if look < 0:                   # seen from the other side the right shoulder is the near one
        flip = f'transform="translate({2 * CX},0) scale(-1,1)"'
    else:
        flip = ""
    body = (_fill(torso, skin) + ("" if no_arm else _line("M299,770 C300,790 300,810 298,826", skd, 3.4)) + f'<clipPath id="{i}"><path d="{torso}"/></clipPath><g clip-path="url(#{i})"><g {flip}>'
            + _fill(wrap, white) + _line(folds, line, 3.4) + "</g></g>")
    return body, "", ""


def person(p, x, base, s=1.0, pose="stand", face=1, badge=None, turn=0):
    if isinstance(p, str):
        p = art.CAST[p]
    woman, top = p["g"] == "f", p["top"]
    look = turn or face or 1
    skin = SKIN3[p["skin"]]
    skd = _shade(skin, 0.86)
    coat = top == "coat"
    white = coat or p["cloth"].upper() in ("#FFFFFF", "#FAFAF7")
    c = "#F7F4F2" if white else p["cloth"]
    fold = "#D8D3DA" if white else _shade(c, 0.82)
    deep = "#BDB7C2" if white else _shade(c, 0.62)
    if top == "ihram":
        c, fold, deep = "#FBF9F6", "#D8D3DA", "#BDB7C2"
    t0 = art._t(x)
    k = K * s
    pair = pose == "handshake"
    if pair:                       # the two stand so that the hands meet in the middle of the picture
        look = face
        x = 320 - face * SHAKE * k
        t0 = 0
    cy = base - (212 if pair else 162) * s

    talk, wave = pose in ("talk", "point"), pose == "wave"
    cross, near = pair and face == 1, pair and face == -1
    front_wave = wave and face == look
    # one hand forward (to give, wash, put): "shake" of a person alone; raised or folded arms: see _bent
    reach = pose == "shake"
    bent = {"self": "F", "belly": "F", "drink": "F", "cheek": "F", "head": "F", "ear": "B", "phone": "B", "hold": "FB", "carry": "FB", "grip": "F", "pray": "FB", "ears": "FB"}.get(pose, "")
    arm_front = talk or near or front_wave or reach or "F" in bent
    arm_back = (wave and not front_wave) or "B" in bent
    ihram = top == "ihram"
    torso = TOP + (F_NONE if arm_front else F_DOWN) + (B_NONE if arm_back else B_DOWN)

    # --- folds of the torso and the sleeves that hang
    d = ""
    if arm_back and not bent:
        d += _fill("M268,814 C284,806 296,792 301,776 C301,860 294,980 290,1200 L268,1200 Z", fold) + _line("M276,722 C300,733 309,772 292,800 C287,808 280,812 274,815", fold, 3.4)
    elif not bent:
        if not cross:
            d += _line("M263,733 C286,735 299,766 299,802", fold, 3.4) + _fill("M297.5,798 C299,860 293,960 284,1200 L306,1200 C303,1040 301,900 300.7,798 Z", fold)
    if bent:
        if not arm_back:
            d += _line("M263,733 C286,735 299,766 299,802", fold, 3.4) + _fill("M297.5,798 C299,860 293,960 284,1200 L306,1200 C303,1040 301,900 300.7,798 Z", fold)
    elif arm_front:
        d += _fill("M441,765 C446,785 446,790 445,810 L445,1200 L436,1200 C440,1000 441,860 441,765 Z", fold)
    else:
        d += _fill("M441,768 C446,860 456,960 468,1200 L444,1200 C442,1040 441,900 441,768 Z", fold)

    # --- the front of the clothes
    over_neck = ""
    jacket = top in ("jacket", "coat") and not woman
    if woman:
        d += _line(SCARF_LOW, fold, 9).replace('round" stroke-linejoin', 'butt" stroke-linejoin') + _line("M352,790 L352,884 M373,790 L373,884", fold, 4)
        if pose == "stand" or near:
            d += _line("M359,790 L359,1200 M366,790 L366,1200", GOLD, 2.6) if top != "vest" and not coat else ""
    elif jacket:
        tee = p["cloth"] if coat else p.get("inner", "#FFFFFF")
        d += _fill("M330,700 L392,700 C399,750 397,805 393,860 L393,1200 L377,1200 L376,901 C374,845 349,790 330,700 Z", tee)
        # the neck ends in a round neckline; the lapels lie over its sides
        d += _fill("M329,660 L387,660 L389,706 C380,723 346,724 331,704 Z", skin) + _fill(CHIN, skd)
        over_neck = (_fill("M325,688 C318,697 312,703 306,707 L304,740 L318,764 L376,901 C372,845 350,780 335,694 Z", c)
                     + _fill("M388,697 C392,704 402,709 412,713 L424,740 L421,764 L392,862 C397,800 397,750 388,697 Z", c)
                     + _line("M317,704 L312,735 L329,744 L317,756 C336,795 355,830 372,862 M405,711 L423,735 L410,743 L424,755 C416,795 406,830 395,862", fold, 3.2))
    else:
        d += _line("M366,724 C374,770 376,830 376,875 C380,880 390,880 394,875 C394,820 392,765 382,721", fold, 3.2)
        d += _line(COLLAR, fold, 3.2) + _line("M376,703 L377,720", fold, 2.6)
        if near or cross:
            pass
    if top == "vest":
        v = "#E98A2B"
        d += (_fill("M309,704 L278,719 C294,734 301,768 301,802 C301,900 298,1040 294,1200 L364,1200 L364,850 C352,800 330,752 309,704 Z", v)
              + _fill("M396,706 L434,720 C440,735 442,760 442,790 L444,1200 L385,1200 L385,850 C392,800 398,750 396,706 Z", v)
              + _fill("M300.5,836 L361,836 L364,852 L300.5,852 Z M386,836 L442.5,836 L442.5,852 L385,852 Z", "#F7E7A6"))
    if p.get("steth"):
        d2 = _line("M318,722 C322,775 342,806 368,812 M400,722 C404,770 396,804 384,812", "#3A3F4A", 5.5) + '<circle cx="376" cy="820" r="12" fill="#8D97A2"/><circle cx="376" cy="820" r="6" fill="#D5DAE0"/>'
    else:
        d2 = ""
    if p.get("bag") and pose not in ("hold", "carry"):
        d2 += _line("M284,718 C330,790 380,880 436,1000", "#4A382E", 12)

    # --- arms that move
    cloth = (c, fold, deep)
    if ihram and ((arm_back and look > 0) or (arm_front and look < 0)):
        c, fold, deep = skin, skd, skin
    arm_under = arm_over = ""
    dur = 1.6
    if talk or reach:
        arm = (_fill(HAND_TALK, skin) + _line("M577,748 L608,738 M579,757 L613,748 M581,766 L607,757", skd, 2.6)
               + _fill("M536,806 L546,789 C551,796 555,806 553,814 Z", deep) + _fill(ARM_TALK, c) + _line("M480,803 C466,814 458,826 455,840", fold, 3.4))
        arm_under = _spin(arm, (0, -5, 0) if talk else (0, 2, 0), SH_F, dur if talk else 2.2, t0)
    elif wave:
        arm = (_fill("M196,698 C206,690 240,694 248,707 C240,720 206,718 196,698 Z", deep) + _fill(HAND_WAVE, skin)
               + _line("M238,625 L230,650 M251,619 L241,650 M263,621 L253,652", skd, 2.6) + _fill(ARM_WAVE, c) + _line("M238,751 C237,778 231,798 224,812", fold, 3.4))
        arm = _spin(arm, (-31, -24, -31) if woman else (-6, 6, -6), SH_B, 1.2, t0)      # wider beside a scarf
        arm_under = arm if not front_wave else f'<g transform="translate(713,0) scale(-1,1)">{arm}</g>'
    elif cross:
        arm = (_fill(HANDS, skin) + _line("M527,858 C515,868 512,881 519,884 C528,887 535,876 546,870 C560,878 575,892 584,905", skd, 3)
               + _line("M553,896 C562,903 570,910 574,916 M540,908 C548,914 556,920 560,925 M501,908 C506,903 513,905 514,911 C520,906 528,909 528,917 C534,913 542,918 540,927", skd, 2.6)
               + _fill(ARM_CROSS, c) + _fill("M243,790 C262,838 292,876 342,896 C384,911 436,918 480,922 L474,936 C430,933 385,926 346,908 C296,884 258,830 243,790 Z", fold)
               + _line("M279,731 C310,742 335,793 376,830 L452,850 M376,830 C362,832 351,840 346,851", fold, 3.4))
        arm_over = _spin(arm, (0, 1.3, 0), SH_B, 1.3, 0)
    elif near:
        arm = (_fill("M588,856 C574,874 566,905 573,929 C584,922 596,880 588,856 Z", deep) + _fill(ARM_NEAR, c) + _line("M509,830 C496,832 486,840 480,850", fold, 3.4))
        arm_under = _spin(arm, (0, 1.9, 0), SH_F, 1.3, 0)

    amp = {"talk": 4, "point": 4, "handshake": 2.5, "wave": 2.5}.get(pose, 0)
    if pose in ("cheek", "head", "ear", "ears", "belly"):
        p = dict(p, sad=True)
    back, head = _woman(p, t0) if woman else _man(p, x, t0)
    head = _nod(head, amp, 1.6 if talk else 2.6, t0)
    neck = "" if woman else _fill(NECK, skin) + _fill(CHIN, skd)
    arm_top = ""
    c, fold, deep = cloth
    if bent:
        arm_over, arm_top = _bent(pose, p, c, fold, skin, skd, t0, ("B" if look > 0 else "F") if ihram else "")
    if ihram:
        torso_fill, d, over_neck = _ihram(torso, skin, skd, look, bool(bent) or arm_back)
    else:
        torso_fill = _fill(torso, c)
    if p.get("wide"):              # broad or thin people: the body is stretched, the head stays
        w = 1 + p["wide"] / 120
        wide = lambda q: f'<g transform="translate({CX},0) scale({w:.3f},1) translate({-CX},0)">{q}</g>' if q else ""
        back, neck, arm_under, torso_fill, d, over_neck, d2, arm_over = back, wide(neck), wide(arm_under), wide(torso_fill), wide(d), wide(over_neck), wide(d2), wide(arm_over)
    g = back + neck + arm_under + torso_fill + d + over_neck + d2 + arm_over + head + arm_top
    if look < 0:
        g = f'<g transform="translate({2 * CX},0) scale(-1,1)">{g}</g>'
    if badge:
        g += f'<g transform="translate({CX + 54},{CY + 82}) scale(.56)">{art.flag(badge, 0, 0, 80)}</g>'
    if not pair and base <= 465 and not p.get("long"):   # someone behind a table, on a sofa, on a horse: the body ends at `base`
        _clip[0] += 1
        g = (f'<clipPath id="cut{_clip[0]}"><rect x="-200" y="0" width="1200" height="{CY + 162 / K:.0f}"/></clipPath><g clip-path="url(#cut{_clip[0]})">{g}</g>')
    return f'<!--P {x:.1f} {s:.3f} {pose} {look}--><g transform="translate({x:.1f},{cy:.1f}) scale({k:.3f}) translate({-CX},{-CY})">{g}</g>'
