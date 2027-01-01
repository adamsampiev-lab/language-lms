"""Book 1 Unit 4 (daily life): one illustration for every picture id in public/content/b1/b1u04.json."""
import sys; sys.path.insert(0, '.')
from daily import *  # noqa
from art import bubble, label, one, bust

M = {}
P = person

# dialogues
M['u4_d1'] = svg(living() + P('tariq', 180, 490, 1.0, 'talk', 1, turn=1) + P('tahir', 460, 490, 1.0, 'stand', -1, turn=-1))
M['u4_d2'] = svg(living() + P('dad', 110, 490, 0.8, 'point', 1, turn=1) + P('mother', 240, 490, 0.8, 'stand', 1, turn=1)
                 + P('grandma', 380, 495, 0.75, 'stand', -1, turn=-1) + P('grandpa', 520, 495, 0.8, 'hold', -1, turn=-1))
M['u4_d3'] = svg(room('living') + P('adil', 180, 490, 1.0, 'talk', 1, turn=1) + P('faisal', 460, 490, 1.0, 'stand', -1, turn=-1) + clock(570, 70, 48, 5))

# words
M['u4_w_sleeps'] = svg(sleeper('boy'))
M['u4_w_wakes'] = svg(sleeper('boy', awake=True))
M['u4_w_goes'] = svg(room('street') + P('ahmad', 300, 490, 1.0, 'stand', 1, turn=1)
                     + '<path d="M400,300 L520,300" stroke="#15120D" stroke-width="10" stroke-linecap="round"/><path d="M510,280 L545,300 L510,320 Z" fill="#15120D"/>'
                     + '<path d="M190,330 L150,330 M200,370 L140,370 M190,410 L160,410" stroke="#8A7A66" stroke-width="6" stroke-linecap="round"/>')
M['u4_w_seven'] = svg(clock_card(7))
M['u4_w_car'] = svg(SKY + PAVE + car(320, 420, 1.1))
M['u4_w_bus'] = svg(SKY + PAVE + bus(320, 420, 1.05))
M['u4_w_school'] = svg(school())
M['u4_w_workday'] = svg(room('office') + P('mahmud', 190, 490, 1.0, 'talk', 1, turn=1) + P('khalil', 450, 490, 1.0, 'stand', -1, turn=-1))
M['u4_w_holiday'] = svg(beach())
M['u4_w_dishes'] = svg(card() + plates(320, 320, 1.2))
M['u4_w_sweeps'] = svg(living() + vacuum(396, 376, 540, 445) + P('dad', 220, 490, 1.0, 'shake', 1))
M['u4_w_clothes'] = svg(clothes_rack())
M['u4_w_washes'] = svg(WALL + floor() + washer(430, 420, 1.0) + P('ahmad', 220, 490, 1.0, 'shake', 1, turn=1))
M['u4_w_irons'] = svg(living() + iron_board(370, 478) + iron(396, 352) + P('dad', 190, 472, 1.0, 'shake', 1))
M['u4_w_book'] = svg(card() + book(320, 250, 1.2))
M['u4_w_paper'] = svg(card() + newspaper(320, 240, 1.0))
M['u4_w_tv'] = svg(room('living') + tv(320, 250, 1.0))
M['u4_w_watches'] = svg(WALL + floor() + tv(430, 230, 0.75) + P('adil', 170, 490, 1.0, 'stand', 1, turn=1))
M['u4_w_morning'] = svg(sunrise())
M['u4_w_big'] = svg(mosque_variant(0))
M['u4_w_early'] = svg(sunrise() + clock(320, 180, 110, 5))
M['u4_w_late'] = svg(sunrise(high=True) + clock(320, 240, 110, 10))

# grammar / listening
for h, scene in {1: house(), 2: room('clinic') + P('doctor_m', 300, 490, 1.0), 3: mosque_variant(0), 4: room('site') + P('engineer', 300, 490, 1.0),
                 5: building(5), 6: room('living') + P('uncle', 300, 490, 1.0)}.items():
    M[f'u4_g_h{h}'] = svg(scene + corner_clock(h))
for h in (3, 4, 5, 6, 7, 10):
    M[f'u4_g_clock{h}'] = svg(clock_card(h))
for i in range(1, 6):
    M[f'u4_g_race{i}'] = svg(runners(i))
for k in range(3):
    M[f'u4_g_mosque{k+1}'] = svg(mosque_variant(k))
M['u4_g_mosque_man'] = svg(musalla() + P('adil', 320, 490, 1.05, 'stand', 1))
M['u4_g_mushaf'] = svg(card() + quran(320, 250, 1.4))
M['u4_g_prays'] = svg(musalla() + P('worshipper', 320, 490, 1.1, 'pray'))
M['u4_g_quran'] = svg(room('living') + P('tahir', 320, 490, 1.1, 'hold'))
M['u4_g_wudu'] = svg(sink_scene('ahmad'))
M['u4_g_she_dishes'] = svg(kitchen() + P('latifa', 230, 490, 1.0, 'shake', 1) + plates(418, 372, 0.4))
M['u4_g_she_sweeps'] = svg(living() + vacuum(396, 376, 540, 445) + P('fatima', 220, 490, 1.0, 'shake', 1))
M['u4_g_she_tv'] = svg(WALL + floor() + tv(430, 230, 0.75) + P('fatima', 170, 490, 1.0, 'stand', 1, turn=1))
M['u4_l_girlbus'] = svg(SKY + PAVE + bus(380, 420, 0.85) + P('girl', 110, 500, 0.75, 'wave', -1))
M['u4_l_homebus'] = svg(SKY + PAVE + house(bg=False).replace('<rect x="160" y="395"', '<rect x="160" y="395"') + bus(320, 440, 0.6) + P('ahmad', 560, 500, 0.7))
M['u4_l_school8'] = svg(school() + P('boy', 120, 500, 0.75, 'wave', -1) + corner_clock(8))
M['u4_l_alarm'] = svg(bedroom_bg() + P('khalil', 300, 490, 1.05, 'shake', 1, turn=1) + clock(470, 290, 60, 10, bells=True))

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"img": "([^"]+)"', open('../../public/content/b1/b1u04.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill4/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        open(f'{out}/{k}.svg', 'w').write(M[k])
