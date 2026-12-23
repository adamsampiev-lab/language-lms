"""Book 1 Unit 11 (people and places): one illustration for every picture id in public/content/b1/b1u11.json."""
import sys; sys.path.insert(0, '.')
from places import *  # noqa

M = {}
M['u11_d1'], M['u11_d2'], M['u11_d3'] = d1(), d2(), d3()
for k, fn in dict(moves=moving, there=there, friends=friends, umrah=umrah, happy=happy, sea=sea, manager=manager, trip=trip, city=city,
                  lecturer=lecturer, marries=wedding, visits=visits, passport=lambda: passport_card("generic"), nationality=id_card, before=before,
                  pollution=pollution, clean=clean_air, quiet=quiet, traffic=traffic, companies=companies, markets=markets, train=train_scene,
                  problem=problem, village=village, halfhour=halfhour, noise=noise, air=air, hospitals=hospitals, unis=unis).items():
    M[f'u11_w_{k}'] = fn()
for c in ("mali", "kenya", "eritrea", "senegal", "yemen"):
    M[f'u11_m_{c}'] = country_card(c)
for c in ("mali", "iraq", "eritrea", "senegal"):
    M[f'u11_pp_{c}'] = passport_card(c)
for k, (a, b) in dict(libya_riyadh=("tripoli", "riyadh"), makkah_madina=("makkah", "madina"), iran_libya=("iran", "libya"),
                       mali_kenya=("mali", "kenya"), eritrea_senegal=("eritrea", "senegal"), jeddah_riyadh=("jeddah", "riyadh")).items():
    M[f'u11_fl_{k}'] = move_from_to(a, b)
for k, (d, h) in dict(madina=("madina", 3), jeddah=("jeddah", 4), riyadh=("riyadh", 5), algiers=("algiers", 6), eritrea=("eritrea", 7),
                       iraq=("iraq", 8), kenya=("kenya", 9), senegal=("senegal", 3)).items():
    M[f'u11_tr_{k}'] = trip_card(d, h)
for k in ("family", "friends", "market", "library"):
    M[f'u11_ls_{k}'] = listen(k)
M['u11_s_van'], M['u11_s_madina'], M['u11_s_kaaba'] = van_scene(), svg(nabawi_scene() + P('husband', 150, 540, 0.7, 'stand', 1, turn=1) + P('wife', 250, 540, 0.66, 'stand', 1, turn=1)), svg(kaaba_scene())
M['u11_s_mall'], M['u11_s_carpark'], M['u11_s_guests'] = mall_family(), carpark(), guests()
M['u11_r_thabit'], M['u11_r_abdulaziz'], M['u11_r_abdurrahman'], M['u11_r_ibrahim'] = thabit_read(), abdulaziz(), abdurrahman(), ibrahim_read()
for k in ("curtain", "car", "carpet", "bus", "clock", "fridge"):
    M[f'u11_c_{k}'] = coloured(k)

if __name__ == "__main__":
    import os, re
    used = set(re.findall(r'"(u11_[a-z0-9_]+)"', open('../../public/content/b1/b1u11.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill11/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
