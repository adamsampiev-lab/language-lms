// Home's middle block (owner 2026-12-23): the hero stays on top and the levels and sections stay
// below; the switch «Самообучение / С репетитором» (tutors: «Подготовка / Занятия») changes only this.
import { useState, type ReactNode } from 'react';
import { cutTutor, useAccount } from '../backend';
import { useA } from '../acc-strings';
import { go } from '../router';
import { dayStamp, readDays, useProgress, useSettings } from '../store';
import { Icon } from './ui';
import { CodeField } from './CodeField';
import { ContactSheet } from './Contact';
import { Panel } from './shell';
import { JoinCard } from './LiveCode';
import { WeekCalendar } from './Week';
import { useClasses } from '../classes';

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
  const planned = useClasses()?.length;
  if (user?.tutorUid) return <MyTutor />;
  if (cutTutor(user)) return <NewCode />;
  // a lesson planned for a student without a tutor is shown too: it needs no code
  return (
    <>
      <JoinCard />
      {!!planned && <WeekCalendar staff={false} />}
      <FindTutor />
    </>
  );
}

function MyTutor() {
  const a = useA();
  return (
    <>
      <JoinCard />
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

/** The tutor has replaced the code: the new one brings everything back. */
function NewCode() {
  const a = useA();
  return (
    <Panel className="promo-card">
      <h3 className="display">{a('cutShort')}</h3>
      <p>{a('cutNote')}</p>
      <div className="promo-code">
        <CodeField />
      </div>
    </Panel>
  );
}

/** No tutor yet: what lessons with a tutor give, a trial lesson and the tutor's code. */
function FindTutor() {
  const a = useA();
  const [ask, setAsk] = useState(false);
  return (
    <Panel className="promo-card">
      <h3 className="display">{a('mPromoT')}</h3>
      <ul className="promo-list">
        <li>{a('mPromo1')}</li>
        <li>{a('mPromo2')}</li>
        <li>{a('mPromo3')}</li>
      </ul>
      <button className="btn block glow" onClick={() => setAsk(true)}>
        {a('mTrial')}
      </button>
      <div className="promo-code">
        <span className="muted small">{a('anyCode')}</span>
        <CodeField />
      </div>
      {ask && <ContactSheet onClose={() => setAsk(false)} />}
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
        <Icon name="users" /> {a('startNow')}
      </button>
    </>
  );
}
