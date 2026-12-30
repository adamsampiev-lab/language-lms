// Video-call platforms: names, colours, link detection, 'new meeting' pages.
export interface Platform {
  id: string;
  name: { ru: string; en: string; ar: string };
  color: string;
  letter: string;
  match: RegExp;
  create?: string; // opens a new meeting
}

export const PLATFORMS: Platform[] = [
  { id: 'zoom', name: { ru: 'Zoom', en: 'Zoom', ar: 'زووم' }, color: '#2D8CFF', letter: 'Z', match: /zoom\.(us|com)/i, create: 'https://zoom.us/start/videomeeting' },
  { id: 'meet', name: { ru: 'Google Meet', en: 'Google Meet', ar: 'جوجل ميت' }, color: '#00897B', letter: 'M', match: /meet\.google\.com/i, create: 'https://meet.google.com/new' },
  { id: 'telemost', name: { ru: 'Яндекс Телемост', en: 'Yandex Telemost', ar: 'ياندكس تيليموست' }, color: '#FC3F1D', letter: 'Я', match: /telemost\.yandex|telemost\.360\.yandex/i, create: 'https://telemost.yandex.ru/' },
  { id: 'jitsi', name: { ru: 'Jitsi Meet', en: 'Jitsi Meet', ar: 'جيتسي' }, color: '#1D76BA', letter: 'J', match: /meet\.jit\.si|jitsi/i },
  { id: 'telegram', name: { ru: 'Telegram', en: 'Telegram', ar: 'تيليجرام' }, color: '#229ED9', letter: 'T', match: /t\.me|telegram/i },
  { id: 'whatsapp', name: { ru: 'WhatsApp', en: 'WhatsApp', ar: 'واتساب' }, color: '#25D366', letter: 'W', match: /wa\.me|whatsapp/i },
  { id: 'skype', name: { ru: 'Skype / Teams', en: 'Skype / Teams', ar: 'سكايب / تيمز' }, color: '#5059C9', letter: 'S', match: /skype|teams\.(microsoft|live)/i },
];

export const detect = (url: string) => PLATFORMS.find((p) => p.match.test(url));
export const jitsiRoom = () => `https://meet.jit.si/Yusr-${Math.random().toString(36).slice(2, 8)}-${Date.now().toString(36).slice(-4)}`;

/** Where a new link comes from: the platform of the present one, else Google Meet. Jitsi rooms are made
 *  here; the others open their «new meeting» page (call inside a tap) and '' is returned: paste the link. */
export const linkMaker = (url: string, plat = '') => {
  const p = detect(url) ?? PLATFORMS.find((x) => x.id === plat);
  return p && (p.create || p.id === 'jitsi') ? p : PLATFORMS.find((x) => x.id === 'meet')!;
};
export function newLink(p: Platform): string {
  if (p.id === 'jitsi') return jitsiRoom();
  window.open(p.create, '_blank', 'noopener');
  return '';
}

export function Logo({ p, size = 44 }: { p: Platform; size?: number }) {
  return (
    <span className="plogo" style={{ background: p.color, width: size, height: size, fontSize: size * 0.46 }} aria-hidden="true">
      {p.letter}
    </span>
  );
}

