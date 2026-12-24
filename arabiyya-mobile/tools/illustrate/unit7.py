"""Book 1 Unit 7 (study): one illustration for every picture id in public/content/b1/b1u07.json."""
import sys; sys.path.insert(0, '.')
from study import *  # noqa
from study import t as T_
from art import bust, name_tag, flag
from home import house, building, bed, bedroom, bathroom_full
from daily import clock, bus, car, sleeper
import unit4
import unit5
import unit6

M = {}
P = person
BG_CREAM = '<rect width="640" height="480" fill="#F3EBD8"/>'


def split(left, right, cap_l="", cap_r=""):
    """Two scenes side by side (each scaled to half)."""
    def half(svgtxt, x):
        inner = svgtxt[svgtxt.find('>') + 1:svgtxt.rfind('</svg>')]
        return f'<g transform="translate({x},125) scale(.48)"><clipPath id="c{x}"><rect width="640" height="480" rx="24"/></clipPath><g clip-path="url(#c{x})">{inner}</g></g>'
    caps = (T_(171, 440, cap_l, 26) if cap_l else "") + (T_(469, 440, cap_r, 26) if cap_r else "")
    return svg(BG_CREAM + half(left, 18) + half(right, 316) + caps)


def clk(h, m=0):
    return svg(BG_CREAM + clock(320, 240, 170, h, m))


# dialogues
M['u7_d1'] = svg(classroom("الجَدْوَل") + timetable(5, 3, 175, 75, 290, 160, title=False) + P('ghanim', 120, 490, 0.95, 'point', 1, turn=1) + P('ghalib', 560, 490, 0.95, 'stand', -1, turn=-1))
M['u7_d2'] = svg(room('living') + P('nada', 200, 490, 1.0, 'talk', 1, turn=1) + P('ilham', 440, 490, 1.0, 'stand', -1, turn=-1))
M['u7_d3'] = svg(room('living') + P('qasim', 190, 490, 1.0, 'talk', 1, turn=1) + P('ghassan', 450, 490, 1.0, 'stand', -1, turn=-1) + clock(560, 80, 50, 6))

# words, dialogue 1
M['u7_w_arabic'] = svg(classroom("اللُّغَةُ العَرَبِيَّة") + P('teacher_f', 110, 500, 0.9, 'point', 1, turn=1))
M['u7_w_subjects'] = svg(BG_CREAM + textbook(190, 250, "الرِّياضِيّات", "#2E5E8C", SYM["maths"], 0.75, -8) + textbook(330, 240, "العُلوم", "#2E7D6B", SYM["science"], 0.75, 2)
                         + textbook(470, 250, "العَرَبِيَّة", "#8C3B2E", SYM["arabic"], 0.75, 9))
M['u7_w_timetable'] = svg(BG_CREAM + timetable(6, 5, 60, 50, 520, 380))
M['u7_w_class'] = svg(classroom() + desk(160, 470, 160) + desk(480, 470, 160) + P('pupil', 160, 470, 0.7, 'hold', 1) + P('boy', 480, 470, 0.7, 'hold', -1) + P('teacher', 330, 470, 0.85, 'point', 1))
M['u7_w_computer'] = svg(BG_CREAM + laptop(320, 300, 1.2))
M['u7_w_science'] = svg(subject_book("science", "العُلوم", "#2E7D6B"))
M['u7_w_maths'] = svg(subject_book("maths", "الرِّياضِيّات", "#2E5E8C"))
M['u7_w_islamic'] = svg(subject_book("islamic", "الثَّقافَةُ الإِسْلامِيَّة", "#7B2D3B"))
M['u7_w_came'] = svg(classroom() + '<rect x="520" y="140" width="100" height="260" fill="#7A5534"/><rect x="510" y="130" width="120" height="12" fill="#5E3F25"/>' + P('teacher', 470, 490, 1.0, 'wave', -1, turn=-1))
M['u7_w_exam'] = svg(classroom("اِخْتِبار") + desk(320, 470, 260) + P('ghassan', 320, 470, 0.85, 'carry', 1) + paper(320, 385, 110, 50, 0))
M['u7_w_period'] = svg(classroom("الحِصَّةُ الأولى") + P('teacher', 470, 490, 0.95, 'point', -1, turn=-1) + clock(90, 90, 52, 7))
M['u7_w_board'] = svg(classroom("لَوْحَة") + P('teacher_f', 520, 490, 0.9, 'point', -1, turn=-1))
M['u7_w_writes'] = svg(room('office') + desk(330, 470, 300) + P('malay', 330, 470, 0.9, 'carry', 1) + paper(330, 383, 140, 50, -3) + '<path d="M380,360 l30,-40" stroke="#2E5E8C" stroke-width="7" stroke-linecap="round"/>')
M['u7_w_ends'] = svg(SKY + PAVE + '<rect x="420" y="160" width="14" height="240" fill="#9AA3AD"/>' + "".join(f'<rect x="{434+i*22}" y="160" width="22" height="22" fill="{"#1E1A17" if (i+j)%2 else "#FFFFFF"}"/>' for i in range(4) for j in range(1))
                     + "".join(f'<rect x="{434+i*22}" y="182" width="22" height="22" fill="{"#FFFFFF" if (i)%2 else "#1E1A17"}"/>' for i in range(4)) + P('runner_m' if False else 'said', 330, 500, 0.9, 'wave', 1))
M['u7_w_starts'] = svg(SKY + PAVE + '<line x1="140" y1="400" x2="140" y2="470" stroke="#FFFFFF" stroke-width="8"/>' + P('khalil', 240, 500, 0.9, 'point', 1, turn=1)
                       + '<path d="M330,250 l90,0 m-20,-18 l20,18 l-20,18" stroke="#2E7D6B" stroke-width="10" fill="none" stroke-linecap="round"/>')
M['u7_w_looks'] = svg(classroom() + P('ghalib', 120, 490, 1.0, 'stand', 1, turn=1) + '<path d="M170,190 Q210,160 240,170" stroke="#5A6475" stroke-width="5" fill="none" stroke-dasharray="8 8"/>')

# words, dialogue 2
M['u7_w_studies'] = svg(room('office') + desk(330, 470, 300) + P('ghassan', 330, 470, 0.9, 'carry', 1) + book(330, 380, 0.35, "#2E5E8C"))
M['u7_w_medicine'] = svg(college("كُلِّيَّةُ الطِّبِّ", glass=True))
M['u7_w_education'] = svg(college("كُلِّيَّةُ التَّرْبِيَة", "#E3D2B0"))
M['u7_w_teacher_f'] = svg(classroom("أ ب ت") + P('teacher_f', 160, 500, 1.0, 'point', 1, turn=1))

# words, dialogue 3
M['u7_w_now'] = svg(wristwatch())
M['u7_w_lab'] = svg(lab())
M['u7_w_library'] = svg(shelves())
M['u7_w_time'] = svg(BG_CREAM + clock(320, 250, 160, 10, 10, bells=True))
M['u7_w_break'] = svg(break_room())

# word practice
for i in range(10):
    cols = ["#9AA3AD", "#6FA8DC", "#C96A8C", "#E2C040", "#D4A437", "#2E8B57", "#5A6EC8", "#C9A04A", "#C98A5A", "#4A5260"]
    M[f'u7_g_car{i+1}'] = svg(SKY + PAVE + car(320, 400, 1.0, cols[i]) + f'<circle cx="320" cy="110" r="56" fill="#FFFFFF" stroke="#D4A437" stroke-width="6"/>' + T_(320, 132, ar_num(i + 1), 60, "#1E1A17"))

# grammar
M['u7_g_house'] = svg(house())
M['u7_g_school'] = unit4.M['u4_w_school']
M['u7_g_uni'] = svg(university())
M['u7_g_house_school'] = split(svg(house()), unit4.M['u4_w_school'])
M['u7_g_mosque_uni'] = split(svg(mosque_v(0)), svg(university()))
M['u7_g_class_lab'] = split(svg(classroom()), svg(lab()))
M['u7_g_college_flat'] = split(svg(college("الكُلِّيَّة", glass=True)), svg(building(5)))
M['u7_g_library_lab'] = split(svg(shelves()), svg(lab()))
M['u7_g_room_bath'] = split(svg(bedroom()), svg(bathroom_full()))
M['u7_g_teacher_mf'] = split(svg(classroom() + P('teacher', 320, 660, 1.6, 'point', 1)), svg(classroom() + P('teacher_f', 320, 660, 1.6, 'point', 1)))
M['u7_g_engineer_mf'] = split(svg(room('site') + P('engineer', 320, 660, 1.6)), svg(room('site') + P('engineer_f', 320, 660, 1.6)))
M['u7_g_student_mf'] = split(svg(classroom() + P('student_m', 320, 660, 1.6)), svg(classroom() + P('schoolgirl', 320, 660, 1.6)))
M['u7_g_doctor_mf'] = split(svg(room('clinic') + P('doctor_m', 320, 660, 1.6)), svg(room('clinic') + P('doctor_f', 320, 660, 1.6)))
M['u7_g_ummqura'] = svg(uni_gate("جامِعَةُ أُمِّ القُرى"))
M['u7_g_damascus'] = svg(old_uni("جامِعَةُ دِمَشْق"))
M['u7_g_sci_college'] = svg(college("كُلِّيَّةُ العُلوم", "#E8C9A0"))
M['u7_g_arabic_college'] = svg(college("كُلِّيَّةُ اللُّغَةِ العَرَبِيَّة", "#D8D2C4"))
M['u7_g_comp_college'] = svg(college("كُلِّيَّةُ الحاسوب", glass=True))
M['u7_g_q_mosque'] = svg(mosque_v(3))
M['u7_g_q_house'] = svg(room('living') + P('qasim', 190, 490, 0.95, 'talk', 1, turn=1) + P('ghassan', 450, 490, 0.95, 'stand', -1, turn=-1))
M['u7_g_q_room'] = unit4.M['u4_w_sleeps']
M['u7_g_q_library'] = svg(shelves(P('teacher', 320, 500, 1.0, 'carry', 1) + book(326, 432, 0.4, "#7B2D3B")))
M['u7_g_coffee'] = unit5.M['u5_l_sips']
M['u7_g_book'] = unit4.M['u4_w_book']
M['u7_g_sweep'] = unit4.M['u4_w_sweeps']
M['u7_g_tv'] = unit4.M['u4_w_watches']
M['u7_g_adhan'] = unit6.M['u6_w_hears']

# listening
M['u7_g_clock3'] = clk(3); M['u7_g_clock4'] = clk(4); M['u7_g_clock5'] = clk(5); M['u7_g_clock6'] = clk(6); M['u7_g_clock7'] = clk(7)
M['u7_g_tt5'] = svg(tt_card(5)); M['u7_g_tt6'] = svg(tt_card(6))
M['u7_g_bus'] = unit4.M['u4_w_bus']; M['u7_g_car'] = unit4.M['u4_w_car']
M['u7_g_reads_paper'] = unit4.M['u4_w_paper']
M['u7_g_schoolgirl'] = svg(classroom() + P('schoolgirl', 320, 500, 1.1, 'carry', 1) + book(326, 430, 0.42, "#C8323C"))
M['u7_g_cal_muharram'] = svg(BG_CREAM + calendar("مُحَرَّم", "١"))
M['u7_g_cal_safar'] = svg(BG_CREAM + calendar("صَفَر", "١"))
M['u7_g_cal_shaban'] = svg(BG_CREAM + calendar("شَعْبان", "١"))
M['u7_g_cal_ramadan'] = svg(BG_CREAM + calendar("رَمَضان", "١"))
M['u7_g_months3'] = svg(months(3)); M['u7_g_months4'] = svg(months(4))
M['u7_g_days5'] = svg(days_icons(5)); M['u7_g_days6'] = svg(days_icons(6))

# speaking
M['u7_s_wake4'] = svg(sleeper('ghassan', awake=True) + clock(560, 80, 56, 4))
M['u7_s_mosque'] = svg(musalla() + P('ghassan', 400, 500, 0.9, 'hold', -1, turn=-1))
M['u7_s_bus'] = svg(SKY + PAVE + bus(400, 420, 0.85) + P('ghassan', 130, 500, 0.8, 'wave', 1, turn=1))
M['u7_s_desk'] = M['u7_w_studies']
M['u7_s_exam'] = M['u7_w_exam']
M['u7_s_magazine'] = svg(shelves(P('ghassan', 320, 500, 1.0, 'carry', 1) + newspaper(326, 415, 0.42)))
M['u7_s_ahmad'] = svg(room('class') + P('malay', 320, 640, 1.55) + name_tag("أَحْمَد", 320, 430))
M['u7_s_zaynab'] = bust('pak_f', badge='pk', tag="زَيْنَب")
M['u7_s_anwar'] = bust('syria_m', badge='sy', tag="أَنْوَر")
M['u7_s_saliha'] = svg(room('living') + P('saliha', 320, 640, 1.55, badge='eg') + name_tag("صالِحَة", 320, 430))

# reading
M['u7_r_zaynab_car'] = svg(SKY + PAVE + car(360, 410, 1.0, "#E6EBEE") + P('zaynab', 140, 500, 0.85, 'wave', 1, turn=1))

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"(u7_[a-z0-9_]+)"', open('../../public/content/b1/b1u07.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill7/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        open(f'{out}/{k}.svg', 'w').write(M[k])
