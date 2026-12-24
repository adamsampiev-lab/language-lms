"""Which parts of prototype.png make which piece. Run: python3 sprites.py -> parts.json (+ /tmp/sheet.svg)."""
from extract import *
OUT = {}


def add(name, role, m, rect, origin, **kw):
    d = path(m, rect, origin, **kw)
    if d:
        OUT.setdefault(name, []).append([role, d])


def biggest(m):
    n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    return np.where(lb == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]), 255, 0).astype(np.uint8) if n > 1 else m


def below(rect, y):
    m = np.zeros((rect[3] - rect[1], rect[2] - rect[0]), np.uint8)
    m[max(0, y - rect[1]):] = 255
    return m


def joint(name, wide, am, rect, origin):
    """Where the arm turns: the widest spot on the cut between arm and body. A round patch there keeps them joined."""
    edge = cv2.dilate(am, np.ones((5, 5), np.uint8)) & ~am & wide
    dt = cv2.distanceTransform(wide, cv2.DIST_L2, 5)
    dt[edge == 0] = 0
    ys = np.where(edge.max(axis=1) > 0)[0]
    dt[int(ys[0] + (ys[-1] - ys[0]) * 0.45):] = 0   # the shoulder end of the cut
    y, x = np.unravel_index(np.argmax(dt), dt.shape)
    OUT.setdefault(name, []).append(['joint', [float(x + rect[0] - origin[0]), float(y + rect[1] - origin[1]), float(dt[y, x] - 2)]])


def reach(am, n=29):
    return cv2.dilate(am, np.ones((n, n), np.uint8))


def head(name, rect, origin, skin_pts, hair_pts, eye_pt, mouth_pt, shadow_pt, beard_y=None, hair_tol=12, pre=None, neck_y=None):
    hair = mask(rect, hair_pts, hair_tol)
    skin = mask(rect, skin_pts, 9)
    sh = mask(rect, [shadow_pt], 6)
    eyes = mask(rect, [eye_pt], 14, minarea=8)
    mouth = mask(rect, [mouth_pt], 12) & ~below(rect, origin[1] - 22)
    base = biggest(fill_holes(cv2.morphologyEx(hair | skin | eyes | mouth | sh, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))))
    if pre:
        pre(base)
    if neck_y:
        add(name, 'neck', base & below(rect, neck_y - 6), rect, origin, grow=10)
        add(name, 'skin', base & ~below(rect, neck_y), rect, origin, grow=10)
    else:
        add(name, 'skin', base, rect, origin, grow=10)
    add(name, 'skin_dk', sh & base, rect, origin)
    if beard_y:
        add(name, 'beard', hair & base & below(rect, beard_y), rect, origin, grow=8)
        add(name, 'hair', hair & base & ~below(rect, beard_y), rect, origin, grow=8)
    else:
        add(name, 'hair', hair & base, rect, origin, grow=8)
    add(name, 'mouth', mouth & base, rect, origin)
    add(name, 'eye', eyes & base & ~hair, rect, origin)


def body(name, rect, origin, cloth_pt, tol=16, more=(), hand=None, white_pts=None, arm=None, button_pt=None, limit=None, dl=5.0):
    wide = mask(rect, [cloth_pt, *more], tol)
    if limit is not None:
        wide &= poly_mask(rect, limit)
    wide = fill_holes(cv2.morphologyEx(wide, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)))
    n, lb, st, _ = cv2.connectedComponentsWithStats(wide)
    wide = np.where(np.isin(lb, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 1500]), 255, 0).astype(np.uint8)
    fold = darker(rect, wide, cloth_pt, dl)
    hm = mask(hand[0], hand[1], 9) if hand else None
    if arm is not None:   # the moving arm is saved apart from the torso
        am = poly_mask(rect, arm)
        add(name, 'cloth', wide & ~am, rect, origin, grow=10)
        add(name, 'fold', fold & ~am, rect, origin, eps=1.2)
        joint(name + '_arm', wide, am, rect, origin)
        add(name + '_arm', 'cloth', wide & reach(am), rect, origin, grow=14)
        add(name + '_arm', 'fold', fold & am, rect, origin, eps=1.2)
        if hand:
            add(name + '_arm', 'skin', hm, hand[0], origin, grow=6)
            add(name + '_arm', 'skin_dk', darker(hand[0], hm, hand[1][0], 4.0), hand[0], origin, eps=1.0)
    else:
        add(name, 'cloth', wide, rect, origin, grow=10)
        add(name, 'fold', fold, rect, origin, eps=1.2)
        if hand:
            add(name, 'skin', hm, hand[0], origin, grow=6)
            add(name, 'skin_dk', darker(hand[0], hm, hand[1][0], 4.0), hand[0], origin, eps=1.0)
    def ext(m, role):
        row = m[-30:-12].max(axis=0)
        xs = np.where(row > 0)[0]
        if len(xs):
            OUT.setdefault(name, []).append([role + '_ext', [float(xs[0] + rect[0] - origin[0]), float(xs[-1] + rect[0] - origin[0]), float(rect[3] - 14 - origin[1])]])
    ext(wide if arm is None else wide & ~poly_mask(rect, arm), 'cloth')
    if white_pts:
        wm = mask(rect, white_pts, 9, keep="big")
        add(name, 'white', wm, rect, origin, grow=6)
        ext(wm, 'white')
    if button_pt:
        add(name, 'button', mask(rect, [button_pt], 10, minarea=10), rect, origin)
    return wide


# ---- panel 2: the man who talks, the man in a jacket
head('h_plain', (270, 520, 450, 712), (355, 700), [(385, 640), (320, 637), (352, 698)], [(350, 565)], (372, 622), (387, 657), (370, 686))
wt = body('b_talk', (215, 680, 640, 906), (355, 700), (300, 790), hand=((515, 700, 630, 800), [(575, 750)]),
     arm=[(452, 906), (452, 770), (470, 720), (560, 735), (640, 690), (640, 830), (560, 840), (505, 906)])
head('h_brown', (735, 535, 880, 722), (805, 712), [(775, 640), (845, 640), (805, 705)], [(805, 565)], (767, 628), (780, 660), (800, 700), beard_y=None, neck_y=690)
add('h_brown', 'beard', mask((735, 535, 880, 722), [(790, 682)], 10), (735, 535, 880, 722), (805, 712), grow=8)
OUT['h_brown'] = [p for p in OUT['h_brown'] if p[0] not in ('mouth', 'eye')] + [p for p in OUT['h_brown'] if p[0] in ('mouth', 'eye')]
body('b_jacket', (672, 690, 960, 906), (805, 712), (740, 815), white_pts=[(805, 790)])
# ---- panel 3: the two men who wave
head('h_plain2', (255, 950, 405, 1135), (340, 1128), [(350, 1070), (285, 1055), (340, 1120)], [(330, 990)], (337, 1047), (352, 1084), (330, 1108))
body('b_wave', (125, 1030, 470, 1343), (340, 1128), (340, 1200), hand=((135, 1030, 250, 1128), [(200, 1090)]),
     arm=[(125, 1100), (262, 1100), (272, 1150), (247, 1172), (250, 1262), (125, 1290)])
head('h_plain3', (745, 950, 900, 1135), (820, 1132), [(800, 1070), (868, 1055), (830, 1122)], [(820, 990)], (775, 1047), (797, 1082), (830, 1108))
body('b_wave2', (675, 1030, 1010, 1343), (820, 1132), (860, 1250), hand=((925, 1030, 1010, 1140), [(970, 1090)]),
          arm=[(1010, 1110), (938, 1118), (930, 1150), (902, 1180), (905, 1262), (1010, 1300)])
# a standing body: the talking man without his raised arm; his other side, mirrored, stands in for it
R = (215, 680, 640, 906)
TA = [(452, 906), (452, 770), (470, 720), (560, 735), (640, 690), (640, 830), (560, 840), (505, 906)]
cx = 355 - R[0]
torso = wt & ~poly_mask(R, TA)
sym = torso.copy()
side = wt[:, :cx - 60][:, ::-1]
sym[:, cx + 60:cx + 60 + side.shape[1]] |= side
fold = darker(R, wt, (300, 790))
fs = fold & torso
side = fold[:, :cx - 97][:, ::-1]
fs[:, cx + 97:cx + 97 + side.shape[1]] |= side
add('b_kurta', 'cloth', sym, R, (355, 700), grow=10)
add('b_kurta', 'fold', fs & sym, R, (355, 700), eps=1.2)
row = np.where(sym[-30:-12].max(axis=0) > 0)[0]
OUT['b_kurta'].append(['cloth_ext', [float(row[0] + R[0] - 355), float(row[-1] + R[0] - 355), float(R[3] - 14 - 700)]])
# ---- panel 1: the handshake
head('h_beard', (720, 30, 860, 218), (785, 215), [(790, 120), (843, 135), (805, 192)], [(790, 60)], (748, 133), (772, 171), (795, 208), beard_y=118, neck_y=192)
body('b_shakeR', (545, 200, 965, 468), (785, 215), (860, 300), button_pt=(784, 265))
GR = (190, 25, 470, 450)
GP = [(300, 30), (380, 30), (445, 75), (456, 112), (440, 126), (420, 98), (330, 95), (300, 180), (330, 200), (300, 228), (240, 238), (215, 300), (215, 445), (190, 445), (195, 330), (215, 250), (270, 120), (280, 60)]
red = mask(GR, [(300, 100), (262, 160), (230, 250)], 16, poly=GP)
gh = biggest(fill_holes(cv2.morphologyEx(red, cv2.MORPH_CLOSE, np.ones((23, 23), np.uint8)))) & poly_mask(GR, GP)
HR = (290, 60, 450, 230)
face = mask(HR, [(400, 150), (318, 168), (350, 198), (385, 112)], 9)
dark = mask(HR, [(350, 67), (380, 185)], 14)
fg = np.zeros_like(gh)
oy, ox = HR[1] - GR[1], HR[0] - GR[0]
fg[oy:oy + face.shape[0], ox:ox + face.shape[1]] = (face | dark)[:, :fg.shape[1] - ox]
EL = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
gh = biggest(fill_holes(cv2.morphologyEx(gh | fg, cv2.MORPH_CLOSE, EL(31))))
gh = biggest(cv2.morphologyEx(gh, cv2.MORPH_OPEN, EL(15)))
add('h_ghutra', 'ghutra', gh, GR, (350, 215), grow=6, eps=2.6)
add('h_ghutra', 'skin', biggest(fill_holes(face | (dark & below(HR, 100)))), HR, (350, 215), grow=8)
add('h_ghutra', 'skin_dk', mask(HR, [(352, 206)], 6), HR, (350, 215))
add('h_ghutra', 'beard', dark & below(HR, 100), HR, (350, 215), grow=6)
add('h_ghutra', 'agal', cv2.morphologyEx(dark & ~below(HR, 100), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), HR, (350, 215), grow=14, eps=2.4)
add('h_ghutra', 'mouth', mask(HR, [(382, 170)], 12), HR, (350, 215))
add('h_ghutra', 'eye', mask(HR, [(368, 132)], 12, minarea=8) & below(HR, 118), HR, (350, 215))
TR = (225, 195, 500, 468)
body('b_shakeL', TR, (350, 215), (400, 262), tol=5.5, dl=2.5, more=[(272, 335), (300, 385), (330, 420)],
     limit=[(232, 468), (232, 300), (250, 248), (300, 215), (318, 196), (392, 200), (425, 222), (452, 270), (470, 340), (498, 372), (498, 440), (445, 468)])
CR = (485, 350, 592, 442)
cl = mask(CR, [(530, 400), (560, 375)], 9)
add('clasp', 'skin', biggest(cl), CR, (350, 215), grow=8)
add('clasp', 'skin_dk', darker(CR, biggest(fill_holes(cl)), (530, 400), 4.0), CR, (350, 215), eps=1.0)

# ---- women: the owner's second sample (women.png)
import extract
extract.use('women.png')


def woman(name, rect, origin, hij_pts, skin_pt, mouth_pt, dress_pts, htol=9, hand=None, arm=None, trim_pt=None, limit=None):
    x0, y0, x1, y1 = rect
    L = extract.lab[y0:y1, x0:x1, 0]
    face = fill_holes(biggest(mask(rect, [skin_pt], 6.5)))
    def hull(m):
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        o = np.zeros_like(m)
        cv2.fillConvexPoly(o, cv2.convexHull(np.vstack(cs)), 255)
        return o
    if hand:
        face &= ~poly_mask(rect, [(hand[0][0], hand[0][1]), (hand[0][2], hand[0][1]), (hand[0][2], hand[0][3]), (hand[0][0], hand[0][3])])
        face = fill_holes(biggest(face))
    face = hull(face)
    hij = mask(rect, hij_pts, htol) & ~face
    if limit:
        hij &= poly_mask(rect, limit)
    hall = biggest(fill_holes(cv2.morphologyEx(hij | face, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))))
    EL = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    hall = biggest(cv2.morphologyEx(cv2.morphologyEx(hall, cv2.MORPH_CLOSE, EL(25)), cv2.MORPH_OPEN, EL(25))) | face
    dress = mask(rect, dress_pts, 12) & ~hall
    dress = fill_holes(cv2.morphologyEx(dress, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)))
    n, lb, st, _ = cv2.connectedComponentsWithStats(dress)
    dress = np.where(np.isin(lb, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 1500]), 255, 0).astype(np.uint8)
    # the dress goes on under the scarf, so that no gap shows between them
    trim = (mask(rect, [trim_pt], 12) & ~hall & below(rect, origin[1] + 40)) if trim_pt else np.zeros_like(dress)
    dress = fill_holes(cv2.morphologyEx(dress | trim, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)))
    dress[-16:] = 0
    both = cv2.morphologyEx(hall | dress, cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8))
    under = ((cv2.dilate(dress, np.ones((91, 1), np.uint8)) & hall) | (both & ~hall)) & below(rect, origin[1] + 30) & ~face
    dfold = darker(rect, dress, dress_pts[0], 4.0)
    am = poly_mask(rect, arm) if arm else np.zeros_like(dress)
    add(name, 'cloth', (dress | under) & ~am, rect, origin, grow=10)
    add(name, 'fold', dfold & ~am, rect, origin, eps=1.2)
    row = ((dress & ~am)[-30:-12].max(axis=0)).nonzero()[0]
    OUT[name].append(['cloth_ext', [float(row[0] + x0 - origin[0]), float(row[-1] + x0 - origin[0]), float(y1 - 14 - origin[1])]])
    if trim_pt:
        add(name, 'trim', trim, rect, origin)
    if arm:
        joint(name + '_arm', dress, am, rect, origin)
        add(name + '_arm', 'cloth', dress & reach(am), rect, origin, grow=14)
        add(name + '_arm', 'fold', dfold & am, rect, origin, eps=1.2)
        hm = mask(hand[0], [hand[1]], 9)
        add(name + '_arm', 'skin', biggest(hm), hand[0], origin, grow=6)
        add(name + '_arm', 'skin_dk', darker(hand[0], fill_holes(biggest(hm)), hand[1], 4.0), hand[0], origin, eps=1.0)
    h = name + '_h'
    add(h, 'hijab', hall, rect, origin, grow=8, eps=2.4)
    add(h, 'hijab_dk', darker(rect, hall & ~face, hij_pts[0], 5.0), rect, origin, eps=1.2)
    add(h, 'skin', face, rect, origin, grow=8)
    A = extract.lab[y0:y1, x0:x1, 1]
    add(h, 'mouth', ((face > 0) & (L >= 70) & (L < 185) & (A > 152)).astype(np.uint8) * 255, rect, origin, grow=6)
    add(h, 'eye', ((face > 0) & (L < 70)).astype(np.uint8) * 255, rect, origin, grow=6)


woman('w_talk', (196, 490, 640, 886), (372, 682), [(300, 560), (250, 700), (330, 740), (420, 700)], (360, 630), (376, 650), [(300, 830), (470, 830), (285, 860), (380, 792), (372, 850)],
      hand=((505, 672, 634, 792), (560, 735)), arm=[(444, 886), (441, 800), (446, 762), (470, 770), (520, 745), (640, 672), (640, 800), (560, 870), (500, 886)])
woman('w_stand', (212, 950, 512, 1340), (400, 1154), [(300, 1040), (260, 1180), (380, 1210), (440, 1150)], (390, 1090), (400, 1113), [(300, 1270), (440, 1290), (305, 1300), (380, 1232), (386, 1270)])
woman('w_stand2', (640, 950, 950, 1340), (776, 1156), [(720, 1160), (850, 1100), (760, 980)], (790, 1090), (780, 1113), [(900, 1280), (680, 1260), (712, 1300), (870, 1300), (770, 1290)], htol=12, trim_pt=(795, 1290))
extract.use('prototype.png')

json.dump(OUT, open(os.path.join(HERE, 'parts.json'), 'w'))
ROLE = {'skin': '#F8C68C', 'skin_dk': '#E8A46A', 'hair': '#3A2A28', 'beard': '#4A2E24', 'mouth': '#8E3A3A', 'eye': '#1F1614',
        'cloth': '#D6832F', 'fold': '#B96D22', 'white': '#F7F4F2', 'button': '#6FA0DA', 'ghutra': '#E0606A', 'agal': '#222', 'hijab': '#DDB068', 'hijab_dk': '#B48C4E', 'trim': '#E8B43C'}
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-200 -230 4400 520" width="2200" height="260"><rect x="-200" y="-230" width="4400" height="520" fill="#9c9"/>'
x = 0
for n, parts in OUT.items():
    svg += f'<g transform="translate({x},0)">' + ''.join(f'<path d="{d}" fill="{ROLE[r]}" fill-rule="evenodd"/>' for r, d in parts if r in ROLE) + '</g>'
    x += 330 if (n.startswith('b_') and not n.endswith('_arm')) or n.endswith('_h') else 0
open('/tmp/sheet.svg', 'w').write(svg + '</svg>')
print(len(OUT), os.path.getsize(os.path.join(HERE, 'parts.json')))
