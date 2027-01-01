"""Voice a list of Arabic texts with Google Cloud Text-to-Speech (Chirp 3 HD). Runs in Cloud Shell:
   python3 tts.py b1u01-l1.json
Uses your gcloud sign-in (no keys). Writes audio/<key>.mp3, audio/new-keys.json and voice samples
in samples/, then packs everything into yusr-audio-<list name>.zip for download."""
import base64, json, subprocess, sys, threading, time, urllib.request, urllib.error, zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PROJECT = 'yusr-arabic'
RATE = 0.9  # a little slower than normal, for learners
SAMPLE_VOICES = ['Charon', 'Puck', 'Fenrir', 'Orus', 'Kore', 'Aoede', 'Leda', 'Zephyr']
SAMPLE_TEXTS = ['السَّلامُ عَلَيْكُمْ. كَيْفَ حالُكَ؟', 'اِسْمي خالِد. بِخَيْرٍ، وَالحَمْدُ لِلّهِ.']

_tok = {'t': '', 'at': 0.0}
_lock = threading.Lock()


def token(bad=''):
    # gcloud may hand out a token that is already old: ask again every 5 minutes, and at once when Google
    # has refused the one in use (bad)
    with _lock:
        if time.time() - _tok['at'] > 300 or bad == _tok['t'] != '':
            for attempt in range(10):
                r = subprocess.run(['gcloud', 'auth', 'print-access-token'], capture_output=True, text=True)
                if r.returncode == 0 and r.stdout.strip():
                    _tok['t'], _tok['at'] = r.stdout.strip(), time.time()
                    break
                if not _tok['t']:
                    sys.exit('gcloud sign-in needed: run  gcloud auth login  and then this command again.')
                time.sleep(15)  # keep the old token (valid for up to an hour) and try again
        return _tok['t']


def say(text, voice, path):
    body = json.dumps({
        'input': {'text': text},
        'voice': {'languageCode': 'ar-XA', 'name': voice},
        'audioConfig': {'audioEncoding': 'MP3', 'speakingRate': RATE},
    }).encode()
    bad = ''
    for attempt in range(8):
        tok = token(bad)
        req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize', body, {
            'Authorization': f'Bearer {tok}', 'x-goog-user-project': PROJECT, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                path.write_bytes(base64.b64decode(json.load(r)['audioContent']))
                return True
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code == 401:  # the token has run out
                bad = tok
                time.sleep(min(60, 5 * 2 ** attempt))
                continue
            if e.code in (429, 500, 503):
                time.sleep(min(60, 2 ** attempt))
                continue
            parts = halves(text) if e.code == 400 else None
            if parts:  # "sentence too long": two recordings, one after the other
                a, b = Path(f'{path}.1'), Path(f'{path}.2')
                ok = say(parts[0], voice, a) and say(parts[1], voice, b)
                if ok:
                    path.write_bytes(a.read_bytes() + b.read_bytes())
                a.unlink(missing_ok=True)
                b.unlink(missing_ok=True)
                return ok
            print(f'\nERROR {e.code} for "{text}" ({voice}): {msg}')
            return False
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(min(60, 2 ** attempt))
    return False


def halves(text):
    """Split at the stop or comma nearest to the middle; None when there is no good place."""
    for marks in ('.؟!', '؛:،'):
        cuts = [i + 1 for i, c in enumerate(text[:-15]) if c in marks and i > 15]
        if cuts:
            m = min(cuts, key=lambda i: abs(i - len(text) / 2))
            return text[:m].strip(), text[m:].strip()
    gaps = [i for i, c in enumerate(text) if c == ' ']  # no mark at all: between two words
    if len(text) > 200 and gaps:
        m = min(gaps, key=lambda i: abs(i - len(text) / 2))
        return text[:m].strip(), text[m:].strip()
    return None


name = Path(sys.argv[1]).stem
items = json.loads(Path(sys.argv[1]).read_text())
Path('audio').mkdir(exist_ok=True)
Path('samples').mkdir(exist_ok=True)
# which voice made each file: a file is made again when its voice changes
vfile = Path('audio/voices.json')
made = json.loads(vfile.read_text()) if vfile.exists() else {}
done = []
count = [0]


def one(it):
    out = Path('audio') / f"{it['key']}.mp3"
    ok = (out.exists() and made.get(it['key']) == it['voice']) or say(it['text'], it['voice'], out)
    with _lock:
        if ok:
            made[it['key']] = it['voice']
            done.append(it['key'])
        count[0] += 1
        if count[0] % 50 == 0 or count[0] == len(items):
            vfile.write_text(json.dumps(made))  # progress is kept: a stopped run continues where it ended
        print(f'\r{count[0]}/{len(items)}', end='', flush=True)


with ThreadPoolExecutor(6) as ex:
    list(ex.map(one, items))
vfile.write_text(json.dumps(made))
print()
for v in SAMPLE_VOICES:
    for k, t in enumerate(SAMPLE_TEXTS, 1):
        p = Path('samples') / f'{v}-{k}.mp3'
        if not p.exists():
            say(t, f'ar-XA-Chirp3-HD-{v}', p)
Path('audio/new-keys.json').write_text(json.dumps(done))
z = f'yusr-audio-{name}.zip'
with zipfile.ZipFile(z, 'w') as f:
    for k in sorted(set(done)):
        f.write(Path('audio') / f'{k}.mp3')
    for p in [vfile, Path('audio/new-keys.json')]:
        f.write(p)
print(f'{"OK" if len(done) == len(items) else "NOT COMPLETE, run the same line again"}: {len(done)} of {len(items)} files. Zip: {z}')
