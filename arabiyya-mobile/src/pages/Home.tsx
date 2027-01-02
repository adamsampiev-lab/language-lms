// Home: photo hero card with "Continue", then the four books as level cards, then Words.
import { lessonNo } from '../custom';
import { counted, loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { useA } from '../acc-strings';
import { useAccount } from '../backend';
import { offerLevel } from '../level';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Eyebrow, Footer, Panel, Shell } from '../components/shell';
import { KIND } from '../strings';
import { imgUrl } from '../content';
import { ModeMiddle } from '../components/ModeHome';

export function Home() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const { user } = useAccount();
  const a = useA();
  if (!idx) return <Shell>{<Skeleton />}</Shell>;
  // the lesson the tutor chose stands for the last one until the student has begun
  const [su, sn] = (user?.startAt ?? '').split('/');
  const last = prog.last ?? (sn && idx.units.some((u) => u.id === su && u.ready && !u.draft) ? { unit: su, lesson: Number(sn), step: 0 } : undefined);
  // "Continue": the last lesson while it is not passed; then the first lesson not passed in that unit,
  // then after it (or, when all after it are passed, the first one not passed from the start)
  // the alphabet (lesson 0) is offered to someone who has not started yet, or has it open now
  const abc = !last ? Object.keys(prog.done).length === 0 && !((user?.level ?? 0) > 0) : last.lesson === 0 && !prog.done[`${last.unit}/0`];
  const all = idx.units.filter((u) => u.ready).flatMap((u) => u.lessons.filter((l) => l.steps > 0 && (l.n > 0 || abc)).map((l) => ({ u, l })));
  const at = Math.max(0, all.findIndex((x) => x.u.id === last?.unit && x.l.n === last?.lesson));
  const open = (k: number) => !prog.done[`${all[k].u.id}/${all[k].l.n}`];
  // the last lesson; else the first one not passed in its unit (from the unit's start); else onward
  let k = open(at) ? at : all.findIndex((x, i) => x.u.id === all[at]?.u.id && open(i));
  if (k < 0) k = all.findIndex((_, i) => i >= at && open(i));
  if (k < 0) k = all.findIndex((_, i) => open(i));
  if (k < 0) k = at;
  const unit = all[k]?.u ?? idx.units[0];
  const lesson = all[k]?.l ?? unit.lessons[0];
  const resume = prog.last && last && last.unit === unit.id && last.lesson === lesson.n ? `?s=${last.step}` : ''; // not started: the lesson opens at its beginning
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
            <button className="btn" onClick={() => go(`/lesson/${unit.id}/${lesson.n}${resume}`)}>
              {t('continue')}: {t('unit')} {unit.n} · {t('lesson')} {lessonNo(lesson.n, unit.lessons)} · {KIND[lesson.kind][lang]}
            </button>
            <button className="btn ghost" onClick={() => go('/words')}>
              <Icon name="cards" /> {t('words')}
            </button>
          </div>
        </div>
      </div>

      {offerLevel(user, Object.keys(prog.done).length > 0) && (
        <Panel className="feature" onClick={() => go('/level')}>
          <span className="feature-icon">
            <Icon name="check" />
          </span>
          <span className="feature-t">
            <span className="feature-title">{a('lvOffer')}</span>
            <span className="muted">{a('lvOfferT')}</span>
          </span>
          <span className="accent flip">
            <Icon name="arrow" />
          </span>
        </Panel>
      )}
      <ModeMiddle />

      <div className="h2-row">
        <h2>{t('chooseBook')}</h2>
        <span className="muted">{t('levels')}</span>
      </div>
      <div className="level-grid">
        {idx.books.map((b) => {
          const units = idx.units.filter((u) => u.book === b.n);
          const ready = units.filter((u) => u.ready).length;
          const total = units.filter((u) => u.ready).reduce((n, u) => n + counted(u.lessons).length, 0);
          const done = units.filter((u) => u.ready).reduce((n, u) => n + counted(u.lessons).filter((l) => prog.done[`${u.id}/${l.n}`]).length, 0);
          return (
            <Panel key={b.n} className="level" onClick={() => go(`/book/${b.n}`)}>
              <span className="level-n">
                {t('book')} {b.n}
                {b.draft && <span className="st-tag">{t('draft')}</span>}
              </span>
              <span className="muted">{tx(b.level)}</span>
              {total > 0 && (
                <span className="meter" aria-label={`${done}/${total}`}>
                  <span style={{ width: `${Math.max(4, (done / total) * 100)}%` }} />
                </span>
              )}
              <span className="level-go">
                {ready ? (
                  <>
                    {`${ready} ${ready === 1 ? t('unitReady1') : t('unitsReady')}`} <Icon name="arrow" />
                  </>
                ) : (
                  <span className="muted">{t('soon')}</span>
                )}
              </span>
            </Panel>
          );
        })}
      </div>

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
        <LevelChips books={idx.books.filter((b) => !b.custom).map((b) => b.n)} label={t('book')} onPick={(n) => (sessionStorage.setItem('gbook', String(n)), go('/words'))} />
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

