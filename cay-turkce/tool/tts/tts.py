"""Voice a list of Turkish texts with Google Gemini 2.5 Flash TTS. Runs in Cloud Shell:
   python3 tts.py a1u01.json
Uses your gcloud sign-in (no keys). Writes audio/<key>.mp3, then packs them
with a listen.html page into cay-audio-<list name>.zip. A stopped run continues where it ended."""
import base64, hashlib, html, json, subprocess, sys, threading, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJECT = 'cay-turkce'
MODEL = 'gemini-2.5-flash-tts'
# acting direction: Gemini takes it in plain words
BASE = ('Speak natural everyday Turkish, as a native speaker from Istanbul, with lively, realistic intonation. '
        'This is for beginners, so stay clear and a little slower than usual. ')
WHO = {'elif': 'You are Elif, a cheerful young waitress in a tea garden.',
       'murat': 'You are Murat Bey, a warm, joking older man who runs a tea garden.',
       'tom': 'You are Tom, a curious, enthusiastic young foreign student.',
       'sofia': 'You are Sofia, a friendly young foreign student.',
       'ayse': 'You are Ayşe, a friendly young woman.',
       'can': 'You are Can, a relaxed, friendly young man.',
       'zeynep': 'You are Zeynep, a calm, warm woman of about forty.',
       'emre': 'You are Emre, a friendly man of about thirty.',
       'narrator': 'You are a friendly teacher reading to a student.'}
# single words are said plainly, so that nothing is added to them
WORD = 'Say this Turkish word or phrase once, clearly and naturally, like a teacher.'
SLOW = ' Read the letters of the alphabet one by one, slowly, with a short pause after each.'

_tok = {'t': '', 'at': 0.0}
_lock = threading.Lock()


def token():
    with _lock:
        if time.time() - _tok['at'] > 2400:  # a gcloud token lasts an hour
            r = subprocess.run(['gcloud', 'auth', 'print-access-token'], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                _tok['t'], _tok['at'] = r.stdout.strip(), time.time()
            elif not _tok['t']:
                sys.exit('gcloud sign-in needed: run  gcloud auth login  and then this command again.')
        return _tok['t']


def say(text, voice, direction):
    """MP3 bytes, or None."""
    body = json.dumps({
        'input': {'prompt': direction, 'text': text},
        'voice': {'languageCode': 'tr-TR', 'name': voice, 'modelName': MODEL},
        'audioConfig': {'audioEncoding': 'MP3'},
    }).encode()
    for attempt in range(8):
        req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize', body, {
            'Authorization': f'Bearer {token()}', 'x-goog-user-project': PROJECT, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return base64.b64decode(json.load(r)['audioContent'])
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 500, 503):
                time.sleep(min(60, 5 * 2 ** attempt))  # also waits out the per-minute limit
                continue
            print(f'\nERROR {e.code} for "{text}" ({voice}): {msg}')
            return None
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(min(60, 2 ** attempt))
    return None


name = Path(sys.argv[1]).stem
items = json.loads(Path(sys.argv[1]).read_text())
Path('audio').mkdir(exist_ok=True)
# what each file was made from: a changed text or voice is voiced again
mfile = Path('audio/made.json')
made = json.loads(mfile.read_text()) if mfile.exists() else {}
done, count = set(), [0]


def direction(it, speaker):
    if it['kind'] in ('word', 'dictation'):
        return WORD
    return BASE + WHO[speaker] + (SLOW if it.get('rate', 1) < 0.9 else '')


def one(it):
    parts = it.get('parts') or [it]
    jobs = [(p['text'], p['voice'], direction(it, p['speaker'])) for p in parts]
    stamp = hashlib.sha1(json.dumps([MODEL, jobs]).encode()).hexdigest()
    out = Path('audio') / f"{it['key']}.mp3"
    ok = out.exists() and made.get(it['key']) == stamp
    if not ok:
        clips = [say(*j) for j in jobs]
        ok = all(clips)
        if ok:
            out.write_bytes(b''.join(clips))  # a conversation is its turns, one after another
    with _lock:
        if ok:
            made[it['key']] = stamp
            done.add(it['key'])
        count[0] += 1
        mfile.write_text(json.dumps(made))
        print(f'\r{count[0]}/{len(items)}', end='', flush=True)


with ThreadPoolExecutor(3) as ex:
    list(ex.map(one, items))
print()
def row(label, text, src):
    return (f'<div class=r><b>{html.escape(label)}</b> {html.escape(text)}<br>'
            f'<audio controls preload=none src="{src}"></audio></div>')


page = ['<!doctype html><meta charset=utf-8><title>Audio check</title>',
        '<style>body{font:16px sans-serif;max-width:720px;margin:24px auto;padding:0 12px}.r{margin:14px 0}</style>']
for kind, head in [('listening', 'New listening tracks'), ('dialogue', 'Dialogue lines'), ('reading', 'Readings'),
                   ('speaking', 'Speaking questions'), ('word', 'Words'), ('dictation', 'Write the word you hear')]:
    group = [i for i in items if i['kind'] == kind and i['key'] in done]
    if not group:
        continue
    page.append(f'<h2>{head}</h2>')
    for i in group:
        if kind == 'listening':
            text = ' '.join(f"[{p['speaker']}] {p['text']}" for p in i['parts'])
            page.append(row(i['title'], text, f"audio/{i['key']}.mp3"))
        else:
            page.append(row(i['speaker'] if kind in ('dialogue', 'speaking') else '', i['text'], f"audio/{i['key']}.mp3"))

z = f'cay-audio-{name}.zip'
with zipfile.ZipFile(z, 'w') as f:
    for k in sorted(done):
        f.write(Path('audio') / f'{k}.mp3')
    f.writestr('listen.html', '\n'.join(page))
    f.write(Path(sys.argv[1]))
print(f'OK: {len(done)} of {len(items)} clips. Zip: {z}')
