"""Put the recordings made by tts.py into the web app before a deploy.
Runs in Cloud Shell, in the unzipped app folder:
   python3 add_audio.py              (recordings in ~/cay-tts/audio)
   python3 add_audio.py other/audio
Writes build/web/voice/<key>.mp3 and voice/index.json. Every dialogue also
gets one recording with all its lines, with a short pause between them."""
import hashlib, json, sys
from pathlib import Path

src = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / 'cay-tts/audio'
web = Path('build/web')
out = web / 'voice'
SILENT = {'pamuk'}  # as in lib/data/voice.dart
PAUSE = 0.35  # seconds between two lines

RATES = {3: (44100, 48000, 32000), 2: (22050, 24000, 16000), 0: (11025, 12000, 8000)}
KBPS1 = (0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320)
KBPS2 = (0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160)


def frames(data):
    """The sound frames of an MP3: (header, bytes, samples, rate). The "Xing"
    and "Info" frames hold the length of one clip, which is wrong once clips
    are joined, so they are left out."""
    i = 0
    if data[:3] == b'ID3':
        i = 10 + (data[6] << 21 | data[7] << 14 | data[8] << 7 | data[9])
    while i + 4 <= len(data):
        h = data[i:i + 4]
        version, layer = h[1] >> 3 & 3, h[1] >> 1 & 3
        br, sr = h[2] >> 4, h[2] >> 2 & 3
        if h[0] != 0xFF or h[1] & 0xE0 != 0xE0 or version == 1 or layer != 1 or br in (0, 15) or sr == 3:
            i += 1
            continue
        rate = RATES[version][sr]
        kbps, samples = (KBPS1[br], 1152) if version == 3 else (KBPS2[br], 576)
        size = samples // 8 * kbps * 1000 // rate + (h[2] >> 1 & 1)
        f = data[i:i + size]
        if len(f) < size:
            return
        if b'Xing' not in f[:48] and b'Info' not in f[:48]:
            yield h, f, samples, rate
        i += size


def join(clips):
    data = b''
    for n, clip in enumerate(clips):
        fs = list(frames(clip))
        if not fs:
            sys.exit('A recording is not a readable MP3. Send this message to Claude.')
        if n:
            h, f, samples, rate = fs[0]
            data += (h + bytes(len(f) - 4)) * round(PAUSE * rate / samples)
        data += b''.join(f for _, f, _, _ in fs)
    return data


def key(speaker, text):
    return hashlib.sha1(f'{speaker}|{text}'.encode()).hexdigest()[:16]


if not (web / 'index.html').exists():
    sys.exit('Run this in the unzipped cay-turkce folder.')
if not (src / 'made.json').exists():
    sys.exit(f'No recordings in {src}. Make them first with tts.py.')
made = json.loads((src / 'made.json').read_text())
out.mkdir(exist_ok=True)
keys, version = [], hashlib.sha1()
for k in sorted(made):
    f = src / f'{k}.mp3'
    if not f.exists():
        continue
    data = f.read_bytes()
    (out / f'{k}.mp3').write_bytes(b''.join(fr for _, fr, _, _ in frames(data)) or data)
    keys.append(k)
    version.update(f'{k}{made[k]}'.encode())

have, dialogues, missing = set(keys), 0, 0
for p in sorted((web / 'assets/assets/content').glob('*/unit-*/lesson-*.json')):
    for s in json.loads(p.read_text())['sections']:
        if s['type'] != 'roleplayDialogue':
            continue
        lines = [key(ln['speaker'], ln['tr']) for ln in s['lines'] if ln.get('speaker') not in SILENT]
        if not lines or not have.issuperset(lines):
            missing += 1
            continue
        k = key('dialogue', ','.join(lines))
        (out / f'{k}.mp3').write_bytes(join([(src / f'{x}.mp3').read_bytes() for x in lines]))
        keys.append(k)
        dialogues += 1

(out / 'index.json').write_text(json.dumps({'v': version.hexdigest()[:8], 'keys': keys}, separators=(',', ':')))
size = sum(f.stat().st_size for f in out.glob('*.mp3')) / 1e6
print(f'Recordings in the app: {len(have)} clips and {dialogues} whole dialogues, {size:.0f} MB.')
if missing:
    print(f'{missing} dialogues have lines without a recording yet: run tts.py again, then this.')
