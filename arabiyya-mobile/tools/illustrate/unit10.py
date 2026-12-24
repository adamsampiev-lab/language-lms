"""Book 1 Unit 10 (weather): one illustration for every picture id in public/content/b1/b1u10.json."""
import sys; sys.path.insert(0, '.')
from weather import *  # noqa
from weather import T_
from daily import book, newspaper, clock
from home import kitchen, bedroom, building, rug as rug_shape
from study import classroom

M = {}

# dialogues
M['u10_d1'] = svg(room('living') + rain(30, 7, 400, 570, 70, 220) + P('wife', 200, 500, 1.0, 'talk', 1, turn=1) + P('husband', 440, 500, 1.0, 'stand', -1, turn=-1)
                  + "".join(f'<path d="M{x},{y} q-6,12 0,16 q6,-4 0,-16 Z" fill="#7FA9CC"/>' for x, y in ((420, 330), (470, 380), (440, 420))))
M['u10_d2'] = split(speaks('hassan'), speaks('badr'), "لَنْدَن", "الرِّياض")
M['u10_d3'] = svg(sky("#9FD2F0") + cloud(520, 80, 0.8) + dunes() + P('khalid10', 200, 500, 1.0, 'talk', 1, turn=1) + P('hazim', 440, 500, 1.0, 'stand', -1, turn=-1))

# seasons and weather words
for k in ("spring", "summer", "autumn", "winter"):
    M[f'u10_w_{k}'] = season(k)
M['u10_w_rains'] = rains()
M['u10_w_sky'] = svg(sky("#6FA8DC", "#CFE6F2") + cloud(140, 120, 1.0) + cloud(420, 90, 1.2) + cloud(300, 300, 0.9) + cloud(560, 330, 0.7))
M['u10_w_warm'] = warm()
M['u10_w_wet'] = wet()
M['u10_w_goesout'] = goes_out()
M['u10_w_outside'] = outside()
M['u10_w_market'] = mall()
M['u10_w_weather'] = weather_icon()
M['u10_w_tomorrow'] = timeline()
M['u10_w_stays'] = stays()
M['u10_w_umbrella'] = svg(card() + umbrella(320, 220, 1.2, "#1E1A17", True))
M['u10_w_left'] = left_behind()
M['u10_w_hot'] = hot()
M['u10_w_cold'] = cold()
M['u10_w_mild'] = mild()
M['u10_w_speaks'] = speaks('hassan')
M['u10_w_temp'] = temp()
M['u10_w_belowzero'] = below_zero()
M['u10_w_spends'] = spends()
M['u10_w_comes'] = comes()
M['u10_w_brings'] = brings()
M['u10_w_tent'] = tent_scene()
M['u10_w_beach'] = beach_scene()
M['u10_w_desert'] = desert()
M['u10_w_coldn'] = coldn()
M['u10_w_heat'] = heat()
M['u10_w_tea'] = svg(card() + tea(320, 360, 1.6))
M['u10_w_fish'] = svg(card() + fish_plate(320, 300, 1.1))
M['u10_w_chicken'] = svg(card() + chicken_plate(320, 300, 1.1))
M['u10_w_bus'] = svg(SKY + PAVE + bus(320, 430, 1.1))
M['u10_w_car'] = svg(SKY + PAVE + car(320, 440, 1.2))

# prepositions and car
for k in ("in", "on", "under", "front", "behind", "right", "left"):
    M[f'u10_p_{k}'] = prep(k)
for k in ("father", "son", "daughter", "mother", "tree", "house"):
    M[f'u10_g_car_{k}'] = car_scene(k)
M['u10_g_calendar'] = calendar_set()

# pairs for "I'll bring X and Y"
M['u10_g_book_dict'] = pair(book(200, 250, 0.8, "#C8323C"), textbook(460, 250, "مُعْجَم", "#2E5E8C", "", 0.8))
M['u10_g_food_drink'] = pair(chicken_plate(220, 300, 0.75), glass(480, 340, 1.0, "#F09A28", .8))
M['u10_g_tv_pc'] = pair(tv(200, 230, 0.7), laptop(470, 300, 0.7))
M['u10_g_dates_grapes'] = pair(dates(200, 320, 0.9), grapes(470, 250, 1.1))
M['u10_g_tea_coffee'] = pair(tea(200, 340, 1.1), coffee(470, 330, 0.9))
M['u10_g_fish_chicken'] = pair(fish_plate(190, 290, 0.75), chicken_plate(470, 290, 0.75))
M['u10_g_water'] = svg(card() + glass(320, 370, 1.6, "#BFE0F0", .75))

# places
PLACE = {"uni": lambda: svg(university()), "lab": lambda: svg(lab()), "library": lambda: svg(shelves()), "company": lambda: svg(company()),
         "school": lambda: svg(school()), "college": lambda: svg(college("كُلِّيَّةُ التَّرْبِيَةِ")),
         "flat": lambda: svg(building(5, None, None, True)), "bedroom": lambda: svg(bedroom()), "living": lambda: svg(room('living')),
         "class": lambda: svg(classroom("أ ب ت")), "house": lambda: car_scene("house"), "desert": desert, "kitchen": lambda: svg(kitchen())}
for k in ("uni", "lab", "library", "company", "school", "college"):
    M[f'u10_g_{k}'] = PLACE[k]()

# "where is X? I left it in Y"
OBJ = {
    "book": svg(card() + book(320, 250, 1.2, "#C8323C")), "alarm": alarm("#C8323C"), "dict": dictionary(False), "pen": svg(card() + pen(320, 250, 1.0, "#1E1A17")),
    "notebook": svg(card() + notebook(320, 250, 1.1, "#E8B92E")), "thobe": svg(card() + thobe(320, 250, 1.0, "#BFDDEB")),
    "paper": svg(card() + newspaper(320, 240, 1.0)), "clock": svg(card() + clock(320, 240, 170, 3, 0)),
    "photo": svg(card() + '<rect x="160" y="110" width="320" height="260" rx="10" fill="#7A5534"/><rect x="180" y="130" width="280" height="220" fill="#E98A2B"/>'
                 + bare_tree(320, 350, 0.6, "#2A1E14") + sun(400, 200, 30, False)),
    "rug": svg(card() + '<rect x="130" y="130" width="380" height="240" rx="8" fill="#9C2F2F"/><rect x="160" y="160" width="320" height="180" fill="none" stroke="#E8C266" stroke-width="10"/>'
               '<path d="M320,190 L400,250 L320,310 L240,250 Z" fill="#1F2A3D" stroke="#E8C266" stroke-width="6"/>'
               + "".join(f'<line x1="{x}" y1="370" x2="{x}" y2="395" stroke="#E8C266" stroke-width="4"/>' for x in range(140, 510, 20))),
    "fruit": svg(card() + fruit_basket(320, 330, 1.2)), "coffee": svg(card() + coffee(320, 330, 1.2)),
}
WHERE = {"book": "school", "alarm": "bedroom", "dict": "class", "pen": "lab", "notebook": "school", "thobe": "flat",
         "paper": "living", "clock": "college", "photo": "house", "rug": "desert", "fruit": "kitchen", "coffee": "kitchen"}
for k, place in WHERE.items():
    M[f'u10_l_{k}'] = split(OBJ[k], PLACE[place]())
M['u10_w_coffee'] = OBJ['coffee']
M['u10_w_fruit'] = OBJ['fruit']

# cities (thermometer badge)
for k in ("london", "riyadh", "makkah", "madina", "damascus", "algiers", "tunis", "cairo", "jordan", "niger", "khartoum", "pakistan"):
    M[f'u10_t_{k}'] = city(k)

# family
M['u10_f_friend'] = bust('friend')
M['u10_f_grandma'] = bust('grandma')
M['u10_f_grandpa'] = bust('grandpa')
M['u10_f_son'] = bust('kid_b1')
M['u10_f_daughter'] = bust('kid_g1')
M['u10_f_wife'] = bust('wife')

# colours
M['u10_c_thobe_white'] = svg(card() + thobe(320, 250, 1.0, "#FFFFFF"))
M['u10_c_shirt_red'] = svg(card() + shirt(320, 250, 1.1, "#C8323C"))
M['u10_c_coat_black'] = coat_c("#1E1A17", True)
M['u10_c_cucumber'] = svg(card() + cucumber(300, 230, 1.2, -18) + cucumber(340, 320, 1.1, 8))
M['u10_c_onion'] = svg(card() + onion(250, 270, 1.3).replace("#B86A3C", "#E2B23A").replace("#8E4A26", "#B8862A") + onion(430, 310, 0.9).replace("#B86A3C", "#E2B23A").replace("#8E4A26", "#B8862A"))
M['u10_c_house'] = svg(SKY + '<rect y="380" width="640" height="100" fill="#C9B18A"/><rect x="140" y="160" width="360" height="220" fill="#E8B92E"/><polygon points="120,170 320,80 520,170" fill="#B2453B"/>'
                       '<rect x="290" y="270" width="60" height="110" fill="#7A5534"/><rect x="180" y="210" width="70" height="60" fill="#BFDDEB"/><rect x="390" y="210" width="70" height="60" fill="#BFDDEB"/>' + leafy_tree(570, 400, 0.6))

# reading
M['u10_r_hazim'] = svg(season('spring').replace('</svg>', '')[season('spring').find('>') + 1:] + tent(250, 420, 0.7) + P('hazim', 480, 520, 0.8, 'hold', -1))
M['u10_r_ibrahim'] = svg(room('living') + '<rect x="400" y="70" width="170" height="150" fill="#9AA7B4"/>' + rain(20, 2, 405, 565, 75, 200)
                         + P('ibrahim' if 'ibrahim' in CAST else 'father', 260, 500, 1.0, 'hold', 1))
M['u10_r_malik'] = svg(sky("#9FD2F0") + sun(110, 90, 40) + '<rect y="390" width="640" height="90" fill="#9AA3AD"/>' + plane(380, 170, 0.6)
                       + P('malik', 160, 520, 0.8, 'wave', 1, turn=1) + P('mother', 280, 520, 0.75, 'stand', 1, turn=1) + suitcase(380, 470, 0.9))
M['u10_r_salih'] = svg(season('winter')[season('winter').find('>') + 1:season('winter').rfind('</svg>')] + P('salih', 320, 540, 1.0, 'stand', 1))
M['u10_r_umar'] = svg(sky("#9AA7B4", "#C6CFD7") + '<rect y="400" width="640" height="80" fill="#C9B18A"/>' + leafy_tree(200, 420, 0.95) + rain(50, 6)
                      + P('friend', 200, 520, 0.8, 'stand', 1, turn=1) + umbrella(382, 225, 0.9, "#2E5E8C") + P('umar', 460, 520, 0.85, 'grip', -1, turn=-1))

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"(u10_[a-z0-9_]+)"', open('../../public/content/b1/b1u10.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill10/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
