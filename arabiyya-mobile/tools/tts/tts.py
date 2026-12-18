"""Voice a list of Arabic texts with Google Cloud Text-to-Speech (Chirp 3 HD). Runs in Cloud Shell:
   python3 tts.py b1u01-l1.json
Uses your gcloud sign-in (no keys). Writes audio/<key>.mp3, audio/new-keys.json and voice samples
in samples/, then packs everything into yusr-audio-<list name>.zip for download."""
import base64, json, subprocess, sys, time, urllib.request, urllib.error, zipfile
from pathlib import Path

PROJECT = 'yusr-arabic'
RATE = 0.9  # a little slower than normal, for learners
SAMPLE_VOICES = ['Charon', 'Puck', 'Fenrir', 'Orus', 'Kore', 'Aoede', 'Leda', 'Zephyr']
SAMPLE_TEXTS = ['السَّلامُ عَلَيْكُمْ. كَيْفَ حالُكَ؟', 'اِسْمي خالِد. بِخَيْرٍ، وَالحَمْدُ لِلّهِ.']

token = subprocess.check_output(['gcloud', 'auth', 'print-access-token'], text=True).strip()


def say(text, voice, path):
    body = json.dumps({
        'input': {'text': text},
        'voice': {'languageCode': 'ar-XA', 'name': voice},
        'audioConfig': {'audioEncoding': 'MP3', 'speakingRate': RATE},
    }).encode()
    req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize', body, {
        'Authorization': f'Bearer {token}', 'x-goog-user-project': PROJECT, 'Content-Type': 'application/json'})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                path.write_bytes(base64.b64decode(json.load(r)['audioContent']))
                return True
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code in (429, 500, 503):
                time.sleep(2 ** attempt)
                continue
            print(f'\nERROR {e.code} for "{text}" ({voice}): {msg}')
            return False
    return False


name = Path(sys.argv[1]).stem
items = json.loads(Path(sys.argv[1]).read_text())
Path('audio').mkdir(exist_ok=True)
Path('samples').mkdir(exist_ok=True)
# which voice made each file: a file is made again when its voice changes
vfile = Path('audio/voices.json')
made = json.loads(vfile.read_text()) if vfile.exists() else {}
done = []
for i, it in enumerate(items, 1):
    out = Path('audio') / f"{it['key']}.mp3"
    if (out.exists() and made.get(it['key']) == it['voice']) or say(it['text'], it['voice'], out):
        made[it['key']] = it['voice']
        done.append(it['key'])
    vfile.write_text(json.dumps(made))
    print(f'\r{i}/{len(items)}', end='', flush=True)
print()
for v in SAMPLE_VOICES:
    for k, t in enumerate(SAMPLE_TEXTS, 1):
        p = Path('samples') / f'{v}-{k}.mp3'
        if not p.exists():
            say(t, f'ar-XA-Chirp3-HD-{v}', p)
Path('audio/new-keys.json').write_text(json.dumps(done))
z = f'yusr-audio-{name}.zip'
with zipfile.ZipFile(z, 'w') as f:
    for p in sorted(Path('audio').glob('*')) + sorted(Path('samples').glob('*.mp3')):
        f.write(p)
print(f'OK: {len(done)} of {len(items)} files, voice samples in samples/. Zip: {z}')
