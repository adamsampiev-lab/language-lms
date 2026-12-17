// Live lessons with a tutor, without a backend: the app opens the meeting in Zoom, Google Meet,
// Yandex Telemost, Jitsi, Telegram or WhatsApp. Students paste the link their tutor sent;
// tutors create a meeting in one tap and send the link to the student.
import { openBoard } from '../components/Board';
import { useState } from 'react';
import { TUTOR } from '../config';
import { useI18n } from '../i18n';
import { setSetting, useProgress, useSettings } from '../store';
import { Icon } from '../components/ui';
import { Eyebrow, Panel, PillToggle, Shell } from '../components/shell';
import { useAccount } from '../backend';
import { CodeLesson } from '../components/LiveCode';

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
const isUrl = (s: string) => /^https?:\/\/\S+$/i.test(s.trim());
const open = (url: string) => window.open(url, '_blank', 'noopener');
const jitsiRoom = () => `https://meet.jit.si/Yusr-${Math.random().toString(36).slice(2, 8)}-${Date.now().toString(36).slice(-4)}`;

export function Logo({ p, size = 44 }: { p: Platform; size?: number }) {
  return (
    <span className="plogo" style={{ background: p.color, width: size, height: size, fontSize: size * 0.46 }} aria-hidden="true">
      {p.letter}
    </span>
  );
}

export function Live() {
  const { t } = useI18n();
  const s = useSettings();
  const { user } = useAccount();
  const tutor = user ? user.role !== 'student' : s.role === 'tutor';
  return (
    <Shell>
      <div className="reveal">
        <Eyebrow>{t('modeTutor')}</Eyebrow>
        <h1 className="display page-title">{t('live')}</h1>
        <p className="lead">{tutor ? t('startHint') : t('liveIntro')}</p>
        {!user && <div className="live-role">
          <PillToggle
            options={[
              ['student', t('iAmStudent')],
              ['tutor', t('iAmTutor')],
            ]}
            value={s.role}
            onChange={(v) => setSetting('role', v as 'student' | 'tutor')}
          />
        </div>}
      </div>
      <CodeLesson tutor={tutor} />
      {tutor ? <TutorSide /> : <StudentSide />}
    </Shell>
  );
}

function StudentSide() {
  const { t, lang } = useI18n();
  const s = useSettings();
  const prog = useProgress();
  const [link, setLink] = useState(s.lessonLink);
  const p = detect(link);
  const ok = isUrl(link);
  const bookMsg = encodeURIComponent(t('bookText'));
  return (
    <>
      <Panel className="join-card reveal">
        <label className="join-label">{t('pasteHint')}</label>
        <div className="join-row">
          <span className="join-icon">{p ? <Logo p={p} size={36} /> : <Icon name="link" />}</span>
          <input
            className="join-input"
            inputMode="url"
            placeholder={t('pasteLink')}
            value={link}
            onChange={(e) => {
              setLink(e.target.value);
              if (isUrl(e.target.value)) setSetting('lessonLink', e.target.value.trim());
            }}
          />
        </div>
        <button className="btn block glow" disabled={!ok} onClick={() => open(link.trim())}>
          <Icon name="video" /> {p ? `${t('joinVia')} ${p.name[lang]}` : t('join')}
        </button>
      </Panel>
      <div className="live-cards reveal">
        <Panel className="mini-card" onClick={() => openBoard('live', t('live'))}>
          <Icon name="board" />
          <span className="mini-title">{t('board')}</span>
          <span className="muted small">{t('boardCardText')}</span>
        </Panel>
        {prog.last && (
          <Panel className="mini-card" onClick={() => (location.hash = `/lesson/${prog.last!.unit}/${prog.last!.lesson}?s=${prog.last!.step}`)}>
            <Icon name="pen" />
            <span className="mini-title">{t('homework')}</span>
            <span className="muted small">{t('homeworkText')}</span>
          </Panel>
        )}
      </div>
      <Panel className="join-card reveal">
        <span className="join-label">
          <Icon name="calendar" /> {t('bookTutor')}
        </span>
        <div className="contact-row">
          {TUTOR.telegram && (
            <a className="btn" href={`https://t.me/${TUTOR.telegram}?text=${bookMsg}`} target="_blank" rel="noopener">
              <Icon name="send" /> Telegram
            </a>
          )}
          {TUTOR.whatsapp && (
            <a className="btn ghost" href={`https://wa.me/${TUTOR.whatsapp}?text=${bookMsg}`} target="_blank" rel="noopener">
              <Icon name="send" /> WhatsApp
            </a>
          )}
          <a className="btn ghost" href={`mailto:${TUTOR.email}?subject=${encodeURIComponent(t('bookTutor'))}&body=${bookMsg}`}>
            <Icon name="mail" /> {t('email')}
          </a>
        </div>
      </Panel>
    </>
  );
}

function TutorSide() {
  const { t } = useI18n();
  return (
    <>
      <TutorRoom />
      <Panel className="mini-card reveal" onClick={() => openBoard('live', t('live'))}>
        <Icon name="board" />
        <span className="mini-title">{t('board')}</span>
        <span className="muted small">{t('boardCardText')}</span>
      </Panel>
    </>
  );
}

function TutorRoom() {
  const { t } = useI18n();
  const [link, setLink] = useState('');
  const [copied, setCopied] = useState(false);
  const ok = isUrl(link);
  const text = encodeURIComponent(`${t('live')}: ${link.trim()}`);
  return (
    <Panel className="join-card reveal">
      <label className="join-label">{t('startLesson')}</label>
      <div className="quick-row">
        {PLATFORMS.filter((p) => p.create || p.id === 'jitsi').map((p) => (
          <button
            key={p.id}
            className="quick"
            onClick={() => {
              const url = p.id === 'jitsi' ? jitsiRoom() : p.create!;
              if (p.id === 'jitsi') setLink(url);
              open(url);
            }}
          >
            <Logo p={p} size={32} />
            <span>{p.name.en.replace('Yandex ', '')}</span>
          </button>
        ))}
      </div>
      <div className="join-row">
        <span className="join-icon">
          <Icon name="link" />
        </span>
        <input className="join-input" inputMode="url" placeholder={t('pasteLink')} value={link} onChange={(e) => setLink(e.target.value)} />
      </div>
      <div className="share-row">
        <button className="btn" disabled={!ok} onClick={() => open(`https://t.me/share/url?url=${encodeURIComponent(link.trim())}&text=${encodeURIComponent(t('live'))}`)}>
          <Icon name="send" /> Telegram
        </button>
        <button className="btn ghost" disabled={!ok} onClick={() => open(`https://wa.me/?text=${text}`)}>
          <Icon name="send" /> WhatsApp
        </button>
        <a
          className={`btn ghost ${ok ? '' : 'disabled'}`}
          aria-disabled={!ok}
          href={ok ? `mailto:?subject=${encodeURIComponent(t('live'))}&body=${text}` : undefined}
        >
          <Icon name="mail" /> {t('email')}
        </a>
        <button
          className="btn ghost"
          disabled={!ok}
          onClick={() => {
            navigator.clipboard?.writeText(link.trim());
            setCopied(true);
            setTimeout(() => setCopied(false), 1500);
          }}
        >
          <Icon name="copy" /> {copied ? t('copied') : t('copy')}
        </button>
      </div>
    </Panel>
  );
}
