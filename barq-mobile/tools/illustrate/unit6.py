"""Book 1 Unit 6 (prayer): one illustration for every picture id in public/content/b1/b1u06.json."""
import sys; sys.path.insert(0, '.')
from pray import *  # noqa
from art import bubble, bust, country
from daily import bedroom_bg, school, newspaper, book, tv
from kit import glasses
import unit4
import unit5

M = {}
P = person

# dialogues
M['u6_d1'] = svg(room('street') + P('mustafa', 190, 490, 1.0, 'talk', 1, turn=1) + P('qusay', 450, 490, 1.0, 'stand', -1, turn=-1) + clock(570, 80, 50, 5, bells=True))
M['u6_d2'] = svg(room('living') + P('isam', 190, 490, 1.0, 'talk', 1, turn=1) + P('salih', 450, 490, 1.0, 'stand', -1, turn=-1) + suitcase(310, 470, 0.8))
M['u6_d3'] = svg(living() + P('sadiq', 250, 470, 0.9, 'stand', 1, turn=1) + P('sabir', 480, 490, 1.0, 'point', -1, turn=-1))

# words, dialogue 1
for k in ('dhuhr', 'asr', 'maghrib', 'isha'):
    M[f'u6_w_{k}'] = svg(prayer_sky(k))
M['u6_w_put'] = svg(bedroom_bg() + P('qusay', 230, 490, 1.0, 'shake', 1, turn=1) + '<rect x="330" y="380" width="200" height="20" rx="6" fill="#7A5534"/><rect x="340" y="400" width="14" height="80" fill="#5E3F25"/><rect x="506" y="400" width="14" height="80" fill="#5E3F25"/>'
                    + clock(400, 330, 46, 5, bells=True))
M['u6_w_hears'] = svg(room('living') + P('boy', 300, 490, 1.05, 'wave', -1, turn=-1) + ear_waves(200, 210, -1))
M['u6_w_works'] = svg('<rect width="640" height="480" fill="#1F2A3D"/><rect x="420" y="50" width="160" height="130" fill="#0F1626" stroke="#5A6475" stroke-width="6"/>'
                      '<path d="M520,80 A26,26 0 1 0 540,120 A20,20 0 1 1 520,80 Z" fill="#F3EBD8"/>' + P('qusay', 220, 470, 0.95, 'shake', 1, turn=1)
                      + '<rect x="80" y="380" width="480" height="20" rx="4" fill="#7A5534"/><rect x="270" y="300" width="130" height="80" rx="6" fill="#2A2620"/><rect x="278" y="308" width="114" height="64" fill="#9FC3D8"/>'
                      '<circle cx="470" cy="360" r="20" fill="#FBE7A8"/><path d="M470,340 L470,300" stroke="#9AA3AD" stroke-width="5"/><path d="M450,300 L490,300 L480,280 L460,280 Z" fill="#D4A437"/>')
M['u6_w_can'] = svg(room('living') + P('mahmud', 300, 490, 1.05, 'self', 1) + '<circle cx="500" cy="140" r="60" fill="#FFFFFF"/>' + tick(500, 140, 30))
M['u6_w_night'] = svg(prayer_sky('isha') + "".join(f'<rect x="{x}" y="{y}" width="40" height="{400-y}" fill="#2A3550"/>' + "".join(f'<rect x="{x+8}" y="{yy}" width="8" height="8" fill="#FBE7A8"/>' for yy in range(y + 12, 390, 30))
                                                  for x, y in ((40, 300), (100, 250), (160, 320), (500, 280), (560, 240))))
M['u6_w_beside'] = svg(room('living') + P('ahmad', 230, 490, 1.0, 'point', 1, turn=1) + P('khalil', 400, 490, 1.0, 'stand', -1, turn=-1))
M['u6_w_alarm'] = svg(card() + clock(320, 250, 140, 5, bells=True))

# words, dialogue 2
M['u6_w_makkah'] = svg(arabia('makkah'))
M['u6_w_madinah'] = svg(arabia('madinah'))
M['u6_w_traveller'] = svg(airport() + P('salih', 260, 490, 1.0, 'shake', 1, turn=1) + suitcase(420, 470, 1.1))
M['u6_w_rides'] = svg(SKY + PAVE + bus(380, 420, 0.85, school=False) + P('isam', 120, 500, 0.8, 'point', 1, turn=1))
M['u6_w_haram'] = svg(kaaba_scene())
M['u6_w_nabawi'] = svg(nabawi_scene())
M['u6_w_jumuah'] = svg(musalla() + "".join(P(w, x, 500, 0.62, 'pray') for w, x in (('ali', 110), ('said', 250), ('khalid', 390), ('iqbal', 530))))
M['u6_w_plane'] = svg('<rect width="640" height="480" fill="#9FD0EA"/><ellipse cx="130" cy="380" rx="120" ry="40" fill="#FFFFFF"/><ellipse cx="520" cy="100" rx="100" ry="34" fill="#FFFFFF"/>' + plane(330, 250, 1.0))

# words, dialogue 3
M['u6_w_waits'] = svg(bus_stop() + P('mahmud', 230, 400, 0.85, 'stand', 1, turn=1))
M['u6_w_correct'] = svg(big_tick())
M['u6_w_near'] = svg(mosque_v(0) + P('boy', 140, 500, 0.9, 'point', 1, turn=1))
_mq = mosque_v(0)
M['u6_w_far'] = svg('<rect width="640" height="480" fill="#CFE6F2"/>' + PAVE + '<g transform="translate(420,215) scale(.33)">' + _mq[_mq.find('<rect x="170"'):] + '</g>'
                    + '<path d="M120,440 Q320,400 520,370" stroke="#B9AE9C" stroke-width="20" fill="none"/>' + P('boy', 120, 500, 0.75, 'point', 1, turn=1))
M['u6_w_ill'] = svg(room('living') + P('sick', 320, 490, 1.05, 'self', 1) + thermometer(345, 235) + '<path d="M300,180 Q296,190 300,196" stroke="#6FA8DC" stroke-width="5" fill="none"/>')
M['u6_w_lazy'] = svg(living() + P('sadiq', 260, 460, 0.95, 'stand', 1) + '<rect x="120" y="400" width="300" height="40" rx="14" fill="#4D5B6A"/>'
                     + '<text x="420" y="160" font-family="Figtree" font-weight="700" font-size="44" fill="#8A7A66">z z z</text>')
M['u6_w_going'] = unit4.M['u4_w_goes']
M['u6_w_sorry'] = svg(room('living') + P('khalil', 320, 490, 1.05, 'self', 1, turn=0))

# grammar
for k in range(6):
    M[f'u6_g_m{k+1}'] = svg(mosque_v(k))
M['u6_g_madinah_f'] = svg(nabawi_scene() + P('fatima', 150, 500, 0.85, 'wave', 1, turn=1))
for c, who in (('eg', 'egypt_m'), ('tr', 'turk_f'), ('sy', 'syria_m'), ('pk', 'pak_m')):
    M[f'u6_g_{c}'] = bust(who, land=c)
    M[f'u6_g_map_{c}'] = country(c)
M['u6_g_quran'] = unit4.M['u4_g_mushaf']
M['u6_g_book'] = unit4.M['u4_w_book']
M['u6_g_paper'] = unit4.M['u4_w_paper']
M['u6_g_fruit'] = unit5.M['u5_w_fruit']
M['u6_g_tea'] = unit5.M['u5_w_tea']
M['u6_g_coffee'] = unit5.M['u5_w_coffee']
M['u6_g_water'] = unit5.M['u5_w_water']
M['u6_g_glasses'] = svg(card() + '<g transform="translate(320,240) scale(1.3) translate(-320,-240)">' + glasses() + '</g>')
M['u6_g_school'] = unit4.M['u4_w_school']
M['u6_g_house'] = svg(house())
M['u6_g_musalla'] = svg(musalla())
M['u6_g_flat'] = svg(building(5))
M['u6_g_reads'] = unit4.M['u4_g_quran']
M['u6_g_sweeps'] = unit4.M['u4_w_sweeps']
M['u6_g_washes'] = unit4.M['u4_w_washes']
M['u6_g_dates'] = svg(dining() + P('sabir', 320, 400, 0.9, 'shake', 1) + table_front(330) + DISH['dates'](320, 338, 0.5) + DISH['tea'](460, 338, 0.55))
M['u6_g_tv'] = unit4.M['u4_w_watches']
M['u6_g_wake5'] = svg(sleeper('boy', awake=True) + corner_clock(5))
M['u6_g_wake7'] = svg(sleeper('boy', awake=True) + corner_clock(7))
M['u6_g_prays'] = unit4.M['u4_g_prays']
M['u6_g_car'] = unit4.M['u4_w_car']
M['u6_g_bus'] = unit4.M['u4_w_bus']
for n in range(1, 11):
    M[f'u6_g_place{n}'] = svg(runners10(n))
for n in range(6, 11):
    M[f'u6_g_run{n}'] = svg(runner_bib(n))

# speaking: praying in different places
M['u6_s_flat'] = svg(WALL + floor() + '<rect x="400" y="80" width="160" height="150" rx="6" fill="#2A3550" stroke="#FFFFFF" stroke-width="8"/>'
                     + '<rect x="200" y="420" width="240" height="50" rx="6" fill="#8C2F39"/>' + P('qusay', 320, 470, 0.95, 'pray'))
M['u6_s_school'] = svg('<rect width="640" height="480" fill="#E9E1CF"/>' + floor() + '<rect x="60" y="70" width="240" height="140" rx="6" fill="#2F4A3A" stroke="#7A5534" stroke-width="8"/>'
                       + '<rect x="200" y="420" width="240" height="50" rx="6" fill="#2E5E8C"/>' + P('student_m', 320, 470, 0.95, 'pray'))
M['u6_s_room'] = svg(bedroom_bg() + '<rect x="200" y="420" width="240" height="50" rx="6" fill="#2E7D6B"/>' + P('ahmad', 320, 470, 0.95, 'pray'))
M['u6_s_home'] = svg(living() + '<rect x="200" y="420" width="240" height="50" rx="6" fill="#8C2F39"/>' + P('khalil', 320, 470, 0.95, 'pray'))

# reading
M['u6_r_salman'] = svg(kaaba_scene() + P('salman', 110, 500, 0.75, 'wave', 1, turn=1))

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"img": "([^"]+)"', open('../../public/content/b1/b1u06.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill6/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        open(f'{out}/{k}.svg', 'w').write(M[k])
