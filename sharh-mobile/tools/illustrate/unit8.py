"""Book 1 Unit 8 (work): one illustration for every picture id in public/content/b1/b1u08.json."""
import sys; sys.path.insert(0, '.')
from work import *  # noqa
from work import t as T_
from art import bust, name_tag
from daily import clock, sleeper, school
from kit import mosque

M = {}
P = person


def clk(h):
    return svg(CREAM_BG + clock(320, 240, 170, h, 0))


def book_pic(kind, title, c):
    return svg(subject_book(kind, title, c))


# dialogues
M['u8_d1'] = svg(office() + P('uthman', 190, 490, 1.0, 'talk', 1, turn=1) + P('ali_eng', 450, 490, 1.0, 'stand', -1, turn=-1))
M['u8_d2'] = svg(uni_gate("الجامِعَة", hills=False) + "".join(P(k, x, 500, 0.62, 'talk' if i % 2 == 0 else 'stand', 1 if x < 320 else -1, turn=1 if x < 320 else -1)
                                                           for i, (k, x) in enumerate([('student_m', 90), ('ghanim', 200), ('malay', 300), ('anwar', 420), ('ghassan', 540)])))
M['u8_d3'] = svg(staff_room() + P('maryam_t', 200, 490, 1.0, 'hold', 1, turn=1) + P('zaynab_t', 440, 490, 1.0, 'talk', -1, turn=-1))

# words
M['u8_w_hospital'] = svg(hospital())
M['u8_w_company'] = svg(company())
M['u8_w_doctor'] = clinic()
M['u8_w_loves'] = svg(room('living') + P('father', 260, 500, 1.1, 'stand', 1, turn=1) + P('kid_g1', 380, 490, 0.75, 'wave', -1, turn=-1)
                      + '<path d="M330,170 c-14,-24 -48,-10 -30,18 l30,26 l30,-26 c18,-28 -16,-42 -30,-18 Z" fill="#C8323C"/>')
M['u8_w_clock'] = svg(CREAM_BG + clock(320, 270, 150, 10, 10, bells=True))
M['u8_w_engineering'] = eng_desk()
M['u8_w_engineer'] = eng_desk()
M['u8_w_job'] = eng_desk()
M['u8_w_pharmacy'] = pharmacy()
M['u8_w_pharmacist'] = pharmacy()
M['u8_w_nursing'] = nursing()
M['u8_w_nurse'] = svg('<rect width="640" height="480" fill="#EAF1F2"/>' + P('nurse_m', 320, 640, 1.55) + nurse_cap(320, 640, 1.55))
M['u8_w_aviation'] = cockpit()
M['u8_w_pilot'] = cockpit()
M['u8_w_teaches'] = teacher_board('lecturer', "أ ب ت")
M['u8_w_child'] = bust('kid_b1')
M['u8_w_children'] = kids(5, label=False)
M['u8_w_primary'] = svg(classroom("١ + ٢") + "".join(desk(x, 440, 130) + P(k, x, 430, 0.45, 'hold', 1) for x, k in ((140, 'kid_b1'), (320, 'kid_g1'), (500, 'kid_b2'))))
M['u8_w_middle'] = svg(classroom("العُلوم") + "".join(desk(x, 450, 140) + P(k, x, 440, 0.6, 'hold', 1) for x, k in ((140, 'teen'), (320, 'pupil'), (500, 'malay'))))

# lesson 4: clocks
for h in range(1, 13):
    M[f'u8_g_clock{h}'] = clk(h)

# grammar
for n in range(3, 10):
    M[f'u8_g_hrs{n}'] = hours(n)
    M[f'u8_g_kids{n}'] = kids(n)
M['u8_g_teacher'] = teacher_board('teacher', "اللُّغَةُ العَرَبِيَّةُ")
M['u8_g_uni'] = svg(old_uni("الجامِعَة"))
M['u8_g_library'] = svg(shelves(P('pharm', 320, 520, 1.0, 'hold', 1)))
M['u8_g_aviation'] = svg(college("كُلِّيَّةُ الطَّيَرانِ", glass=True))
M['u8_g_engcollege'] = svg(college("كُلِّيَّةُ الهَنْدَسَةِ", "#E3D2B0"))
M['u8_g_pharmcollege'] = svg(college("كُلِّيَّةُ الصَّيْدَلَةِ", glass=True).replace("#6FA8DC", "#5FA89A"))
M['u8_g_medcollege'] = svg(college("كُلِّيَّةُ الطِّبِّ", "#E8DCC4"))
M['u8_g_educollege'] = svg(college("كُلِّيَّةُ التَّرْبِيَةِ", "#D8C29A"))
M['u8_g_scicollege'] = svg(college("كُلِّيَّةُ العُلومِ", glass=True).replace("#6FA8DC", "#8C9DB0"))
M['u8_g_compcollege'] = svg(college("كُلِّيَّةُ الحاسوبِ", glass=True).replace("#6FA8DC", "#6B7FA8") + laptop(320, 250, 0.35))
M['u8_g_arts'] = svg(college("كُلِّيَّةُ الآدابِ", "#E8C9A0"))
M['u8_g_sons'] = kids(3, bg=room('living'), label=False)
M['u8_g_brother'] = bust('brother', tag="أَخ")
M['u8_g_sister'] = bust('sister', tag="أُخْت")
M['u8_g_son'] = bust('kid_b2', tag="اِبْن")
M['u8_g_daughter'] = bust('kid_g2', tag="اِبْنَة")
M['u8_g_aunt'] = bust('aunt', tag="عَمَّة")

# listening
M['u8_g_teacher_boy'] = svg(classroom("أ ب ت") + P('teacher', 400, 500, 1.0, 'point', -1, turn=-1) + P('kid_b1', 200, 490, 0.7, 'hold', 1, turn=1))
M['u8_g_pharmacy'] = pharmacy(customer=True)
M['u8_g_schoolbook'] = book_pic("islamic", "التَّوْحيدُ وَالفِقْهُ", "#2E7D6B")
M['u8_g_book_islamic'] = book_pic("islamic", "الثَّقافَةُ الإِسْلامِيَّةُ", "#2E7D6B")
M['u8_g_book_science'] = book_pic("science", "العُلومُ", "#2E5E8C")
M['u8_g_book_arabic'] = book_pic("arabic", "اللُّغَةُ العَرَبِيَّةُ", "#B2453B")
M['u8_g_sleep'] = svg(sleeper('patient'))
M['u8_g_mosque'] = svg(mosque())
M['u8_g_school'] = svg(school())
M['u8_g_lab'] = svg(lab() + P('pharm', 500, 520, 0.9, 'hold', -1, turn=-1))

# speaking / reading
M['u8_s_lecturer'] = teacher_board('lecturer', "التَّرْبِيَةُ")
M['u8_r_fatima'] = svg(classroom("العَرَبِيَّة") + P('teacher_f', 470, 500, 1.0, 'hold', -1, turn=-1))

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"(u8_[a-z0-9_]+)"', open('../../public/content/b1/b1u08.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill8/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
