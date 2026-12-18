"""Rebuild public/audio/manifest.json from the mp3 files: {key: tag}, tag = first 8 hex of the file's md5.
The app asks for audio/<key>.mp3?v=<tag>, so a re-voiced file gets a new URL and no browser or
service worker can keep playing the old one.   python3 tools/tts/manifest.py"""
import hashlib, json
from pathlib import Path

d = Path(__file__).resolve().parents[2] / 'public' / 'audio'
m = {f.stem: hashlib.md5(f.read_bytes()).hexdigest()[:8] for f in sorted(d.glob('*.mp3'))}
(d / 'manifest.json').write_text(json.dumps(m, separators=(',', ':')))
print('manifest', len(m))
