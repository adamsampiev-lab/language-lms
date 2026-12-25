// Live lessons with a tutor, without a backend: the app opens the meeting in Zoom, Google Meet,
// Yandex Telemost, Jitsi, Telegram or WhatsApp. Students paste the link their tutor sent;
// tutors create a meeting in one tap and send the link to the student.
import { openBoard } from '../components/BoardHost';
import { useState } from 'react';
import { useI18n } from '../i18n';
import { setSetting, useProgress, useSettings } from '../store';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Eyebrow, Panel, Shell } from '../components/shell';
import { useAccount } from '../backend';
import { CodeLesson } from '../components/LiveCode';

import { detect, Logo } from '../components/platforms';
const isUrl = (s: string) => /^https?:\/\/\S+$/i.test(s.trim());
const open = (url: string) => window.open(url, '_blank', 'noopener');

export function Live() {
  const { t } = useI18n();
  const { user } = useAccount();
  const tutor = !!user && user.role !== 'student';
  return (
    <Shell>
      <div className="reveal">
        <Eyebrow>{t('modeTutor')}</Eyebrow>
        <h1 className="display page-title">{t('live')}</h1>
        <p className="lead">{tutor ? t('startHint') : t('liveIntro')}</p>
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
      {prog.last && (
        <Panel className="mini-card reveal" onClick={() => go(`/lesson/${prog.last!.unit}/${prog.last!.lesson}?s=${prog.last!.step}`)}>
          <Icon name="pen" />
          <span className="mini-title">{t('homework')}</span>
          <span className="muted small">{t('homeworkText')}</span>
        </Panel>
      )}
    </>
  );
}

function TutorSide() {
  const { t } = useI18n();
  return (
    <Panel className="mini-card reveal" onClick={() => openBoard('live', t('live'))}>
      <Icon name="board" />
      <span className="mini-title">{t('board')}</span>
      <span className="muted small">{t('boardCardText')}</span>
    </Panel>
  );
}
