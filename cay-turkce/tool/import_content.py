#!/usr/bin/env python3
"""Copy lesson files from the project's content folder into assets/content.

  python3 tool/import_content.py <content-folder> [--levels a2,b1,b2,c1]

* takes the newest version of each file (lesson-01_v4.json beats _v1)
* removes every field starting with "internal" (book titles, page numbers):
  they are for the tutor's records and must never reach the app
* replaces listening "audioFile" paths on the tutor's PC with neutral names
  (<lessonId>-t<n>.mp3) and writes tool/media-map.json, which
  seed_firestore.mjs uses to find the real files under --media-root
* writes assets/content/index.json and the asset folders in pubspec.yaml
"""
import json, re, sys, glob, os, shutil

src = sys.argv[1]
levels = ['a1', 'a2', 'b1', 'b2', 'c1']
if '--levels' in sys.argv:
    levels = sys.argv[sys.argv.index('--levels') + 1].split(',')
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, '..', 'assets', 'content')
mediamap_path = os.path.join(here, 'media-map.json')
mediamap = json.load(open(mediamap_path)) if os.path.exists(mediamap_path) else {}

def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items() if not k.startswith('internal')}
    if isinstance(o, list):
        return [strip(v) for v in o]
    return o

def newest(folder, stem):
    files = glob.glob(os.path.join(folder, stem + '_v*.json'))
    if not files:
        return None
    return max(files, key=lambda f: int(re.search(r'_v(\d+)\.json$', f).group(1)))

index = {'_comment': "Seed content bundled with the app (demo mode) and copied into Firestore by the Tutor area's 'Import starter lessons' button or tool/seed_firestore.mjs.", 'units': [], 'lessons': [], 'cast': 'cast.json'}
dirs = []
n_audio = 0
for lv in levels:
    for ud in sorted(glob.glob(os.path.join(src, lv, 'unit-*'))):
        un = os.path.basename(ud)
        uf = newest(ud, 'unit')
        if not uf:
            continue
        dest = os.path.join(out, lv, un)
        os.makedirs(dest, exist_ok=True)
        unit = strip(json.load(open(uf)))
        json.dump(unit, open(os.path.join(dest, 'unit.json'), 'w'), ensure_ascii=False, indent=1)
        index['units'].append(f'{lv}/{un}/unit.json')
        dirs.append(f'assets/content/{lv}/{un}/')
        for i in (1, 2, 3, 4, 5, 6):
            lf = newest(ud, f'lesson-{i:02d}')
            if not lf:
                continue
            raw = json.load(open(lf))
            lesson = strip(raw)
            for s in lesson.get('sections', []):
                if s.get('type') != 'listening':
                    continue
                for k, it in enumerate(s.get('items', []), 1):
                    if it.get('audioFile') and not it['audioFile'].startswith('media/'):
                        neutral = f"media/{lesson['id']}-t{k}.mp3"
                        mediamap[neutral] = it['audioFile'].replace('\\', '/')
                        it['audioFile'] = neutral
                        n_audio += 1
                    if it.get('image') and not it['image'].startswith('media/'):
                        neutral = f"media/{lesson['id']}-t{k}.jpg"
                        mediamap[neutral] = it['image'].replace('\\', '/')
                        it['image'] = neutral
            json.dump(lesson, open(os.path.join(dest, f'lesson-{i:02d}.json'), 'w'), ensure_ascii=False, indent=1)
            index['lessons'].append(f'{lv}/{un}/lesson-{i:02d}.json')

cast = max(glob.glob(os.path.join(src, 'cast_v*.json')), key=lambda f: int(re.search(r'_v(\d+)', f).group(1)))
shutil.copy(cast, os.path.join(out, 'cast.json'))
json.dump(index, open(os.path.join(out, 'index.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(mediamap, open(mediamap_path, 'w'), ensure_ascii=False, indent=1, sort_keys=True)

# pubspec: one asset line per unit folder (Flutter does not look in subfolders)
pp = os.path.join(here, '..', 'pubspec.yaml')
s = open(pp).read()
s = re.sub(r'\n    - assets/content/[abc][12]/unit-\d+/', '', s)
s = s.replace('    - assets/content/\n', '    - assets/content/\n' + ''.join(f'    - {d}\n' for d in dirs), 1)
open(pp, 'w').write(s)
print(len(index['units']), 'units,', len(index['lessons']), 'lessons,', n_audio, 'audio paths neutralised, cast:', os.path.basename(cast))
