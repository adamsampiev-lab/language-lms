"""Voice a list of Turkish texts with Google Gemini 2.5 Flash TTS. Runs in Cloud Shell:
   python3 tts.py a1u01.json
Uses your gcloud sign-in (no keys). Writes audio/<key>.mp3, then packs them
with a listen.html page into cay-audio-<list name>.zip. A stopped run continues where it ended."""
import base64, hashlib, html, json, subprocess, sys, threading, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJECT = 'cay-turkce'
MODEL = 'gemini-2.5-flash-tts'
CHIRP = 'tr-TR-Chirp3-HD-'  # the same voices without acting: never adds words
# Acting direction, in plain words. Gemini sometimes reads a direction aloud or
# says a short line twice, so it is short and every clip's length is checked.
WORD = 'Say this Turkish word or phrase once, clearly and naturally, like a teacher.'
PLAIN = 'Say this once in Turkish.'


_tok = {'t': '', 'at': 0.0}
_lock = threading.Lock()


def token():
    with _lock:
        if time.time() - _tok['at'] > 300:  # gcloud gives a new one when the old one runs out
            r = subprocess.run(['gcloud', 'auth', 'print-access-token'], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.strip():
                _tok['t'], _tok['at'] = r.stdout.strip(), time.time()
            elif not _tok['t']:
                sys.exit('gcloud sign-in needed: run  gcloud auth login  and then this command again.')
        return _tok['t']


def seconds(data):
    """How long an MP3 plays (all clips are 24 kHz, 576 samples a frame)."""
    kbps = (0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160)
    i = n = 0
    while i + 4 <= len(data):
        h = data[i:i + 4]
        br, sr = h[2] >> 4, h[2] >> 2 & 3
        if h[0] != 0xFF or h[1] & 0xFE not in (0xF2, 0xF0) or br in (0, 15) or sr == 3:
            i += 1
            continue
        rate = (22050, 24000, 16000)[sr]
        i += 72000 * kbps[br] // rate + (h[2] >> 1 & 1)
        n += 576 / rate
    return n


def sane(data, text):
    return 0.035 * len(text) < seconds(data) < 0.085 * len(text) + 1.5


def say(text, voice, direction, slow=False):
    """MP3 bytes of the text and nothing else, or None."""
    for how in (direction, direction, PLAIN, PLAIN):
        clip = ask(text, voice, how)
        if clip is None or slow or sane(clip, text):
            return clip
    with _lock:
        plain.append(text)
    return ask(text, voice, None)


def ask(text, voice, direction):
    if direction:
        who = {'input': {'prompt': direction, 'text': text},
               'voice': {'languageCode': 'tr-TR', 'name': voice, 'modelName': MODEL}}
    else:
        who = {'input': {'text': text}, 'voice': {'languageCode': 'tr-TR', 'name': CHIRP + voice}}
    body = json.dumps({**who, 'audioConfig': {'audioEncoding': 'MP3'}}).encode()
    for attempt in range(8):
        req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize', body, {
            'Authorization': f'Bearer {token()}', 'x-goog-user-project': PROJECT, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return base64.b64decode(json.load(r)['audioContent'])
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code == 401:  # the sign-in ran out: ask gcloud again
                with _lock:
                    _tok['at'] = 0.0
                time.sleep(20)
                continue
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
done, count, plain = set(), [0], []
# clips that came out wrong: {key: how many times to make them anew}
rfile = Path(sys.argv[1]).with_name('redo.json')
redo = json.loads(rfile.read_text()) if rfile.exists() else {}


def direction(it, who):
    if it['kind'] in ('word', 'dictation'):
        return WORD
    if it.get('rate', 1) < 0.9:
        return 'Read the letters one by one, slowly, with a short pause after each.'
    return f'Read this once in lively, clear Turkish, like {who}.'


def one(it):
    parts = it.get('parts') or [it]
    slow = it.get('rate', 1) < 0.9
    jobs = [(p['text'], p['voice'], direction(it, p['who'])) for p in parts]
    # A changed text or voice is voiced again; a changed direction is not.
    stamp = hashlib.sha1(json.dumps([MODEL, [j[:2] for j in jobs], redo.get(it['key'], 0)]).encode()).hexdigest()
    out = Path('audio') / f"{it['key']}.mp3"
    old = len(made.get(it['key'], '')) == 40  # from before "v2:" stamps: good unless listed in redo.json
    ok = out.exists() and (made.get(it['key']) == 'v2:' + stamp or (old and it['key'] not in redo))
    if ok:
        stamp = made[it['key']].removeprefix('v2:')
    if not ok:
        # on its own, a capital I is read as the Roman number: "birinci"
        clips = [say(t.replace('He. I. İ. Je.', 'He, ı, i, je.'), *j, slow=slow) for t, *j in jobs]
        ok = all(clips)
        if ok:
            out.write_bytes(b''.join(clips))  # a conversation is its turns, one after another
    with _lock:
        if ok:
            if not old or it['key'] in redo:
                made[it['key']] = 'v2:' + stamp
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
if plain:
    print(f'{len(plain)} lines use the plain voice, because the acting voice kept adding words.')
left = len(items) - len(done)
print(f'OK: {len(done)} of {len(items)} clips. Zip: {z}' if not left
      else f'NOT FINISHED: {len(done)} of {len(items)} clips. Run the same command again to make the other {left}.')
sys.exit(1 if left else 0)
