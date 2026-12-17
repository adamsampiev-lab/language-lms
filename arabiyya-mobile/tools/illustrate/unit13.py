"""Book 1 Unit 13 (travel): one illustration for every picture id in public/content/b1/b1u13.json."""
import sys; sys.path.insert(0, '.')
from travel import *  # noqa

M = {}
M['u13_d1'], M['u13_d2'], M['u13_d3'] = d1(), d2(), d3()
W = dict(ticket=w_ticket, tickets=w_tickets, booking=w_booking, leaves=w_leaves, saudia=lambda: w_air("saudi"), indonesian=lambda: w_air("indonesia"),
         exitvisa=lambda: visa_page("exit"), entryvisa=lambda: visa_page("entry"), employee=employee, hotel=hotel, stays=stays, arriving=arriving,
         officer=officer_bust, opens=w_opens, bag=w_bag, bangladesh=lambda: country2("bangladesh"), loses=loses, colour=colours,
         north=lambda: compass("north"), south=lambda: compass("south"), east=lambda: compass("east"), west=lambda: compass("west"))
for k, fn in W.items():
    M[f'u13_w_{k}'] = fn()
M['u13_g_school'] = school_map()
M['u13_g_makkah'] = makkah_map(("الأُرْدُنُّ", "باكِسْتانُ", "اليَمَنُ", "السّودانُ"))
M['u13_g_makkah2'] = makkah_map(("الأُرْدُنُّ وَفِلَسْطينُ", "قَطَرُ وَإيرانُ", "جيبوتي وَاليَمَنُ", "السّودانُ وَمِصْرُ"))
for c in ("chad", "indonesia", "iraq", "kashmir", "libya", "malaysia", "mauritania", "nigeria", "oman", "saudi", "sudan", "tunisia"):
    M[f'u13_c_{c}'] = country2(c)
for a, b in (("qatar", "oman"), ("libya", "chad"), ("malaysia", "bangladesh"), ("nigeria", "mauritania")):
    M[f'u13_air_{b}'] = air_pair(a, b)
M['u13_in_fridge'], M['u13_in_bag'], M['u13_in_clothes'], M['u13_in_car'] = in_fridge(), in_bag("tickets"), in_bag("clothes"), in_car()
M['u13_l_445'], M['u13_l_3days'], M['u13_l_bluebag'] = board_445(), three_days(), w_bag("#2E5E8C")
for k, p in (("anti", "anti"), ("huwa", "huwa"), ("hiya", "hiya"), ("salih", "salih13"), ("saliha", "saliha13"), ("ahmad", "ahmad13")):
    M[f'u13_p_{k}'] = person_card(p)
M['u13_r_cards'], M['u13_r_jamil'], M['u13_r_muhammad'] = id_cards(), jamil_family(), muhammad_family()

if __name__ == "__main__":
    import os, re
    used = set(re.findall(r'"(u13_[a-z0-9_]+)"', open('../../public/content/b1/b1u13.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill13/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
