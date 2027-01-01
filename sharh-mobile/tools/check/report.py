#!/usr/bin/env python3
"""Read-only report on the SET-PROJECT-ID database (run in Cloud Shell as the project owner).

It changes nothing. It shows:
  1. progress that looks copied between accounts (the same homework text, the same set of
     lessons done, or homework texts in a tutor/admin account), caused by the old shared
     progress on one device;
  2. every extra file attached to lessons (mfiles), to find files that do not belong there.

  python3 report.py [project]
"""
import json, os, subprocess, sys, urllib.request, urllib.parse
from collections import defaultdict

PROJECT = sys.argv[1] if len(sys.argv) > 1 else 'SET-PROJECT-ID'
EMU = os.environ.get('FIRESTORE_EMULATOR_HOST')  # for testing against the emulator
TOKEN = 'owner' if EMU else subprocess.check_output(['gcloud', 'auth', 'print-access-token'], text=True).strip()
BASE = f"{'http://' + EMU if EMU else 'https://firestore.googleapis.com'}/v1/projects/{PROJECT}/databases/(default)/documents"


def val(v):
    if 'mapValue' in v:
        return {k: val(x) for k, x in v['mapValue'].get('fields', {}).items()}
    if 'arrayValue' in v:
        return [val(x) for x in v['arrayValue'].get('values', [])]
    for k in ('stringValue', 'booleanValue', 'doubleValue', 'timestampValue'):
        if k in v:
            return v[k]
    if 'integerValue' in v:
        return int(v['integerValue'])
    return None


def docs(coll, mask=None):
    out, tok = {}, ''
    while True:
        q = {'pageSize': 300}
        if tok:
            q['pageToken'] = tok
        url = f'{BASE}/{coll}?' + urllib.parse.urlencode(q)
        if mask:
            url += ''.join('&mask.fieldPaths=' + urllib.parse.quote(m) for m in mask)
        req = urllib.request.Request(url, headers={'Authorization': f'Bearer {TOKEN}', 'x-goog-user-project': PROJECT})
        d = json.load(urllib.request.urlopen(req))
        for x in d.get('documents', []):
            out[x['name'].rsplit('/', 1)[1]] = {k: val(v) for k, v in x.get('fields', {}).items()}
        tok = d.get('nextPageToken')
        if not tok:
            return out


users = docs('users', ['name', 'email', 'tutorUid'])
admins = set(docs('admins', ['x']))
tutors = set(docs('tutors', ['x']))
prog = docs('progress')
role = lambda u: 'admin' if u in admins else 'tutor' if u in tutors else 'student'
who = lambda u: f"{users.get(u, {}).get('name', '?')} <{users.get(u, {}).get('email', '?')}> [{role(u)}]"

print(f'Accounts: {len(users)}, progress records: {len(prog)}\n')
print('== 1. Progress per account (lessons done / homework texts) ==')
for u, p in sorted(prog.items(), key=lambda x: who(x[0])):
    print(f"  {who(u)}: done {len(p.get('done') or {})}, steps {len(p.get('steps') or {})}, texts {len(p.get('texts') or {})}")

flags = 0
print('\n== 2. The same homework text in several accounts ==')
by_text = defaultdict(set)
for u, p in prog.items():
    for k, t in (p.get('texts') or {}).items():
        if isinstance(t, str) and t.strip():
            by_text[(k, t.strip())].add(u)
for (k, t), us in by_text.items():
    if len(us) > 1:
        flags += 1
        print(f'  {k.replace("~", "/")}: "{t[:60]}" in ' + '; '.join(who(u) for u in us))

print('\n== 3. The same set of lessons done in several accounts (3+ lessons) ==')
by_done = defaultdict(set)
for u, p in prog.items():
    d = tuple(sorted((p.get('done') or {}).keys()))
    if len(d) >= 3:
        by_done[d].add(u)
for d, us in by_done.items():
    if len(us) > 1:
        flags += 1
        print(f'  {len(d)} lessons in ' + '; '.join(who(u) for u in us))

print('\n== 4. Tutor/admin accounts with homework texts (usually copied from a student) ==')
for u, p in prog.items():
    if role(u) != 'student' and (p.get('texts') or {}):
        flags += 1
        print(f"  {who(u)}: {len(p['texts'])} texts, e.g. " + '; '.join(f'"{str(t)[:30]}"' for t in list(p['texts'].values())[:3]))

print('\n== 5. Extra files attached to lessons ==')
files = docs('mfiles', ['lesson', 'name', 'type', 'size', 'by'])
for i, f in sorted(files.items(), key=lambda x: (x[1].get('lesson', ''), x[1].get('name', ''))):
    print(f"  {str(f.get('lesson', '')).replace('~', '/')}  {f.get('name')}  ({f.get('type')}, {round((f.get('size') or 0) / 1024)} KB, by {who(f.get('by', ''))})  id={i}")
print(f'\nDone. Suspicious items: {flags}. Nothing was changed.')
