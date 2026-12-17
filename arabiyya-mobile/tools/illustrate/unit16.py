"""Book 1 Unit 16 (Holiday): one illustration for every picture id in public/content/b1/b1u16.json."""
import sys; sys.path.insert(0, '.')
from holiday import *  # noqa

MONTHS = ["المُحَرَّمُ", "صَفَرٌ", "رَبيعٌ الأَوَّلُ", "رَبيعٌ الآخِرُ", "جُمادى الأولى", "جُمادى الآخِرَةُ", "رَجَبٌ", "شَعْبانُ", "رَمَضانُ", "شَوّالٌ", "ذو القَعْدَةِ", "ذو الحِجَّةِ"]
M = {}
M['u16_d1'], M['u16_d2'], M['u16_d3'] = d1(), d2(), d3()
M['u16_r_cairo'], M['u16_r_trips'] = r_cairo(), r_trips()
for i, m in enumerate(MONTHS):
    M[f'u16_m_{i + 1:02d}'] = month_card(i + 1, m)
M['u16_l_2'], M['u16_l_3'] = big_number(2), big_number(3)
for c in ("gambia", "ghana", "india"):
    M[f'u16_c_{c}'] = flag_card(c)
for c in ("ethiopia", "comoros", "jordan"):
    M[f'u16_w_{c}'] = flag_card(c)
W = dict(air=plane_sky, capital=capital, desert=desert_trip, eid=eid_card, family=family_visit, farm=farm, gives=gives, helps=helps,
         libraries=library, mountains=mountains_scene, museums=museum, near=near, person=person_one, poor=poor, river=river_scene,
         saa=saa_card, scouts=scouts, sea=sea_ship, sees=sees, sons=sons, team=team, travels=travels, zakat=zakat)
for k, fn in W.items():
    v = fn()
    M[f'u16_w_{k}'] = v

if __name__ == "__main__":
    import os, re
    used = set(re.findall(r'"(u16_[a-z0-9_]+)"', open('../../public/content/b1/b1u16.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill16/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
