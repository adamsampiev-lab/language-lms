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

export { PLATFORMS, detect, Logo, type Platform } from '../components/platforms';
import { detect, Logo } from '../components/platforms';
const isUrl = (s: string) => /^https?:\/\/\S+$/i.test(s.trim());
const open = (url: string) => window.open(url, '_blank', 'noopener');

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
      <Panel className="mini-card reveal" onClick={() => openBoard('live', t('live'))}>
        <Icon name="board" />
        <span className="mini-title">{t('board')}</span>
        <span className="muted small">{t('boardCardText')}</span>
      </Panel>
    </>
  );
}
