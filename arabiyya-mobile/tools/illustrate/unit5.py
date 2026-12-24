"""Book 1 Unit 5 (food and drink): one illustration for every picture id in public/content/b1/b1u05.json."""
import sys; sys.path.insert(0, '.')
from food import *  # noqa
from art import bubble
import unit4

M = {}
import art
P = person


def holding(who, x, base, s, face, thing):
    """Person with one arm stretched forward ('shake'), with `thing(hx, hy)` drawn at the hand."""
    p = CAST[who]
    sh = (62 if p["g"] == "m" else 54) + p.get("wide", 0)
    hx = x + face * (sh - 6 + 94) * s
    hy = base - 112 * s
    if art.LOOK == 3:      # the open palm
        hx = x + face * 176 * s
    return P(who, x, base, s, 'shake', face) + thing(hx, hy)


def at_table(people, dishes, bg=None, y=330):
    """People seen behind a table (front view), dishes on top. people: [(who, x, pose, face, turn)]."""
    g = bg if bg is not None else dining()
    for who, x, pose, face, turn in people:
        g += P(who, x, y + 70, 0.9, pose, face, turn=turn)
    g += table_front(y)
    pos = {1: [320], 2: [220, 420], 3: [150, 320, 490], 4: [110, 250, 390, 530], 5: [90, 205, 320, 435, 550]}[len(dishes)] if dishes else []
    for k, x in zip(dishes, pos):
        big = 1.0 if len(dishes) <= 3 else 0.8
        g += DISH[k](x, y + 8, (0.5 if k not in ("tea", "coffee", "water", "milk", "juice") else 0.55) * big)
    return g


def sky_icon(kind, x=70, y=70):
    if kind == "sunrise":
        return f'<path d="M{x-44},{y+10} A44,44 0 0 1 {x+44},{y+10} Z" fill="#F2A33A"/><rect x="{x-56}" y="{y+10}" width="112" height="6" fill="#C9783B"/>'
    if kind == "sun":
        return f'<circle cx="{x}" cy="{y}" r="34" fill="#F2C230"/>' + "".join(
            f'<line x1="{x}" y1="{y-44}" x2="{x}" y2="{y-58}" stroke="#F2C230" stroke-width="6" stroke-linecap="round" transform="rotate({a},{x},{y})"/>' for a in range(0, 360, 45))
    return f'<path d="M{x+10},{y-34} A34,34 0 1 0 {x+26},{y+22} A28,28 0 1 1 {x+10},{y-34} Z" fill="#D4A437"/>'


def night_bg():
    return dining().replace('fill="#CFE3EE" opacity=".6"', 'fill="#1F2A3D" opacity=".9"')


def tea_vs_coffee():
    return ('<rect x="380" y="40" width="230" height="150" rx="30" fill="#FFFFFF" stroke="#D4A437" stroke-width="4"/>'
            '<path d="M420,186 L400,220 L446,188 Z" fill="#FFFFFF" stroke="#D4A437" stroke-width="4"/>'
            + tea(445, 160, 0.55) + coffee(555, 160, 0.45) + cross(555, 130, 34))


def plate_in_hand(dish):
    return lambda hx, hy: DISH[dish](hx, hy + 4, 0.28)


def cup_in_hand(hx, hy):
    return cup_small(hx, hy - 6, 1.1)


# dialogues
M['u5_d1'] = svg(room('street') + P('qasim', 190, 490, 1.0, 'talk', 1, turn=1) + P('salim', 450, 490, 1.0, 'stand', -1, turn=-1))
M['u5_d2'] = svg(cabin() + seat(420, 420) + P('passenger_f', 420, 470, 0.85, 'talk', -1, turn=-1) + tray(420, 380, 170, ("fish", "rice", "water"))
                 + trolley(110, 440, ("grapes", "dates")) + P('hostess', 220, 490, 0.95, 'point', 1, turn=1))
M['u5_d3'] = svg(at_table([('husband', 200, 'talk', 1, 1), ('wife', 440, 'point', -1, -1)], ["fish", "meat", "rice", "salad", "fruit"]))

# words
M['u5_w_fruit'] = svg(card() + fruit_basket(320, 370, 1.15))
M['u5_w_rice'] = svg(card() + rice(320, 340, 1.2))
M['u5_w_fish'] = svg(card() + fish_plate(320, 320, 1.1))
M['u5_w_bread'] = svg(card() + bread(320, 300, 1.2))
M['u5_w_eats'] = svg(at_table([('ahmad', 320, 'shake', 1, 0)], ["chicken"]))
M['u5_w_restaurant'] = svg(restaurant() + P('waiter', 440, 490, 0.95, 'stand', -1, turn=-1) + menu(380, 360, 0.9) + table_front(400, "#FBF8EE")
                           + DISH['tea'](200, 410, 0.4) + DISH['coffee'](280, 410, 0.35))
M['u5_w_breakfast'] = svg(at_table([], ["tea", "bread", "dates"]) + sky_icon("sunrise", 330, 120))
M['u5_w_lunch'] = svg(at_table([], ["fish", "rice", "salad"]) + sky_icon("sun", 320, 120))
M['u5_w_dinner'] = svg(at_table([], ["chicken", "bread", "milk"], bg=night_bg()) + sky_icon("moon", 320, 120))
M['u5_w_meals'] = svg(card() + "".join(
    f'<rect x="{x-92}" y="70" width="184" height="330" rx="24" fill="#FFFFFF"/>' + sky_icon(k, x, 140) + DISH[d](x, 320, 0.5)
    for x, k, d in ((110, "sunrise", "bread"), (320, "sun", "fish"), (530, "moon", "chicken"))))
M['u5_w_meal'] = svg(card() + chicken_plate(320, 330, 1.05))
M['u5_w_weight'] = svg(card() + scale_dial(60, 320, 300, 1.3) + kg_tag("الوَزْنُ", 320, 110))
M['u5_w_little'] = svg(card() + plate(320, 330, 1.4) + '<ellipse cx="320" cy="316" rx="26" ry="14" fill="#6A3216"/><ellipse cx="314" cy="310" rx="10" ry="4" fill="#9A5A32"/>')
M['u5_w_many'] = svg(card() + plate(320, 380, 2.2) + rice(220, 330, 0.6) + chicken(420, 310, 0.6) + fish(250, 380, 0.55) + meat(420, 390, 0.5)
                     + bread(320, 260, 0.45) + tomato(140, 380) + tomato(500, 380))
M['u5_w_100kg'] = svg(card() + scale_dial(100, 320, 300, 1.3) + kg_tag("١٠٠ كيلو", 320, 110))
M['u5_w_fat'] = svg(room('living') + P('fatman', 320, 490, 1.05, 'stand', 1))
M['u5_w_thin'] = svg(room('living') + P('thinman', 320, 490, 1.05, 'stand', 1))
M['u5_w_water'] = svg(card() + water(320, 380, 1.4))
M['u5_w_coffee'] = svg(card() + coffee(320, 340, 1.3))
M['u5_w_tea'] = svg(card() + tea(320, 380, 1.5))
M['u5_w_milk'] = svg(card() + milk(320, 380, 1.4))
M['u5_w_drink'] = svg(card() + tea(170, 380, 1.0) + juice(320, 390, 1.0) + coffee(480, 380, 0.75))
M['u5_w_dates'] = svg(card() + dates(320, 330, 1.25))
M['u5_w_grapes'] = svg(card() + grapes(230, 270, 1.3, "#6B2E6B") + grapes(420, 290, 1.2, "#8DBA3A"))
M['u5_w_food'] = svg(card() + fish_plate(190, 250, 0.7) + chicken_plate(450, 250, 0.7) + rice(200, 420, 0.6) + bread(450, 420, 0.55))
M['u5_w_orders'] = svg(restaurant() + table_front(400) + P('khalil', 180, 470, 0.9, 'talk', 1, turn=1) + table_front(400)
                       + P('waiter', 470, 490, 0.95, 'stand', -1, turn=-1) + menu(410, 370, 0.9) + bubble(220, 120, "السَّمَكَ مِنْ فَضْلِكَ", 250, -1))
M['u5_w_drinks'] = svg(room('living') + P(dict(CAST['ahmad'], cup="#FBF8EE"), 320, 490, 1.05, 'drink', 1))
M['u5_w_guests'] = svg(living() + P('grandpa_f', 170, 470, 0.8, 'talk', 1, turn=1) + P('mother', 320, 470, 0.8, 'stand', 1) + P('uncle', 470, 470, 0.8, 'stand', -1, turn=-1))
M['u5_w_hungry'] = svg(room('living') + P('husband', 300, 490, 1.05, 'self', 1)
                       + '<rect x="400" y="60" width="200" height="150" rx="40" fill="#FFFFFF" stroke="#D4A437" stroke-width="4"/><circle cx="392" cy="230" r="12" fill="#FFFFFF" stroke="#D4A437" stroke-width="4"/><circle cx="370" cy="256" r="7" fill="#FFFFFF" stroke="#D4A437" stroke-width="3"/>'
                       + chicken_plate(500, 170, 0.55))
M['u5_w_table'] = svg(at_table([], ["fish", "chicken", "rice", "salad", "fruit"]))
M['u5_w_salad'] = svg(card() + salad(320, 330, 1.25))
M['u5_w_sits'] = svg(dining() + chair_back(320, 400) + P('ahmad', 320, 450, 0.95, 'stand', 1) + '<rect x="230" y="400" width="180" height="26" rx="8" fill="#5E3F25"/><rect x="246" y="426" width="14" height="54" fill="#5E3F25"/><rect x="380" y="426" width="14" height="54" fill="#5E3F25"/>')
M['u5_w_wife'] = svg(room('living') + P('wife', 320, 490, 1.05, 'stand', 1))
M['u5_w_husband'] = svg(room('living') + P('husband', 320, 490, 1.05, 'stand', 1))
M['u5_w_chicken'] = svg(card() + chicken_plate(320, 340, 1.1))
M['u5_w_meat'] = svg(card() + meat_plate(320, 340, 1.1))
for k in ('washes', 'sweeps', 'paper'):
    M[f'u5_w_{k}'] = unit4.M[f'u4_w_{k}']
M['u5_w_tv'] = unit4.M['u4_w_watches']

# grammar
for i in range(1, 6):
    M[f'u5_g_race{i}'] = svg(runners(i))

# listening
M['u5_l_eatfish'] = svg(at_table([('said', 320, 'shake', 1, 0)], ["fish"]))
M['u5_l_juice'] = svg(card() + juice(230, 390, 1.2) + milk(410, 390, 1.2))
M['u5_l_ordertea'] = svg(restaurant() + P('khalil', 200, 490, 1.0, 'talk', 1, turn=1) + tea_vs_coffee())
M['u5_l_att_grapes'] = svg(cabin() + seat(470, 420) + P('anwar', 470, 470, 0.85, 'stand', -1, turn=-1)
                           + holding('hostess', 220, 490, 0.95, 1, plate_in_hand("grapes")))
M['u5_l_att_fish'] = svg(cabin() + seat(470, 420) + P('passenger_f', 470, 470, 0.85, 'stand', -1, turn=-1)
                         + trolley(90, 440, ("salad",)) + holding('hostess', 220, 490, 0.95, 1, plate_in_hand("fish")))
M['u5_l_men_fruit'] = svg(at_table([('ali', 200, 'talk', 1, 1), ('said', 440, 'stand', -1, -1)], ["fruit", "grapes"]))
M['u5_l_rest_chicken'] = svg(at_table([('khalil', 200, 'shake', 1, 1), ('anwar', 440, 'shake', -1, -1)], ["chicken", "rice", "chicken"], bg=restaurant()))
M['u5_l_famsit'] = svg(living() + P('dad', 170, 470, 0.8, 'talk', 1, turn=1) + P('mother', 320, 470, 0.8, 'stand', 1) + P('boy', 460, 490, 0.65, 'stand', -1, turn=-1))
M['u5_l_cup'] = svg(room('living') + holding('adil', 300, 490, 1.05, 1, cup_in_hand))
M['u5_l_sips'] = svg(room('living') + P(dict(CAST['adil'], cup="#6A3A1E"), 320, 490, 1.05, 'drink', 1))
M['u5_l_serve_chicken'] = svg(dining() + holding('mother', 250, 490, 1.0, 1, plate_in_hand("chicken")))
M['u5_l_serve_meat'] = svg(dining() + holding('mother', 250, 490, 1.0, 1, plate_in_hand("meat")))
M['u5_l_she_milk'] = svg(room('living') + P(dict(CAST['fatima'], cup="#FBF8EE"), 320, 490, 1.05, 'drink', 1))

# reading
M['u5_r_juice'] = svg(SKY + PAVE + P(dict(CAST['tahir'], cup="#7B2D6B"), 320, 490, 1.05, 'drink', 1))
M['u5_r_zaynab_fish'] = svg(at_table([('zaynab', 320, 'shake', 1, 0)], ["fish"]))
M['u5_r_zaynab'] = svg(room('living') + P('zaynab', 230, 490, 1.0, 'stand', 1, turn=1) + scale_dial(100, 480, 380, 0.75) + kg_tag("١٠٠ كيلو", 480, 120))
M['u5_r_twomen'] = svg(room('living') + P('qasim', 200, 490, 1.0, 'stand', 1, turn=1) + P('salim', 450, 490, 1.0, 'stand', -1, turn=-1))

# speaking: two things side by side
for k, (a, b) in {"meat_tea": ("meat", "tea"), "chicken_coffee": ("chicken", "coffee"), "salad_milk": ("salad", "milk"), "fish_water": ("fish", "water"),
                  "chicken_tea": ("chicken", "tea"), "rice_bread": ("rice", "bread"), "milk_water": ("milk", "water"), "grapes_dates": ("grapes", "dates"),
                  "water_coffee": ("water", "coffee")}.items():
    M[f'u5_s_{k}'] = svg(framed(a, b))
M['u5_s_guests1'] = svg(at_table([('brother', 160, 'talk', 1, 1), ('sister', 320, 'stand', 1, 0), ('uncle', 480, 'stand', -1, -1)], ["tea", "bread", "dates"]) + sky_icon("sunrise", 320, 80))
M['u5_s_guests2'] = svg(at_table([('uncle', 160, 'talk', 1, 1), ('aunt', 320, 'stand', 1, 0), ('grandma', 480, 'stand', -1, -1)], ["fish", "salad", "milk"], bg=night_bg()) + sky_icon("moon", 320, 80))
M['u5_s_guests3'] = svg(at_table([('grandpa_f', 160, 'talk', 1, 1), ('grandma', 320, 'stand', 1, 0), ('aunt', 480, 'stand', -1, -1)], ["chicken", "rice", "salad"]) + sky_icon("sun", 320, 80))

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"img": "([^"]+)"', open('../../public/content/b1/b1u05.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill5/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        open(f'{out}/{k}.svg', 'w').write(M[k])
