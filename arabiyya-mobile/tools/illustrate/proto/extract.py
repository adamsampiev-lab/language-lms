"""Take the exact shapes of the people from the owner's prototype picture (prototype.png) and save them
as SVG paths by part (parts.json): hair, face, beard, eyes, brows, mouth, neck, body, folds, hands.
people3.py draws the people from these paths, so they are the prototype's own people, recolourable."""
import cv2, numpy as np, json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
im = cv2.imread(os.path.join(HERE, 'prototype.png'))
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
K = 4  # work at 4x for smooth outlines


def col(x, y):
    return np.median(lab[y-1:y+2, x-1:x+2].reshape(-1, 3), axis=0)


def mask(rect, pts, tol=9.0, poly=None, keep='all', minarea=30):
    """Pixels in rect close (in Lab) to the colour at any of pts. poly limits the area. keep: all | big."""
    x0, y0, x1, y1 = rect
    sub = lab[y0:y1, x0:x1]
    m = np.zeros(sub.shape[:2], bool)
    for p in pts:
        c = col(*p) if len(p) == 2 else np.array(p, np.float32)
        m |= np.sqrt(((sub - c) ** 2).sum(axis=2)) < tol
    m = m.astype(np.uint8) * 255
    if poly is not None:
        pm = np.zeros_like(m)
        cv2.fillPoly(pm, [np.array([(px - x0, py - y0) for px, py in poly], np.int32)], 255)
        m &= pm
    n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    out = np.zeros_like(m)
    if n > 1:
        if keep == 'big':
            out[lb == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])] = 255
        else:
            for i in range(1, n):
                if st[i, cv2.CC_STAT_AREA] >= minarea:
                    out[lb == i] = 255
    return out


def fill_holes(m):
    ff = cv2.copyMakeBorder(m, 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
    fl = ff.copy()
    cv2.floodFill(fl, np.zeros((ff.shape[0] + 2, ff.shape[1] + 2), np.uint8), (0, 0), 255)
    return m | cv2.bitwise_not(fl)[1:-1, 1:-1]


def path(m, rect, origin, eps=1.7, grow=0):
    """Mask -> smooth closed SVG path(s), in picture pixels relative to origin."""
    x0, y0 = rect[0], rect[1]
    big = cv2.resize(m, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), K * 1.3)
    _, big = cv2.threshold(big, 127 - grow, 255, cv2.THRESH_BINARY)
    cs, _ = cv2.findContours(big, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    d = []
    for c in cs:
        if cv2.contourArea(c) < 40 * K * K / 4:
            continue
        a = cv2.approxPolyDP(c, eps * K / 2, True).reshape(-1, 2).astype(float) / K
        if len(a) < 3:
            continue
        a[:, 0] += x0 - origin[0]
        a[:, 1] += y0 - origin[1]
        n = len(a)
        s = f"M{a[0][0]:.1f},{a[0][1]:.1f}"
        for i in range(n):  # Catmull-Rom -> cubic Bezier
            p0, p1, p2, p3 = a[i - 1], a[i], a[(i + 1) % n], a[(i + 2) % n]
            c1 = p1 + (p2 - p0) / 6
            c2 = p2 - (p3 - p1) / 6
            s += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
        d.append(s + " Z")
    return " ".join(d)


def darker(rect, wide, base_pt, dl=5.0):
    """Fold lines: pixels of the wide mask that are clearly darker than the cloth colour at base_pt."""
    x0, y0, x1, y1 = rect
    L0 = col(*base_pt)[0]
    return ((wide > 0) & (lab[y0:y1, x0:x1, 0] < L0 - dl)).astype(np.uint8) * 255


def poly_mask(rect, poly):
    x0, y0, x1, y1 = rect
    pm = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cv2.fillPoly(pm, [np.array([(px - x0, py - y0) for px, py in poly], np.int32)], 255)
    return pm


def use(name):
    """Switch to another sample picture in this folder."""
    global im, lab
    im = cv2.imread(os.path.join(HERE, name))
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
