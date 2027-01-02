"""Book 1 Unit 1: one new illustration for every picture id used in public/content/b1/b1u01.json."""
import sys; sys.path.insert(0, '.')
from art import *

M = {}


def _big(x, y, w, h, tail, inner):
    """A large speech bubble; tail = x of its tip."""
    return pop(f'<path d="M{tail-16},{y+h-6} L{tail+4},{y+h+34} L{tail+22},{y+h-6} Z" fill="#FFFFFF" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>'
               f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="#FFFFFF" stroke="{GOLD}" stroke-width="5"/>'
               f'<rect x="{tail-12}" y="{y+h-14}" width="30" height="12" fill="#FFFFFF"/>{inner}', 0.4)


def ask_name(a, b):
    """«What is your name?»: two strangers in the street, a big name badge with an empty line."""
    card = (f'<rect x="196" y="28" width="196" height="112" rx="14" fill="#2F6F9A"/><rect x="206" y="62" width="176" height="68" rx="8" fill="#FFFFFF"/>'
            '<circle cx="294" cy="28" r="9" fill="#FFFFFF" stroke="#2F6F9A" stroke-width="5"/>'
            '<text x="294" y="112" text-anchor="middle" direction="rtl" font-family="Noto Naskh Arabic" font-weight="700" font-size="42" fill="#15120D">اِسْمي …</text>'
            '<text x="428" y="118" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="92" fill="#2F6F9A">؟</text>')
    g = CAST[b]["g"]
    return svg(room('street') + glow(510, 320, 96, 170) + person(a, 130, 500, 0.9, 'talk', 1, turn=1) + person(b, 510, 500, 0.9, 'stand', -1, turn=-1) + gender(g, 590, 150) + _big(176, 14, 300, 142, 220, card))


def ask_mood(a, b):
    """«How are you?»: two friends at tea, a heart and a thumb up."""
    heart = '<path transform="translate(250,86) scale(3.1)" d="M0,11 C-16,0 -10,-11 -4,-9 Q-1,-8 0,-4 Q1,-8 4,-9 C10,-11 16,0 0,11 Z" fill="#D2493F"/>'
    thumb = ('<g transform="translate(300,46)"><rect x="0" y="34" width="20" height="46" rx="5" fill="#2F6F62"/>'
             '<path d="M26,36 L44,4 Q58,2 54,20 L50,32 L74,32 Q84,34 82,44 L75,74 Q72,80 64,80 L26,80 Z" fill="#F0B84A" stroke="#C98A1E" stroke-width="3" stroke-linejoin="round"/></g>')
    q = '<text x="432" y="118" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="92" fill="#D2493F">؟</text>'
    def cup(x):
        return (f'<ellipse cx="{x}" cy="420" rx="34" ry="7" fill="#F4EEE2"/><path d="M{x-17},372 Q{x-9},394 {x-15},416 L{x+15},416 Q{x+9},394 {x+17},372 Z" fill="#C8642A"/>'
                f'<path d="M{x-17},372 L{x+17},372" stroke="#F4EEE2" stroke-width="5"/><path d="M{x-6},356 q-8,-12 0,-22 M{x+7},356 q-8,-12 0,-22" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".8"/>')
    pot = ('<path d="M268,420 Q262,362 320,358 Q378,362 372,420 Z" fill="#2F6F62"/><path d="M370,378 Q402,372 404,346" fill="none" stroke="#2F6F62" stroke-width="13" stroke-linecap="round"/>'
           '<path d="M270,378 Q236,378 246,410 Q252,418 268,412" fill="none" stroke="#2F6F62" stroke-width="10"/><rect x="288" y="348" width="64" height="12" rx="6" fill="#D4A437"/><circle cx="320" cy="342" r="8" fill="#D4A437"/>')
    table = '<rect y="414" width="640" height="66" fill="#8A5A36"/><rect y="414" width="640" height="10" fill="#A9744A"/>'
    g = CAST[b]["g"]
    return svg(room('living') + glow(510, 290, 96, 170) + person(a, 130, 480, 0.9, 'talk', 1, turn=1) + person(b, 510, 480, 0.9, 'stand', -1, turn=-1) + gender(g, 590, 150)
               + table + cup(196) + pot + cup(440) + _big(190, 14, 300, 142, 234, heart + thumb + q))

# Lesson 1: greetings, names
M['p24_0'] = svg(room('living') + person('khalid', 170, 490, 1.05, 'shake', 1) + person('khalil', 470, 490, 1.05, 'shake', -1) + bubble(60, 30, 'السَّلامُ عَلَيْكُمْ', 230, -1))
M['p24_1'] = svg(room('office') + person('khawla', 170, 490, 1.05, 'shake', 1) + person('khadija', 470, 490, 1.05, 'shake', -1) + bubble(60, 30, 'السَّلامُ عَلَيْكُمْ', 230, -1))
M['p25_0'] = M['p25_11'] = ask_mood('ahmad', 'friend')
M['p25_3'] = M['p25_8'] = ask_mood('fatima', 'sister')
M['p25_4'] = M['p25_7'] = two('said', 'anwar', 'point', 'street')
M['p25_1'] = M['p25_9'] = two('khadija', 'friend_f', 'point', 'office')
M['p25_2'] = M['p25_10'] = ask_name('khalil', 'student_m')
M['p25_5'] = M['p25_6'] = ask_name('khawla', 'student_f')
# Lesson 2: countries, nationality
M['p26_m0'] = svg(room('street') + person('khalil', 170, 490, 1.05, 'shake', 1) + person('ali', 470, 490, 1.05, 'shake', -1, badge='pk') + icon_bubble(60, 26, 'from'))
M['p26_0'] = svg(room('office') + person('khadija', 170, 490, 1.05, 'shake', 1) + person('egypt_f', 470, 490, 1.05, 'shake', -1, badge='eg') + icon_bubble(60, 26, 'from'))
M['p27_0'] = two('mahmud', 'said', 'talk', 'office', 'from')
M['p27_1'] = two('khawla', 'fatima', 'talk', 'office', 'from')
M['p27_2'] = one('mahmud', 'self', 'office')
M['p27_3'] = one('fatima', 'self', 'living')
for k, c in (('p27_m0', 'pk'), ('p27_4', 'tr'), ('p27_5', 'eg'), ('p27_6', 'sy'), ('p27_12', 'eg'), ('p27_14', 'sy'), ('p27_16', 'tr')):
    M[k] = country(c)
M['p27_7'] = M['p27_10'] = from_country('pak_m', 'pk')
M['p27_8'] = M['p27_15'] = from_country('turk_m', 'tr')
M['p27_m1'] = from_country('egypt_f', 'eg')
M['p27_9'] = from_country('syria_f', 'sy')
M['p27_11'] = from_country('egypt_m', 'eg')
M['p27_13'] = from_country('syria_m', 'sy')
# Lesson 3: family, jobs, this/he/she
M['p28_0'] = svg(room('living') + person('teacher', 350, 490, 0.85, 'stand', 1) + person('engineer', 540, 490, 0.88, 'stand', -1) + person('khalid', 102, 490, 0.82, 'point', 1))
M['p28_1'] = svg(room('office') + person('doctor_f', 350, 490, 0.85, 'stand', 1) + person('student_f', 540, 490, 0.88, 'stand', -1) + person('khawla', 102, 490, 0.82, 'point', 1))
M['p29_0'] = M['p29_13'] = M['p42_6'] = M['p44_2'] = M['p30_22'] = M['p37_6'] = one('teacher', 'point')
M['p29_1'] = M['p29_17'] = M['p42_7'] = M['p37_5'] = M['p39_6'] = M['p33_3'] = one('doctor_f')
M['p29_2'] = M['p29_16'] = M['p37_2'] = M['p37_9'] = M['p39_7'] = M['p33_4'] = one('engineer', 'hold')
M['p29_3'] = M['p29_12'] = M['p44_1'] = M['p37_10'] = M['p39_8'] = one('student_f', 'hold')
M['p29_4'] = two('brother', 'khalil', 'near', 'living')
M['p29_5'] = two('sister', 'fatima', 'near', 'living')
M['p29_6'] = M['p29_15'] = M['p30_12'] = two('friend', 'ahmad', 'wave', 'street')
M['p29_7'] = M['p29_14'] = M['p30_15'] = two('friend_f', 'khadija', 'wave', 'street')
M['p29_8'] = M['p29_19'] = M['p42_9'] = M['p30_0'] = M['p30_20'] = this('khalid', 'khalil', 'muhammad')
M['p29_9'] = M['p29_18'] = M['p42_10'] = M['p30_1'] = this('khawla', 'fatima', 'khadija', 'office')
M['p29_10'] = M['p42_3'] = bust('anwar', 'living')
M['p29_11'] = M['p42_4'] = bust('khadija', 'living')
# Lesson 4: choices and drills
M['p30_2'] = country('eg', False); M['p30_3'] = country('sy', False)
M['p30_4'] = two('brother', 'khalil', 'near', 'living')
M['p30_5'] = two('sister', 'fatima', 'near', 'living')
M['p30_6'] = M['p37_17'] = one('engineer_f', 'hold')
M['p30_7'] = one('doctor_f')
M['p30_8'] = M['p42_5'] = M['p44_0'] = M['p37_11'] = M['p39_9'] = one('student_m', 'hold')
M['p30_9'] = one('teacher', 'point')
M['p30_10'] = M['p42_1'] = two('said', 'anwar', 'point', 'street')
M['p30_11'] = M['p42_2'] = two('khadija', 'friend_f', 'point', 'office')
M['p30_13'] = bust('khalil', 'living')
M['p30_14'] = one('doctor_f')
M['p30_16'] = country('sy', False); M['p30_17'] = country('eg', False); M['p30_18'] = country('pk', False); M['p30_19'] = country('tr', False)
M['p30_21'] = from_country('turk_m', 'tr')
# Lesson 5: grammar drills
M['p32_2'] = bust('turk_m', 'living', badge='tr'); M['p32_3'] = bust('turk_f', 'living', badge='tr')
M['p32_4'] = bust('egypt_m', 'street', badge='eg'); M['p32_5'] = bust('egypt_f', 'office', badge='eg')
M['p32_6'] = bust('syria_m', 'living', badge='sy'); M['p32_7'] = bust('syria_f', 'office', badge='sy')
M['p33_1'] = one('teacher_f', 'point')
M['p33_2'] = one('doctor_m')
M['p33_5'] = one('engineer_f', 'hold')
M['p33_7'] = from_country('turk_f', 'tr'); M['p33_8'] = from_country('syria_m', 'sy')
M['p33_9'] = from_country('egypt_f', 'eg'); M['p33_10'] = from_country('pak_f', 'pk')
M['p34_1'] = bust('khalil', 'living', tag='خَليل'); M['p34_2'] = bust('khadija', 'office', tag='خَديجَة')
M['p34_3'] = bust('muhammad', 'living', tag='مُحَمَّد'); M['p34_4'] = bust('fatima', 'office', tag='فاطِمَة')
M['p34_6'] = from_country('syria_f', 'sy', pose='self'); M['p34_7'] = from_country('egypt_f', 'eg', pose='self')
M['p34_8'] = from_country('pak_m', 'pk', pose='self'); M['p34_9'] = from_country('turk_f', 'tr', pose='self')
# Lesson 6: listening choices
M['p37_0'] = one('doctor_f'); M['p37_3'] = one('doctor_m')
M['p37_1'] = one('engineer_f', 'hold')
M['p37_4'] = one('doctor_m')
M['p37_7'] = one('teacher_f', 'point')
M['p37_8'] = one('student_m', 'hold')
M['p37_12'] = this('khalid', 'brother'); M['p37_13'] = this('khawla', 'sister', None, 'office')
M['p37_14'] = this('khalil', 'engineer', None, 'site'); M['p37_15'] = this('student_m', 'teacher', None, 'class')
M['p37_16'] = bust('friend', 'street'); M['p37_19'] = bust('friend_f', 'street')
M['p37_18'] = one('doctor_f', 'self')
M['p37_17'] = one('engineer_f', 'self')
M['p37_20'] = one('student_f', 'hold'); M['p37_21'] = one('student_m', 'hold')
M['p37_22'] = this('khadija', 'friend_f', None, 'street'); M['p37_23'] = this('khalil', 'friend', None, 'street')
M['p38_0'] = two('fatima', 'friend_f', 'shake', 'street')
M['p38_1'] = ask_mood('ahmad', 'mahmud')
M['p38_2'] = ask_name('muhammad', 'ali')
M['p38_3'] = two('khadija', 'syria_f', 'talk', 'office', 'from', badge='sy')
M['p38_4'] = this('khawla', 'pak_f', None, 'office', badge='pk')
M['p38_5'] = two('khalil', 'said', 'talk', 'street', 'from')
M['p38_6'] = this('khalid', 'student_m', None, 'class')
M['p38_7'] = this('khawla', 'doctor_f', None, 'clinic')
M['p38_9'] = this('khalil', 'turk_m', None, 'street', badge='tr')
M['p38_10'] = two('said', 'egypt_m', 'point', 'street', badge='eg')
# Lesson 7: speaking
M['p39_1'] = from_country('khadija', 'sy', tag='خَديجَة'); M['p39_2'] = from_country('ali', 'pk', tag='عَلِيّ')
M['p39_3'] = from_country('ahmad', 'eg', tag='أَحْمَد'); M['p39_4'] = from_country('mahmud', 'tr', tag='مَحْمود')
M['p40_1'] = bust('turk_f', 'office', badge='tr'); M['p40_2'] = bust('syria_m', 'living', badge='sy')
M['p40_3'] = bust('egypt_f', 'living', badge='eg'); M['p40_4'] = bust('turk_m', 'office', badge='tr')
M['p40_6'] = from_country('said', 'eg', tag='سَعيد'); M['p40_7'] = from_country('iqbal', 'pk', tag='إِقْبال')
# Lesson 8: reading
M['p42_0'] = one('anwar', 'self', 'living')
M['p42_8'] = one('engineer_f', 'hold')
M['p44_3'] = one('teacher_f', 'point')
M['p44_4'] = from_country('turk_m', 'tr', pose='self'); M['p44_5'] = from_country('syria_m', 'sy', pose='self')
M['p44_6'] = one('engineer', 'self'); M['p44_7'] = from_country('pak_m', 'pk', pose='self')
M['p44_8'] = bust('egypt_f', 'office', badge='eg')

if __name__ == '__main__':
    import json, os
    used = set()
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == 'img' and isinstance(v, str): used.add(v)
                else: walk(v)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(json.load(open('../../public/content/b1/b1u01.json')))
    missing = sorted(used - set(M)); extra = sorted(set(M) - used)
    print('missing', missing); print('unused', extra)
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        open(f'{out}/{k}.svg', 'w').write(M[k])
    print(len(used & set(M)))
