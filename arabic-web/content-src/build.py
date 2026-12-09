"""Builds public/content from the lesson modules in content-src/<level>/uNN.py.

Each module defines UNIT (from lib.unit) and LESSONS (list from lib.lesson, in order).
Run:  python3 content-src/build.py
"""
import importlib.util, json, os, sys, glob

root = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(root, '..', 'public', 'content')
n_lessons = 0
for path in sorted(glob.glob(os.path.join(root, 'a*', 'u*.py'))):
    level = os.path.basename(os.path.dirname(path))
    num = int(os.path.basename(path)[1:3])
    spec = importlib.util.spec_from_file_location(f'{level}_u{num}', path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, root)
    spec.loader.exec_module(mod)
    d = os.path.join(out, level, f'unit-{num:02d}')
    os.makedirs(d, exist_ok=True)
    for old in glob.glob(os.path.join(d, 'class-*.json')):
        os.remove(old)
    json.dump(mod.UNIT, open(os.path.join(d, 'unit.json'), 'w'), ensure_ascii=False, indent=1)
    for i, les in enumerate(mod.LESSONS, 1):
        assert les['id'] == f'{level}-u{num:02d}-c{i:02d}', (path, les['id'])
        json.dump(les, open(os.path.join(d, f'class-{i:02d}.json'), 'w'), ensure_ascii=False, indent=1)
        n_lessons += 1
print(f'built {n_lessons} lessons')
