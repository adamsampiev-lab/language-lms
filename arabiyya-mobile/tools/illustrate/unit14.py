"""Book 1 Unit 14 (Hajj and umrah): one illustration for every picture id in public/content/b1/b1u14.json."""
import sys; sys.path.insert(0, '.')
from hajj import *  # noqa

M = {}
M['u14_d1'], M['u14_d2'], M['u14_d3'], M['u14_r_salih'] = d1(), d2(), d3(), r_salih()
W = dict(arafat=w_arafat, around=w_around, arrives=w_arrives, between=w_between, eid=w_eid, fasts=w_fasts, feels=w_feels, hady=w_hady,
         head=w_head, heads=w_heads, ihram=w_ihram, jamra=w_jamra, joy=w_joy, man=w_man, maqam=w_maqam, marwa=w_marwa, mina=w_mina,
         miqat=w_miqat, muzdalifa=w_muzdalifa, noon=lambda: sky_time("noon"), rounds=w_rounds, safa=w_safa, say=w_say, shave=w_shave,
         stoning=w_stoning, sunrise=lambda: sky_time("sunrise"), sunset=lambda: sky_time("sunset"), takesoff=w_takesoff, talbiya=w_talbiya,
         tawaf=w_tawaf, wears=w_wears, wuquf=w_wuquf)
for k, fn in W.items():
    M[f'u14_w_{k}'] = fn()
for n in range(11, 20):
    M[f'u14_n_{n}'] = pens(n)
for n in (14, 16, 17, 19, 20):
    M[f'u14_q_{n}'] = squares(n)
for n in (11, 14, 15, 16, 17, 18):
    M[f'u14_day_{n}'] = day_card(n)

if __name__ == "__main__":
    import os, re
    used = set(re.findall(r'"(u14_[a-z0-9_]+)"', open('../../public/content/b1/b1u14.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill14/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
