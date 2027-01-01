"""Book 1 Unit 3 (housing): one illustration for every picture id in public/content/b1/b1u03.json."""
import sys; sys.path.insert(0, '.')
from home import *  # noqa
from art import bubble, icon_bubble, label

M = {}
P = person

# dialogues
M['u3_d1'] = svg(district() + P('ahmad', 190, 490, 1.0, 'talk', 1, turn=1) + P('said', 450, 490, 1.0, 'stand', -1, turn=-1))
M['u3_d2'] = svg(WALL + floor() + door(open_=True, x=420) + P('khalil', 170, 490, 1.0, 'talk', 1, turn=1) + P('muhammad', 360, 490, 1.0, 'point', 1, turn=-1))
M['u3_d3'] = svg(shop() + sofa(320, 400, 0.55) + P('mahmud', 130, 490, 0.95, 'talk', 1, turn=1) + P('khalid', 510, 490, 0.95, 'stand', -1, turn=-1))

# words
M['u3_w_house'] = svg(house())
M['u3_w_flat'] = svg(building(5))
M['u3_w_number'] = svg(WALL + door(x=120) + '<rect x="380" y="120" width="200" height="150" rx="16" fill="#1E3A5F" stroke="#FFFFFF" stroke-width="6"/>'
                      '<text x="480" y="235" text-anchor="middle" font-family="Noto Naskh Arabic" font-weight="700" font-size="110" fill="#FFFFFF">٩</text>')
M['u3_w_district'] = svg(district())
M['u3_w_lives'] = svg(house() + P('ali', 160, 490, 0.85, 'wave', -1))
M['u3_w_no'] = svg(room('living') + P('fatima', 320, 560, 1.3, 'stand', 1)
                   + '<circle cx="520" cy="110" r="64" fill="#FFFFFF" stroke="#C8323C" stroke-width="10"/><path d="M484,74 L556,146 M556,74 L484,146" stroke="#C8323C" stroke-width="14" stroke-linecap="round"/>')
M['u3_w_airport'] = svg(airport())
M['u3_w_university'] = svg(university())
M['u3_w_floor'] = svg(building(5, mark=3))
M['u3_w_beautiful'] = svg(living() + sparkle(120, 60) + sparkle(560, 260, 14) + sparkle(380, 40, 12))
M['u3_w_rooms'] = svg(corridor())
M['u3_w_please'] = svg(WALL + floor() + door(open_=True, x=360) + P('muhammad', 230, 490, 1.05, 'point', 1, turn=1))
M['u3_w_viewing'] = svg(living() + P('khalil', 120, 500, 0.9, 'point', 1, turn=1))
M['u3_w_iwant'] = svg(room('office') + P('khalil', 250, 490, 1.05, 'talk', 1, turn=1)
                      + '<rect x="390" y="40" width="220" height="190" rx="26" fill="#FFFFFF" stroke="#D4A437" stroke-width="4"/>'
                      + '<g transform="translate(372,20) scale(0.4)">' + building(5, bg=False) + '</g>')
M['u3_w_fifth'] = svg(building(5, mark=5))
M['u3_w_enters'] = svg(WALL + floor() + door(open_=True, x=300) + P('ahmad', 330, 490, 0.95, 'stand', 1, turn=1))
M['u3_w_door'] = svg(WALL + floor() + door())
M['u3_w_kitchen'] = svg(kitchen())
M['u3_w_bedroom'] = svg(bedroom())
M['u3_w_living'] = svg(living())
M['u3_w_furniture'] = svg(furniture())
M['u3_w_curtain'] = svg(WALL + floor() + curtain())
M['u3_w_armchair'] = svg(card() + armchair(320, 420, 1.2))
M['u3_w_rug'] = svg(card("#E8DCC4") + rug(320, 250, 460, 260))
M['u3_w_bed'] = svg(card() + bed(320, 400, 1.1))
M['u3_w_fridge'] = svg(card() + fridge(320, 430, 1.15))
M['u3_w_heater'] = svg('<rect width="640" height="480" fill="#E6EEF0"/>' + heater(320, 70, 1.15))
M['u3_w_oven'] = svg(card() + oven(320, 360, 1.3))
M['u3_w_mirror'] = svg(card() + mirror(320, 250, 1.2))
M['u3_w_seller'] = svg(shop() + P('khalid', 320, 490, 1.1, 'point', 1, turn=1))
M['u3_w_buyer'] = svg(shop() + P('mahmud', 320, 490, 1.1, 'talk', -1, turn=-1))

# grammar / listening / reading
M['u3_g_building'] = svg(building(7))
for _n in range(1, 8):
    M[f'u3_g_f{_n}'] = svg(building(7 if _n > 5 else 5, mark=_n))
M['u3_g_building3'] = svg(building(4, mark=1))
M['u3_g_bathroom'] = svg(bathroom_full())
M['u3_l_sign'] = svg(street_sign())
M['u3_l_show'] = svg(WALL + floor() + door(open_=True, x=430) + P('khalid', 170, 490, 0.95, 'point', 1, turn=1) + P('khalil', 360, 490, 0.95, 'stand', 1, turn=1))
M['u3_l_door8'] = svg(WALL + floor() + door('٨', x=180))
M['u3_l_house7'] = svg(house('٧'))
M['u3_l_key4'] = svg(WALL + floor() + door('٤', open_=True, x=150) + P('said', 470, 490, 0.95, 'hold', -1, turn=-1)
                     + '<g transform="translate(330,160) rotate(-20)"><circle cx="0" cy="0" r="22" fill="none" stroke="#D4A437" stroke-width="9"/>'
                       '<rect x="18" y="-5" width="70" height="10" fill="#D4A437"/><rect x="70" y="5" width="8" height="16" fill="#D4A437"/><rect x="54" y="5" width="8" height="12" fill="#D4A437"/></g>')
M['u3_l_door3'] = svg(WALL + floor() + door('٣', x=180, colour="#7FA36B"))
M['u3_l_plan'] = svg(plan())
M['u3_r_ahmad'] = svg(living() + P('ahmad', 470, 500, 0.85, 'wave', 1, turn=-1))

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"img": "([^"]+)"', open('../../public/content/b1/b1u03.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill3/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        open(f'{out}/{k}.svg', 'w').write(M[k])
