// Home's middle block (owner 2026-12-23): the hero stays on top and the levels and sections stay
// below; the switch «Самообучение / С репетитором» (tutors: «Подготовка / Занятия») changes only this.
import { useState, type ReactNode } from 'react';
import { useAccount } from '../backend';
import { useA } from '../acc-strings';
import { go } from '../router';
import { dayStamp, readDays, useProgress, useSettings } from '../store';
import { TUTOR } from '../config';
import { Icon } from './ui';
import { Panel } from './shell';
import { WeekCalendar } from '../pages/Calendar';

const GOAL = 10; // steps a day

export function ModeMiddle() {
  const { mode } = useSettings();
  const { user } = useAccount();
  const staff = !!user && user.role !== 'student';
  const body = staff ? <TutorHome /> : mode === 'tutor' ? <WithTutor /> : <SelfStudy />;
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

// ---- student, with a tutor ----
function WithTutor() {
  const { user } = useAccount();
  if (!user?.tutorUid) return <FindTutor />;
  return <MyTutor />;
}

function MyTutor() {
  const a = useA();
  return (
    <>
      <WeekCalendar staff={false} />
      <div className="acc-links home-tiles">
        <Panel className="mini-card" onClick={() => go('/live')}>
          <Icon name="video" />
          <span className="mini-title">{a('codeLesson')}</span>
        </Panel>
      </div>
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

// ---- tutor and admin: one screen ----
function TutorHome() {
  const a = useA();
  return (
    <>
      <WeekCalendar staff />
      <button className="btn ghost block start-now" onClick={() => go('/live')}>
        <Icon name="video" /> {a('startNow')}
      </button>
    </>
  );
}
