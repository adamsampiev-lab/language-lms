// Home: photo hero card with "Continue", then the four books as level cards, then Words.
import { openBoard } from '../components/Board';
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress, useSettings } from '../store';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Eyebrow, Footer, Panel, Shell } from '../components/shell';
import { KIND } from '../strings';
import { imgUrl } from '../content';
import { backend, useAccount } from '../backend';
import { useEffect, useState } from 'react';
import { useMyTasks } from './Tasks';
import { useInboxCount } from './Inbox';
import { OccCard, upcoming, useClasses } from './Calendar';
import { useA } from '../acc-strings';
import { taskState } from '../components/Assign';

export function Home() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const { mode, lessonLink } = useSettings();
  const { user } = useAccount();
  const a = useA();
  const tasks = useMyTasks();
  const openTasks = (tasks ?? []).filter((x) => !taskState(x, prog.hw[`${x.unit}/${x.lesson}`] ?? []).done).length;
  if (!idx) return <Shell>{<Skeleton />}</Shell>;
  const last = prog.last;
  const unit = idx.units.find((u) => u.id === (last?.unit ?? 'b1u01')) ?? idx.units[0];
  const lesson = unit.lessons.find((l) => l.n === (last?.lesson ?? 1)) ?? unit.lessons[0];
  return (
    <Shell>
      <div className="hero panel">
        <div className="hero-img">
          <img src={imgUrl('b1u01', 'p28_0')} alt="" width={480} height={360} fetchPriority="high" decoding="async" />
        </div>
        <div className="hero-body">
          <Eyebrow>Yusr · يُسر</Eyebrow>
          <h1 className="display">{t('heroTitle')}</h1>
          <p className="lead">{t('heroText')}</p>
          <div className="btn-row">
            <button className="btn" onClick={() => go(`/lesson/${unit.id}/${lesson.n}?s=${last?.step ?? 0}`)}>
              {t('continue')}: {t('unit')} {unit.n} · {t('lesson')} {lesson.n} · {KIND[lesson.kind][lang]}
            </button>
            <button className="btn ghost" onClick={() => go('/words')}>
              <Icon name="cards" /> {t('words')}
            </button>
          </div>
        </div>
      </div>

      {mode === 'tutor' && (
        <Panel className="feature live-feature" onClick={() => go('/live')}>
          <span className="feature-icon live-dot">
            <Icon name="video" />
          </span>
          <span className="feature-t">
            <span className="feature-title">{t('live')}</span>
            <span className="muted">{lessonLink ? lessonLink.replace(/^https?:\/\//, '').slice(0, 40) : t('liveCardText')}</span>
          </span>
          <span className="accent flip">
            <Icon name="arrow" />
          </span>
        </Panel>
      )}

      {user && <CalendarCard staff={user.role !== 'student'} />}

      <div className="h2-row">
        <h2>{t('chooseBook')}</h2>
        <span className="muted">{t('levels')}</span>
      </div>
      <div className="level-grid">
        {idx.books.map((b) => {
          const units = idx.units.filter((u) => u.book === b.n);
          const ready = units.filter((u) => u.ready).length;
          const pages = units.filter((u) => !u.ready && u.pages).length;
          const total = units.filter((u) => u.ready).reduce((n, u) => n + u.lessons.length, 0);
          const done = units.filter((u) => u.ready).reduce((n, u) => n + u.lessons.filter((l) => prog.done[`${u.id}/${l.n}`]).length, 0);
          return (
            <Panel key={b.n} className="level" onClick={() => go(`/book/${b.n}`)}>
              <span className="level-n">
                {t('book')} {b.n}
              </span>
              <span className="muted">{tx(b.level)}</span>
              {b.draft && <span className="st-tag">{t('draft')}</span>}
              {total > 0 && (
                <span className="meter" aria-label={`${done}/${total}`}>
                  <span style={{ width: `${Math.max(4, (done / total) * 100)}%` }} />
                </span>
              )}
              <span className="level-go">
                {ready || pages ? (
                  <>
                    {ready > 0 && `${ready} ${ready === 1 ? t('unitReady1') : t('unitsReady')}`}
                    {ready > 0 && pages > 0 && ' + '}
                    {pages > 0 && `${pages} ${t('pagesReady')}`} <Icon name="arrow" />
                  </>
                ) : (
                  <span className="muted">{t('soon')}</span>
                )}
              </span>
            </Panel>
          );
        })}
      </div>

      {user?.role === 'admin' && <TutorRequests />}
      {user && user.role !== 'student' && <InboxCard />}
      {user && user.role === 'student' && (tasks?.length ?? 0) > 0 && (
        <Panel className="feature" onClick={() => go('/tasks')}>
          <span className="feature-icon">
            <Icon name="pen" />
          </span>
          <span className="feature-t">
            <span className="feature-title">
              {a('myTasks')}
              {openTasks > 0 && <span className="count-badge">{openTasks}</span>}
            </span>
            <span className="muted">{a('myTasksText')}</span>
          </span>
          <span className="accent flip">
            <Icon name="arrow" />
          </span>
        </Panel>
      )}
      {user && user.role !== 'student' && (
        <Panel className="feature" onClick={() => go('/studio')}>
          <span className="feature-icon">
            <Icon name="pen" />
          </span>
          <span className="feature-t">
            <span className="feature-title">{t('studio')}</span>
            <span className="muted">{t('studioCardText')}</span>
          </span>
          <span className="accent flip">
            <Icon name="arrow" />
          </span>
        </Panel>
      )}
      <Panel className="feature" onClick={() => go('/words')}>
        <span className="feature-icon">
          <Icon name="openbook" />
        </span>
        <span className="feature-t">
          <span className="feature-title">{t('words')}</span>
          <span className="muted">{t('wordsCardText')}</span>
        </span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
        <LevelChips books={idx.books.filter((b) => !b.custom).map((b) => b.n)} label={t('book')} onPick={(n) => (sessionStorage.setItem('wunit', 'b' + n), go('/words'))} />
      </Panel>
      <Panel className="feature" onClick={() => go('/grammar')}>
        <span className="feature-icon">
          <Icon name="grammar" />
        </span>
        <span className="feature-t">
          <span className="feature-title">{t('grammar')}</span>
          <span className="muted">{t('grammarCardText')}</span>
        </span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
        <LevelChips books={idx.books.filter((b) => !b.custom).map((b) => b.n)} label={t('book')} onPick={(n) => (sessionStorage.setItem('gbook', String(n)), go('/grammar'))} />
      </Panel>
      <Panel className="feature" onClick={() => go('/forms')}>
        <span className="feature-icon">
          <Icon name="forms" />
        </span>
        <span className="feature-t">
          <span className="feature-title">{t('forms')}</span>
          <span className="muted">{t('formsCardText')}</span>
        </span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
        <LevelChips books={idx.books.filter((b) => !b.custom).map((b) => b.n)} label={t('book')} onPick={() => go('/forms')} />
      </Panel>
      <Panel className="feature board-feature" onClick={() => openBoard('free', t('boardFree'))}>
        <span className="feature-icon">
          <Icon name="board" />
        </span>
        <span className="feature-t">
          <span className="feature-title">{t('board')}</span>
          <span className="muted">{t('boardCardText')}</span>
        </span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
      </Panel>
      <Footer />
    </Shell>
  );
}

function LevelChips({ books, label, onPick }: { books: number[]; label: string; onPick: (n: number) => void }) {
  return (
    <span className="lvl-chips">
      {books.map((n) => (
        <button
          key={n}
          type="button"
          className="lvl-chip"
          aria-label={`${label} ${n}`}
          onClick={(e) => (e.stopPropagation(), onPick(n))}
        >
          {n}
        </button>
      ))}
    </span>
  );
}

function Skeleton() {
  return (
    <div className="skel-wrap" aria-hidden="true">
      <div className="skel hero-skel" />
      <div className="skel line" />
      <div className="level-grid">
        {[0, 1, 2, 3].map((i) => (
          <div key={i} className="skel card-skel" />
        ))}
      </div>
    </div>
  );
}

/** Admin only: students who asked for the tutor role. */
function TutorRequests() {
  const a = useA();
  const [n, setN] = useState(0);
  useEffect(() => {
    backend()
      .then((b) => b.listUsers())
      .then((u) => setN(u.filter((x) => x.role === 'student' && x.tutorRequest).length), () => {});
  }, []);
  if (!n) return null;
  return (
    <Panel className="feature" onClick={() => (sessionStorage.setItem('yusr.ufilter', 'req'), go('/users'))}>
      <span className="feature-icon">
        <Icon name="person" />
      </span>
      <span className="feature-t">
        <span className="feature-title">
          {a('tutorReqs')} <span className="count-badge">{n}</span>
        </span>
        <span className="muted">{a('tutorReqsText')}</span>
      </span>
      <span className="accent flip">
        <Icon name="arrow" />
      </span>
    </Panel>
  );
}

/** Tutors: the inbox of homework sent by students, with the number of new ones. */
function InboxCard() {
  const a = useA();
  const n = useInboxCount();
  return (
    <Panel className="feature" onClick={() => go('/inbox')}>
      <span className="feature-icon">
        <Icon name="mail" />
      </span>
      <span className="feature-t">
        <span className="feature-title">
          {a('inbox')} {n > 0 && <span className="count-badge">{n}</span>}
        </span>
        <span className="muted">{a('inboxText')}</span>
      </span>
      <span className="accent flip">
        <Icon name="arrow" />
      </span>
    </Panel>
  );
}

// next planned lesson (or the one going on), with Start / Join; the whole calendar is one tap away
function CalendarCard({ staff }: { staff: boolean }) {
  const a = useA();
  const list = useClasses();
  const now = Date.now();
  const live = (list ?? []).find((c) => c.live);
  const next = live
    ? { c: live, at: upcoming([live], now - 3 * 3600000, now + 7 * 86400000)[0]?.at ?? live.start }
    : list && upcoming(list, now - 30 * 60000, now + 60 * 86400000)[0];
  if (!list || (!next && !staff)) return null;
  return (
    <div className="cal-home">
      <button className="cal-home-h" onClick={() => go('/calendar')}>
        <Icon name="calendar" />
        <b>{next ? a('calNext') : a('calendar')}</b>
        <span className="muted">{next ? '' : a('calNone')}</span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
      </button>
      {next && <OccCard o={next} staff={staff} showDate />}
    </div>
  );
}
