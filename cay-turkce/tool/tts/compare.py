"""Same Turkish lines in three engines, to choose one. Runs in Cloud Shell:  python3 compare.py
Writes cay-compare.zip with compare.html."""
import base64, html, json, subprocess, time, urllib.request, urllib.error, zipfile
from pathlib import Path

PROJECT = 'cay-turkce'
ENGINES = [('chirp', 'Current voices (Chirp 3 HD)', None),
           ('flash', 'Gemini 2.5 Flash TTS, with acting direction', 'gemini-2.5-flash-tts'),
           ('pro', 'Gemini 2.5 Pro TTS, with acting direction', 'gemini-2.5-pro-tts')]
BASE = ('Speak natural everyday Turkish, as a native speaker from Istanbul, with lively, realistic intonation. '
        'This is for beginners, so stay clear and a little slower than usual. ')
WHO = {'Kore': 'You are Elif, a cheerful young waitress in a tea garden.',
       'Charon': 'You are Murat Bey, a warm, joking older man who runs a tea garden.',
       'Puck': 'You are Tom, a curious, enthusiastic young foreign student.',
       'Aoede': 'You are a friendly teacher reading to a student.'}
CLIPS = [
    ('A new customer', [('Kore', 'Merhaba! Hoş geldiniz!'), ('Puck', 'Hoş bulduk! Merhaba.'),
                        ('Kore', 'Ben Elif. Senin adın ne?'), ('Puck', 'Benim adım Tom.'),
                        ('Puck', 'Aa! Bu ne? Bu bir kedi mi?'), ('Kore', 'Evet, bu bir kedi. Onun adı Pamuk.'),
                        ('Puck', 'Pamuk mu? Çok tatlı!')]),
    ('A joke from Murat Bey', [('Charon', 'İki öğrenci, iki çay!'),
                               ('Charon', 'Ha ha! Pamuk da öğrenci mi? Hayır, Pamuk İstanbullu bir kedi!')]),
    ('A reading text', [('Aoede', 'Bu Elif. Elif garson. Bu Murat Bey. Murat Bey çok komik. O da Pamuk. '
                                  'Pamuk bir kedi. Pamuk siyah değil, beyaz. Pamuk çok tembel!')]),
    ('Single words', [('Aoede', 'şeker')]),
]


def token():
    return subprocess.run(['gcloud', 'auth', 'print-access-token'], capture_output=True, text=True).stdout.strip()


def say(text, voice, model):
    if model:
        inp = {'prompt': BASE + WHO[voice], 'text': text}
        v = {'languageCode': 'tr-TR', 'name': voice, 'modelName': model}
        audio = {'audioEncoding': 'MP3'}
    else:
        inp = {'text': text}
        v = {'languageCode': 'tr-TR', 'name': f'tr-TR-Chirp3-HD-{voice}'}
        audio = {'audioEncoding': 'MP3', 'speakingRate': 0.9}
    body = json.dumps({'input': inp, 'voice': v, 'audioConfig': audio}).encode()
    for attempt in range(7):
        req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize', body, {
            'Authorization': f'Bearer {token()}', 'x-goog-user-project': PROJECT, 'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return base64.b64decode(json.load(r)['audioContent'])
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:400]
            if e.code in (429, 500, 503):
                time.sleep(min(60, 5 * 2 ** attempt))
                continue
            print(f'\nERROR {e.code} ({model or "chirp"}): {msg}')
            return None
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(5)
    return None


Path('compare').mkdir(exist_ok=True)
page = ['<!doctype html><meta charset=utf-8><title>Compare voices</title>',
        '<style>body{font:16px sans-serif;max-width:720px;margin:24px auto;padding:0 12px}p{margin:8px 0}</style>']
files = []
for n, (title, lines) in enumerate(CLIPS):
    page.append(f'<h2>{html.escape(title)}</h2><p>{html.escape(" ".join(t for _, t in lines))}</p>')
    for eid, label, model in ENGINES:
        print(f'{title}: {label}', flush=True)
        out = Path('compare') / f'{n}-{eid}.mp3'
        if not out.exists():
            clips = [say(t, v, model) for v, t in lines]
            if all(clips):
                out.write_bytes(b''.join(clips))
        if out.exists():
            files.append(out)
            page.append(f'<p><b>{label}</b><br><audio controls src="{out.as_posix()}"></audio></p>')
with zipfile.ZipFile('cay-compare.zip', 'w') as f:
    for p in files:
        f.write(p)
    f.writestr('compare.html', '\n'.join(page))
print(f'OK: {len(files)} of {len(CLIPS) * len(ENGINES)} clips in cay-compare.zip')
