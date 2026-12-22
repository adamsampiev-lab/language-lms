"""Hash every version of every starter section ever committed, so that
"Import starter lessons" can tell untouched sections from edited ones.
Run after changing lesson content, before the build:  python3 tool/make_shipped.py
(needs the full git history; same hash as lib/data/starter_merge.dart)"""
import hashlib, json, subprocess
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent.parent
content = root / 'assets/content'


def git(*a):
    return subprocess.run(['git', '-C', str(root), *a], capture_output=True, text=True, check=True).stdout


def h(v):
    if isinstance(v, dict):
        v = {k: x for k, x in v.items() if k != 'starterRevision'}
    return hashlib.sha1(json.dumps(v, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()[:8]


lessons = defaultdict(lambda: {'t': set(), 's': set()})
units = defaultdict(set)


def add(d):
    if 'sections' in d:
        lessons[d['id']]['t'].add(h(d['title']))
        lessons[d['id']]['s'].update(h(s) for s in d['sections'])
    elif 'lessons' in d and 'title' in d:
        units[d['id']].add(h(d['title']))


for commit in git('log', '--all', '--format=%H', '--', 'assets/content').split():
    for path in git('ls-tree', '-r', '--name-only', commit, 'assets/content').split('\n'):
        if '/unit-' in path:
            add(json.loads(git('show', f'{commit}:./{path}')))
for p in content.glob('*/unit-*/*.json'):
    add(json.loads(p.read_text()))

out = {'lessons': {k: {'t': sorted(v['t']), 's': sorted(v['s'])} for k, v in sorted(lessons.items())},
       'units': {k: sorted(v) for k, v in sorted(units.items())}}
(content / 'shipped.json').write_text(json.dumps(out, separators=(',', ':')) + '\n')
print(len(lessons), 'lessons,', sum(len(v['s']) for v in lessons.values()), 'section versions')
