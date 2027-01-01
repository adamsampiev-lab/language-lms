import sys; sys.path.insert(0, '.')
from art import *
S = {}
# dialogue: Khalid & Khalil shake hands in a modern living room
S['p24_0'] = svg(room('living') + person('khalid', 170, 480, 1.05, 'shake', 1) + person('khalil', 470, 480, 1.05, 'shake', -1) + bubble(60, 40, 'السَّلامُ عَلَيْكُمْ', 230, -1))
S['p24_1'] = svg(room('office') + person('khawla', 170, 480, 1.05, 'shake', 1) + person('khadija', 470, 480, 1.05, 'shake', -1))
S['p25_0'] = svg(room('living') + person('ahmad', 190, 480, 1.0, 'talk', 1) + person('friend', 450, 480, 1.0, 'stand', -1) + bubble(70, 30, 'كَيْفَ حالُكَ؟', 200, -1))
S['p25_4'] = svg(room('street') + person('said', 200, 480, 1.0, 'point', 1) + person('anwar', 470, 480, 1.0, 'stand', -1))
S['p27_2'] = svg(room('office') + person('mahmud', 320, 480, 1.1, 'self', 1) + bubble(370, 40, 'أَنا', 120, -1))
S['p29_0'] = svg(room('class') + person('teacher', 160, 480, 1.08, 'point', 1))
S['p29_1'] = svg(room('clinic') + person('doctor_f', 320, 480, 1.1, 'stand', 1))
S['p29_2'] = svg(room('site') + person('engineer', 300, 480, 1.1, 'hold', 1))
S['p29_3'] = svg(room('class') + person('student_f', 320, 480, 1.1, 'hold', 1))
S['p27_5'] = svg(landmark('eg') + label(ARNAME['eg']))
S['p27_4'] = svg(landmark('tr') + label(ARNAME['tr']))
S['p27_8'] = svg(room('street') + person('turk_m', 320, 480, 1.1, 'wave', 1, badge='tr'))
for k, v in S.items():
    open(f'/tmp/ill/out/{k}.svg', 'w').write(v)
print(len(S))
