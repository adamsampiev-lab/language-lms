"""Book 1 Unit 15 (Health): one illustration for every picture id in public/content/b1/b1u15.json."""
import sys; sys.path.insert(0, '.')
from health import *  # noqa

M = {}
M['u15_d1'], M['u15_d2'], M['u15_d3'] = d1(), d2(), d3()
M['u15_r_omar'], M['u15_r_grandpa'] = r_omar(), r_grandpa()
W = dict(absent=w_absent, advises=w_advises, ambulance=w_ambulance, appointment=w_appointment, chest=w_chest, cold=w_cold, dentist=w_dentist,
         ear=w_ear, ent=w_ent, examines=w_examines, fruit=w_fruit, headache=w_headache, healthy=w_healthy, heart=w_heart, injured=w_injured,
         kidney=w_kidney, left=w_left, measures=w_measures, medicine=w_medicine, meets=w_meets, nose=w_nose, pain=w_pain, pressure=w_pressure,
         report=w_report, rest=w_rest, result=w_result, rose=w_rose, scale=w_scale, severe=w_severe, sweets=w_sweets, taking=w_taking,
         teeth=w_teeth, throat=w_throat, vegetables=w_vegetables, weight=w_weight)
for k, fn in W.items():
    M[f'u15_w_{k}'] = fn()
for p in ("head", "ear", "nose", "heart", "chest"):
    M[f'u15_b_{p}'] = body_spot(p)
for n in (20, 30, 40, 50, 60, 70, 80, 90, 100, 1000):
    M[f'u15_t_{n}'] = tens(n)
for h in (1, 4, 5, 6, 7, 8, 9, 11, 12):
    M[f'u15_ap_{h}'] = ap_clock(h)
for k in range(1, 7):
    M[f'u15_s_badr{k}'] = badr(k)

if __name__ == "__main__":
    import os, re
    used = set(re.findall(r'"(u15_[a-z0-9_]+)"', open('../../public/content/b1/b1u15.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill15/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
