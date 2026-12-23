"""Book 1 Unit 12 (hobbies): one illustration for every picture id in public/content/b1/b1u12.json."""
import sys; sys.path.insert(0, '.')
from hobby import *  # noqa

M = {}
M['u12_d1'], M['u12_d2'], M['u12_d3'] = d1(), d2(), d3()
W = dict(hobby=lambda: reader('boy'), books=lambda: svg(card("#EFE6D4") + book_stack(320, 420, 1.0)), magazines=magazines, islamic=islamic_books,
         science=science_book, sport=sport, reading=lambda: reader('girl'), travel=travel, trips=hikers, letters=letters, useful=useful,
         exhibition=lambda: exhibition(False), riding=riding, swimming=swimming, stamp=one_stamp, football=football,
         ruqa=lambda: calligraphy("ruqa"), naskh=lambda: calligraphy("naskh"), papers=papers_pile, wing=wing, words=words_card,
         homemaking=kitchen_scene, all=all_people, languages=languages, stamps=stamps_pile, chooses=ballot, keen=keen,
         verses=lambda: svg(card("#EFE6D4") + quran(320, 250, 1.3)), hadiths=hadith_page, cooking=lambda: kitchen_scene('wife'), sewing=sewing)
for k, fn in W.items():
    M[f'u12_w_{k}'] = fn()
for k in ("long", "short", "big", "small", "near", "far", "many", "few", "hot", "cold", "dear", "cheap"):
    M[f'u12_a_{k}'] = adj(k)
M['u12_g_adhan'] = svg(adhan())
M['u12_g_beds'], M['u12_g_chinese'], M['u12_g_plane'], M['u12_g_seventy'], M['u12_g_thobe'] = beds(), chinese_food(), saudi_plane(), seventy(), thobe_hanger()
M['u12_h_computer'] = at_computer()
M['u12_hr_sleep'] = hours_card(svg(sleeper('boy')), 7)
M['u12_hr_study6'] = hours_card(study_desk('student_m'), 6)
M['u12_hr_study5'] = hours_card(study_desk('sharif12'), 5)
M['u12_hr_wait'] = hours_card(waiter_scene(), 4)
M['u12_hr_work'] = hours_card(office_work(), 8)
M['u12_hr_write'] = hours_card(writer(), 3)
M['u12_o_clothes'], M['u12_o_shirt'], M['u12_o_watch'] = svg(clothes_rack()), blue_shirt(), watch_card()
M['u12_r_ahmad'], M['u12_r_exhibition'], M['u12_r_sharif'] = two_students(), exhibition(True), siblings()
M['u12_s_airport'], M['u12_s_inlib'], M['u12_s_library'], M['u12_s_oldman'], M['u12_s_paper'], M['u12_s_stadium'] = airport(), in_library(), library_big(), old_reader(), paper_reader(), stadium()

if __name__ == "__main__":
    import os, re
    used = set(re.findall(r'"(u12_[a-z0-9_]+)"', open('../../public/content/b1/b1u12.json').read()))
    print('missing', sorted(used - set(M)), 'unused', sorted(set(M) - used))
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ill12/out'
    os.makedirs(out, exist_ok=True)
    for k in used & set(M):
        v = M[k]
        open(f'{out}/{k}.svg', 'w').write(v if v.startswith('<svg') else svg(v))
