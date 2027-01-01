"""Book 1 Unit 2 (family): one illustration for every picture id in public/content/b1/b1u02.json."""
import sys; sys.path.insert(0, '.')
from kit import *  # noqa
from art import two, one, bust, bubble, icon_bubble, label

M = {}
P = person

# dialogues
M['u2_photo'] = svg(room('living') + frame_family(250, 60, 150, 110) + P('khalil', 160, 490, 1.0, 'point', 1, turn=1) + P('said', 480, 490, 1.0, 'stand', -1, turn=-1))
M['u2_tree'] = svg(family_tree_names())
M['u2_d3'] = svg(room('living') + P('grandpa', 190, 490, 1.05, 'talk', 1, turn=1) + P('mother', 450, 490, 1.05, 'stand', -1, turn=-1) + icon_bubble(60, 26, 'from'))

# family words (busts)
M['u2_w_grandpa'] = bust('grandpa', 'living')
M['u2_w_grandma'] = bust('grandma', 'living')
M['u2_w_father'] = bust('father', 'living')
M['u2_w_mother'] = bust('mother', 'living')
M['u2_w_uncle'] = bust('uncle', 'living')
M['u2_w_aunt'] = bust('aunt', 'living')
M['u2_w_son'] = svg(room('living') + P('boy', 320, 560, 1.2))
M['u2_w_daughter'] = svg(room('living') + P('girl', 320, 560, 1.2))
M['u2_w_student'] = bust('teen', 'class')
M['u2_w_teacher_f'] = one('teacher_f', 'point', 'class')
M['u2_w_doctor_f'] = bust('doctor_f', 'clinic')
M['u2_w_family'] = svg(room('living') + P('father', 150, 490, 0.95, 'stand', 1, turn=1) + P('mother', 490, 490, 0.95, 'stand', -1, turn=-1)
                       + P('boy', 270, 500, 0.7, 'stand', 1) + P('girl', 370, 500, 0.7, 'stand', -1))
M['u2_w_children'] = svg(room('class') + P('boy', 170, 500, 0.75, 'wave', -1) + P('girl', 320, 500, 0.75) + P('teen', 470, 500, 0.8, 'wave', 1))
M['u2_w_picture'] = svg('<rect width="640" height="480" fill="#EFE6D4"/>' + frame_landscape(150, 90, 340, 260))
M['u2_w_tree'] = svg(tree())

# home, mosque, things
M['u2_w_mosque'] = svg(mosque())
M['u2_w_musalla'] = svg(musalla())
M['u2_w_quran'] = svg(card() + quran(320, 250, 1.3))
M['u2_w_glasses'] = svg(glasses())
M['u2_w_coat'] = svg(coat())
M['u2_w_room'] = svg(room('living'))
M['u2_w_bathroom'] = svg(bathroom())
M['u2_w_adhan'] = svg(adhan())
M['u2_w_fajr'] = svg(adhan(dark=True))
M['u2_w_letsgo'] = svg(room('living') + P('father', 200, 490, 1.0, 'wave', 1, turn=1) + P('boy', 430, 500, 0.75, 'stand', -1, turn=-1)
                       + '<rect x="540" y="150" width="90" height="250" rx="6" fill="#7A5534"/><circle cx="556" cy="280" r="6" fill="#D4A437"/>')
M['u2_w_wudu'] = svg(sink_scene('said'))
M['u2_w_reads'] = svg(room('living') + P('teen', 320, 490, 1.1, 'hold'))
M['u2_w_prays'] = svg(musalla() + P('worshipper', 320, 490, 1.1, 'pray'))

# grammar / speaking extras
M['u2_g_salih_mosque'] = svg(musalla() + P('imam', 320, 490, 1.1, 'pray'))
M['u2_g_saliha_musalla'] = svg(musalla() + P('woman_white', 200, 490, 0.95, 'pray') + P('woman_white', 440, 490, 0.95, 'pray'))
M['u2_g_sharifa_wudu'] = svg(sink_scene('fatima', -1))
M['u2_g_fatima_prays'] = svg(musalla() + P('woman_white', 320, 490, 1.1, 'pray'))
M['u2_g_zaynab_reads'] = svg(room('living') + P('khadija', 320, 490, 1.1, 'hold'))
M['u2_g_adil_reads'] = svg(musalla() + P('student_m', 320, 490, 1.1, 'hold'))
M['u2_g_uncle_teacher'] = one('teacher', 'point', 'class')
M['u2_g_friend_teacher'] = one('mahmud', 'point', 'class')
M['u2_g_grandpa_doctor'] = bust('doctor_m', 'clinic')
M['u2_g_sister_doctor'] = bust('doctor_f', 'clinic')
M['u2_g_engineer_m'] = bust('engineer', 'site')
M['u2_g_engineer_f'] = bust('engineer_f', 'site')
M['u2_g_sister'] = bust('sister', 'living')
M['u2_g_brother'] = bust('brother', 'living')
M['u2_g_friend'] = bust('friend', 'street')
M['u2_g_man_sits'] = svg(room('living') + P('ahmad', 320, 490, 1.1, 'hold'))
M['u2_g_tv'] = svg(room('living') + '<rect x="180" y="200" width="280" height="170" rx="10" fill="#151515"/><rect x="192" y="212" width="256" height="146" fill="#3E6E9E"/>'
                   '<path d="M192,358 L260,280 L320,330 L380,260 L448,330 L448,358 Z" fill="#7FA36B"/><rect x="290" y="370" width="60" height="30" fill="#2A2620"/>')

# listening scenes
M['u2_l_women'] = svg(room('office') + P('fatima', 140, 490, 0.9, 'talk', 1, turn=1) + P('khadija', 320, 490, 0.9, 'stand', 1, turn=-1) + P('friend_f', 500, 490, 0.9, 'stand', -1, turn=-1))
M['u2_l_men'] = svg(room('office') + P('said', 140, 490, 0.9, 'point', 1, turn=1) + P('mahmud', 320, 490, 0.9, 'stand', 1, turn=-1) + P('anwar', 500, 490, 0.9, 'stand', -1, turn=-1))
M['u2_l_father'] = svg(room('living') + P('teen', 470, 470, 0.75, 'hold', -1) + P('grandpa', 200, 490, 1.05, 'talk', 1, turn=1))
M['u2_l_musalla'] = svg(musalla() + "".join(P('woman_white', x, 500, 0.7, 'pray') for x in (120, 240, 360, 480)))

if __name__ == '__main__':
    import json, os, re
    used = set(re.findall(r'"img": "([^"]+)"', open('../../public/content/b1/b1u02.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill2/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        open(f'{out}/{k}.svg', 'w').write(M[k])
