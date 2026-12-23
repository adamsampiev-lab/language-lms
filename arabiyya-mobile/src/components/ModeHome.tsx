// Home's middle block (owner 2026-12-23): the hero stays on top and the levels and sections stay
// below; the switch «Самообучение / С репетитором» (tutors: «Подготовка / Занятия») changes only this.
import { useEffect, useState, type ReactNode } from 'react';
import { backend, tutorCard, useAccount, type Submission, type TutorCard } from '../backend';
import { useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { dayStamp, readDays, setSetting, useProgress, useSettings } from '../store';
import { TUTOR } from '../config';
import { Icon } from './ui';
import { Panel } from './shell';
import { CalendarCard, upcoming, useClasses } from '../pages/Calendar';
import { useMyTasks } from '../pages/Tasks';
import { taskState } from './Assign';
import { InboxCard, TutorRequests } from '../pages/Home';

const GOAL = 10; // steps a day

export function ModeMiddle() {
  const { mode } = useSettings();
  const { user } = useAccount();
  const staff = !!user && user.role !== 'student';
  const body = staff ? (mode === 'tutor' ? <TutorLessons /> : <TutorPrep />) : mode === 'tutor' ? <WithTutor /> : <SelfStudy />;
  return (
    <section key={`${staff}-${mode}`} className="mode-mid">
      {body}
    </section>
  );
}

function Card({ icon, title, text, onClick, children, badge }: { icon: string; title: ReactNode; text?: ReactNode; onClick?: () => void; children?: ReactNode; badge?: number }) {
  return (
    <Panel className="feature" onClick={onClick}>
      <span className="feature-icon">
        <Icon name={icon} />
      </span>
      <span className="feature-t">
        <span className="feature-title">
          {title} {!!badge && <span className="count-badge">{badge}</span>}
        </span>
        {text && <span className="muted">{text}</span>}
        {children}
      </span>
      {onClick && (
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
      )}
    </Panel>
  );
}

// ---- student, self-study ----
function SelfStudy() {
  const a = useA();
  const prog = useProgress();
  const { user } = useAccount();
  const days = readDays();
  const today = days[dayStamp()] ?? 0;
  let streak = 0;
  for (let i = today ? 0 : 1; i < 400; i++) {
    if (days[dayStamp(Date.now() - i * 86400000)]) streak++;
    else break;
  }
  const lessons = Object.keys(prog.done).length;
  return (
    <>
      {user?.tutorUid && <TutorStrip />}
      <div className="mode-two">
        <Panel className="stat">
          <span className="muted">{a('mStreak')}</span>
          <b className="stat-n">🔥 {streak}</b>
          <span className="muted small">{a('mStreakDays')}</span>
        </Panel>
        <Panel className="stat">
          <span className="muted">{a('mGoal')}</span>
          <b className="stat-n">
            {Math.min(today, GOAL)}/{GOAL}
          </b>
          <span className="goal-bar">
            <i style={{ width: `${Math.min(100, (today / GOAL) * 100)}%` }} />
          </span>
          <span className="muted small">{a('mGoalSteps')}</span>
        </Panel>
      </div>
      <Card icon="cards" title={a('mReview')} text={lessons ? a('mReviewText').replace('{n}', String(lessons)) : a('mReviewNone')} onClick={() => go('/words')} />
    </>
  );
}

/** A linked student in self-study: one thin line about the tutor and the next lesson. */
function TutorStrip() {
  const a = useA();
  const { lang } = useI18n();
  const { user } = useAccount();
  const list = useClasses();
  const [card, setCard] = useState<TutorCard | null>(null);
  useEffect(() => {
    if (user?.tutorUid) tutorCard(user.tutorUid).then(setCard, () => {});
  }, [user?.tutorUid]);
  const next = list ? upcoming(list, Date.now() - 30 * 60000, Date.now() + 30 * 86400000)[0] : undefined;
  const loc = lang === 'ar' ? 'ar' : lang === 'ru' ? 'ru-RU' : 'en-GB';
  return (
    <button className="tutor-strip" onClick={() => setSetting('mode', 'tutor')}>
      <Icon name="account" />
      <span>
        {a('mYourTutor')}
        {(card?.name || next?.c.tutorName) && (
          <>
            : <b>{card?.name || next?.c.tutorName}</b>
          </>
        )}
        {next && ` · ${new Date(next.at).toLocaleString(loc, { weekday: 'short', hour: '2-digit', minute: '2-digit' })}`}
      </span>
      <span className="accent">{a('mOpen')} →</span>
    </button>
  );
}

// ---- student, with a tutor ----
function WithTutor() {
  const { user } = useAccount();
  if (!user?.tutorUid) return <FindTutor />;
  return <MyTutor uid={user.tutorUid} />;
}

function MyTutor({ uid }: { uid: string }) {
  const a = useA();
  const prog = useProgress();
  const tasks = useMyTasks();
  const [card, setCard] = useState<TutorCard | null>(null);
  const [checked, setChecked] = useState<Submission[]>([]);
  useEffect(() => {
    tutorCard(uid).then(setCard, () => {});
    backend()
      .then((b) => b.listSubmissions(false))
      .then((l) => setChecked(l.filter((x) => x.status === 'checked').sort((x, y) => (y.checkedAt ?? 0) - (x.checkedAt ?? 0)).slice(0, 3)), () => {});
  }, [uid]);
  const open = (tasks ?? []).filter((x) => !taskState(x, prog.hw[`${x.unit}/${x.lesson}`] ?? []).done);
  return (
    <>
      <CalendarCard staff={false} always />
      <Card icon="pen" title={a('myTasks')} badge={open.length} text={open.length ? open.slice(0, 2).map((x) => x.title).join(' · ') : a('mNoTasks')} onClick={() => go('/tasks')} />
      {checked.length > 0 && (
        <Card icon="check" title={a('mChecked')} onClick={() => go('/tasks')}>
          <span className="mode-list">
            {checked.map((x) => (
              <span key={x.id}>
                <span>{x.title}</span>
                <b className="ok-txt">{[x.grade, x.comment && `«${x.comment.slice(0, 30)}»`].filter(Boolean).join(' · ')}</b>
              </span>
            ))}
          </span>
        </Card>
      )}
      {card && (card.telegram || card.whatsapp || card.email) && (
        <Card icon="account" title={`${a('mYourTutor')}: ${card.name}`}>
          <span className="btn-row tight">
            {card.telegram && (
              <a className="btn ghost small" href={`https://t.me/${card.telegram}`} target="_blank" rel="noopener">
                Telegram
              </a>
            )}
            {card.whatsapp && (
              <a className="btn ghost small" href={`https://wa.me/${card.whatsapp}`} target="_blank" rel="noopener">
                WhatsApp
              </a>
            )}
            {card.email && (
              <a className="btn ghost small" href={`mailto:${card.email}`}>
                E-mail
              </a>
            )}
          </span>
        </Card>
      )}
    </>
  );
}

/** No tutor yet: what lessons with a tutor give, a trial lesson and the tutor's code. */
function FindTutor() {
  const a = useA();
  const [code, setCode] = useState('');
  const trial = () => {
    const msg = encodeURIComponent(a('mTrialMsg'));
    if (TUTOR.telegram) window.open(`https://t.me/${TUTOR.telegram}?text=${msg}`, '_blank', 'noopener');
    else if (TUTOR.whatsapp) window.open(`https://wa.me/${TUTOR.whatsapp}?text=${msg}`, '_blank', 'noopener');
    else if (TUTOR.email) location.href = `mailto:${TUTOR.email}?subject=${msg}`;
  };
  const ok = code.trim().length >= 4;
  return (
    <Panel className="promo-card">
      <h3 className="display">{a('mPromoT')}</h3>
      <ul className="promo-list">
        <li>{a('mPromo1')}</li>
        <li>{a('mPromo2')}</li>
        <li>{a('mPromo3')}</li>
      </ul>
      <button className="btn block glow" onClick={trial}>
        {a('mTrial')}
      </button>
      <div className="promo-code">
        <span className="muted small">{a('mHaveCode')}</span>
        <div className="code-row">
          <input className="code-input" value={code} maxLength={12} placeholder="ABC123" onChange={(e) => setCode(e.target.value.toUpperCase().replace(/[^A-Z0-9]/g, ''))} onKeyDown={(e) => e.key === 'Enter' && ok && go(`/invite/${code}`)} />
          <button className="btn" disabled={!ok} onClick={() => go(`/invite/${code}`)}>
            {a('mLink')}
          </button>
        </div>
      </div>
    </Panel>
  );
}

// ---- tutor ----
function TutorPrep() {
  const { t } = useI18n();
  const a = useA();
  return (
    <>
      <Card icon="pen" title={t('studio')} text={t('studioCardText')} onClick={() => go('/studio')} />
      <Card icon="video" title={a('mVideos')} text={a('mVideosText')} onClick={() => go('/studio/videos')} />
    </>
  );
}

function TutorLessons() {
  const a = useA();
  const { user } = useAccount();
  return (
    <>
      <CalendarCard staff always />
      {user?.role === 'admin' && <TutorRequests />}
      <InboxCard />
      <Card icon="person" title={a('users')} text={a('mStudentsText')} onClick={() => go('/users')} />
      <Card icon="video" title={a('codeLesson')} text={a('mCodeText')} onClick={() => go('/live')} />
    </>
  );
}
