"""Book 1 Unit 9 (shopping): one illustration for every picture id in public/content/b1/b1u09.json."""
import sys; sys.path.insert(0, '.')
from shop import *  # noqa
from shop import T_
from art import bust
from daily import newspaper, book, plates as plates_stack
from home import shop as furniture_shop, sofa, armchair, lamp, oven
from food import fish, chicken, meat, rice, bread, salad, fruit_basket, tea, coffee, plate

M = {}

# dialogues
M['u9_d1'] = bookshop()
M['u9_d2'] = grocery()
M['u9_d3'] = shirt_shop()

# colours
for c in COL:
    M[f'u9_c_{c}'] = swatch(c)

# words
M['u9_w_dict'] = dictionary(False)
M['u9_w_ardict'] = dictionary(True)
M['u9_w_notebook'] = svg(card() + notebook(320, 250, 1.1, "#2E8B57"))
M['u9_w_pen'] = svg(card() + pen(320, 250, 1.0, "#2E5E8C"))
M['u9_w_riyal'] = riyal()
M['u9_w_dinar'] = dinar()
M['u9_w_take'] = take()
M['u9_w_reader'] = svg('<rect width="640" height="480" fill="#F3EBD8"/>' + textbook(320, 250, "القِراءَة", "#2E7D6B", T_(0, 24, "أ ب ت", 50, "#FFFFFF"), 1.15))
M['u9_w_grammar'] = svg('<rect width="640" height="480" fill="#F3EBD8"/>' + textbook(320, 250, "القَواعِد", "#C9783B", T_(0, 24, "فَعَلَ", 50, "#FFFFFF"), 1.15))
for n in (20, 30, 50, 80):
    M[f'u9_w_{n}'] = tens_card(n)
M['u9_w_says'] = says()
M['u9_w_woman'] = bust('shopper_f', bg='living')
M['u9_w_coffee'] = svg(card() + coffee_beans(320, 260, 1.05))
M['u9_w_sugar'] = svg(card() + sugar_bag(300, 260, 1.05))
M['u9_w_salt'] = salt_box()
M['u9_w_eggs'] = svg(card() + eggs_tray(320, 260, 1.1))
M['u9_w_cucumber'] = svg(card() + cucumber(300, 230, 1.2, -18) + cucumber(340, 320, 1.1, 8))
M['u9_w_onion'] = svg(card() + onion(250, 270, 1.3) + onion(430, 310, 0.9))
M['u9_w_tomato'] = svg(card() + tomato(260, 260, 1.9) + tomato(440, 310, 1.3))
M['u9_w_shirt'] = svg(card() + shirt(320, 250, 1.1, "#3E8EC8"))
M['u9_w_shirts'] = svg(card("#EFE6D4") + shirt(170, 250, 0.7, "#FFFFFF") + shirt(320, 250, 0.7, "#3E8EC8") + shirt(470, 250, 0.7, "#C8323C"))
M['u9_w_thobe'] = svg(card() + thobe(320, 250, 1.0, "#FFFFFF"))
M['u9_w_thobes'] = svg(card("#EFE6D4") + thobe(170, 250, 0.7, "#FFFFFF") + thobe(320, 250, 0.7, "#D8CFB8") + thobe(470, 250, 0.7, "#9FB4C8"))
M['u9_w_buys'] = buys()
M['u9_w_section'] = section()
M['u9_w_here'] = here()
M['u9_w_buyer'] = buyer()

# grammar
M['u9_g_alarm_black'] = alarm("#1E1A17")
M['u9_g_book_white'] = svg(card("#E3D2B0") + book(320, 250, 1.2, "#FFFFFF"))
M['u9_g_coat_long'] = coat_c("#5A4E7A", True)
M['u9_g_coat_yellow'] = coat_c("#E8B92E", False)
M['u9_g_glasses_black'] = glasses_c("#1E1A17")
M['u9_g_glasses_blue'] = glasses_c("#2E5E8C")
M['u9_g_nb_green'] = svg(card() + notebook(320, 250, 1.1, "#2E8B57"))
M['u9_g_oven_blue'] = svg(card() + oven(320, 380, 1.1).replace('fill="#E6EBEE"', 'fill="#3E7EC0"', 1))
M['u9_g_pen_red'] = svg(card() + pen(320, 250, 1.0, "#C8323C"))
M["u9_g_paper"] = svg(card() + newspaper(220, 210, 0.6) + book(460, 220, 0.6, "#2E5E8C"))
M['u9_g_science'] = svg(subject_book('science', "العُلوم", "#2E5E8C"))
M['u9_g_breakfast'] = meal(eggs_tray(150, 330, 0.55) + bread(350, 320, 0.9) + tea(520, 360, 1.0))
M['u9_g_lunch'] = meal(rice(140, 340, 0.95) + chicken(340, 320, 0.95) + salad(520, 340, 0.85))
M['u9_g_fruit'] = meal(plate(320, 380, 1.9) + fruit_basket(320, 350, 1.3))
M['u9_g_chicken'] = meal(plate(200, 340, 1.4) + chicken(200, 310, 1.0) + onion(440, 300, 0.7) + tomato(540, 360, 0.9) + tomato(450, 390, 0.8))
M['u9_g_meat'] = meal(plate(200, 340, 1.4) + meat(200, 310, 1.0) + cucumber(460, 290, 0.7, -10) + tomato(540, 380, 0.9) + tomato(430, 380, 0.8))
M['u9_g_plate'] = meal(plate(320, 340, 2.2))
M['u9_g_plates'] = meal(plate(150, 300, 1.1) + plate(480, 300, 1.1) + plate(320, 400, 1.2))
M['u9_g_child'] = bust('kid_b2')
M['u9_g_children'] = kids(4, label=False)
for n in (30, 40, 50, 60, 70, 80):
    M[f'u9_g_money{n}'] = money(n)
M['u9_g_shirt_black'] = svg(card() + shirt(320, 250, 1.1, "#1E1A17"))
M['u9_g_shirt_red'] = svg(card() + shirt(320, 250, 1.1, "#C8323C"))
M['u9_g_shirt_yellow'] = svg(card() + shirt(320, 250, 1.1, "#E8B92E"))
M['u9_g_shirt_short'] = svg(card() + shirt(320, 250, 1.1, "#2E8B57", short=True))

# reading / speaking
M['u9_r_malik'] = svg(clothes_shop("thobe", "قِسْمُ الأَثْوابِ", ("#FFFFFF", "#D8CFB8", "#9FB4C8", "#FFFFFF", "#E8E2D2")) + P('malik', 320, 520, 1.0, 'point', 1, turn=1))
M['u9_r_rashid'] = svg(clothes_shop() + P('rashid', 320, 520, 1.0, 'point', 1, turn=1))
M['u9_r_flat'] = svg(furniture_shop() + sofa(470, 420, 0.7) + P('father', 210, 520, 0.9, 'point', 1, turn=1) + P('mother', 330, 520, 0.85, 'stand', 1, turn=1))
M['u9_s_market'] = market()

if __name__ == '__main__':
    import os, re
    used = set(re.findall(r'"(u9_[a-z0-9_]+)"', open('../../public/content/b1/b1u09.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill9/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
