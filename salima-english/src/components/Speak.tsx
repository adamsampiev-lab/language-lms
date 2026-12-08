import { useI18n } from '../i18n';

/** Reads English text aloud with the device voice. Placeholder until recorded audio exists. */
export function speak(text: string) {
  if (!('speechSynthesis' in window)) return;
  window.speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'en-GB';
  u.rate = 0.85;
  window.speechSynthesis.speak(u);
}

export function SpeakButton({ text, label }: { text: string; label?: string }) {
  const { t } = useI18n();
  return (
    <button type="button" className="speak" onClick={() => speak(text)} aria-label={`${label ?? t('speak.listen')}: ${text}`}>
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
        <path d="M11 5L6 9H2v6h4l5 4z" />
        <path d="M15.5 8.5a5 5 0 010 7M19 5a10 10 0 010 14" />
      </svg>
    </button>
  );
}
