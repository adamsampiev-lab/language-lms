import { useI18n } from '../i18n';
import { audioKey } from '../audioKey';

/**
 * Plays a human-sounding recording (public/audio/<key>.mp3, made by `npm run audio`) and falls back to the
 * device voice when no recording exists for that text. Always reads the fully vowelled text, whatever the
 * vowel-marks switch shows.
 */
const base = import.meta.env.BASE_URL;
let clips: Set<string> | null = null;
let player: HTMLAudioElement | null = null;

// Load the list of available recordings early, so playing stays instant (needed on iPhones).
if (typeof window !== 'undefined') {
  fetch(`${base}audio/manifest.json`)
    .then((r) => (r.ok ? r.json() : null))
    .then((m) => {
      clips = new Set(Object.keys(m?.clips ?? {}));
    })
    .catch(() => {
      clips = new Set();
    });
}

function robotVoice(text: string) {
  if (!('speechSynthesis' in window)) return;
  window.speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'ar-SA';
  u.rate = 0.8;
  window.speechSynthesis.speak(u);
}

export function speak(text: string) {
  if ('speechSynthesis' in window) window.speechSynthesis.cancel();
  player?.pause();
  const key = audioKey(text);
  if (clips?.has(key)) {
    player = new Audio(`${base}audio/${key}.mp3`);
    player.play().catch(() => robotVoice(text));
    return;
  }
  robotVoice(text);
}

export function SpeakButton({ text, label }: { text: string; label?: string }) {
  const { t } = useI18n();
  return (
    <button type="button" className="speak" onClick={() => speak(text)} aria-label={`${label ?? t('speak.listen')}`} title={t('speak.listen')}>
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M11 5L6 9H2v6h4l5 4z" />
        <path d="M15.5 8.5a5 5 0 010 7M19 5a10 10 0 010 14" />
      </svg>
    </button>
  );
}
