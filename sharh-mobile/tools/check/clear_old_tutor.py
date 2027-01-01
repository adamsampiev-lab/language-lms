#!/usr/bin/env python3
"""Clears the leftover "my tutor" link of accounts that are tutors themselves (Cloud Shell, project owner).

A student who became a tutor keeps users/{uid}.tutorUid from before. The app ignores it.
Shows each such tutor and asks; without "y" nothing changes. Only the field tutorUid is written:
no other field, no other account, no progress or homework.

  python3 clear_old_tutor.py [project]
"""
import json, os, subprocess, sys, urllib.error, urllib.request

PROJECT = sys.argv[1] if len(sys.argv) > 1 else 'SET-PROJECT-ID'
EMU = os.environ.get('FIRESTORE_EMULATOR_HOST')  # for testing against the emulator
TOKEN = 'owner' if EMU else subprocess.check_output(['gcloud', 'auth', 'print-access-token'], text=True).strip()
BASE = f"{'http://' + EMU if EMU else 'https://firestore.googleapis.com'}/v1/projects/{PROJECT}/databases/(default)/documents"


def call(path, method='GET', body=None):
    req = urllib.request.Request(f'{BASE}/{path}', method=method, data=json.dumps(body).encode() if body else None,
                                 headers={'Authorization': f'Bearer {TOKEN}', 'x-goog-user-project': PROJECT, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req))


def user(uid):
    try:
        f = call(f'users/{uid}').get('fields', {})
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {}
        raise
    return {k: f.get(k, {}).get('stringValue') for k in ('name', 'email', 'tutorUid')}


found = 0
for d in call('tutors?pageSize=300').get('documents', []):
    uid = d['name'].rsplit('/', 1)[1]
    u = user(uid)
    if not u.get('tutorUid'):
        continue
    found += 1
    t = user(u['tutorUid'])
    print(f"Репетитор {u['name']} <{u['email']}>, старая запись «мой репетитор»: {t.get('name')} <{t.get('email')}>")
    if input('Убрать эту запись? y = да, Enter = нет: ').strip().lower() != 'y':
        print('  Оставлено как было.')
        continue
    call(f'users/{uid}?updateMask.fieldPaths=tutorUid&currentDocument.exists=true', 'PATCH', {'fields': {'tutorUid': {'nullValue': None}}})
    print('  Готово, записи больше нет.' if not user(uid).get('tutorUid') else '  Не получилось, запись осталась.')
if not found:
    print('Старых записей нет, менять нечего.')
