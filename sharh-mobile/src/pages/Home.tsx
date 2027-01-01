// Home in the approved look (owner 2027-01-01): the unit as one big written word with «Продолжить», the
// contents of the level as a list, the mode switch and the three sections.
import { useState } from 'react';
import { lessonNo } from '../custom';
import { counted, loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { useAccount } from '../backend';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Footer, ModeSwitch, PillToggle, Shell } from '../components/shell';
import { KIND } from '../strings';
import { ModeMiddle } from '../components/ModeHome';

/** The title word by word, one under another; a short word («في», «عَنِ») stays with the next one. */
function lines(title: string) {
  const bare = (w: string) => w.replace(/[\u064b-\u0652\u0670]/g, '').length;
  const out: string[] = [];
  for (const w of title.split(/\s+/)) {
    const before = out[out.length - 1];
    if (before && bare(before) <= 3) out[out.length - 1] = `${before} ${w}`;
    else out.push(w);
  }
  return { out, long: Math.max(...out.map(bare)) };
}

export function Home() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const { user } = useAccount();
  const [picked, setPicked] = useState<string | null>(null);
  const [shown, setShown] = useState<number | null>(null);
  if (!idx) return <Shell>{<Skeleton />}</Shell>;
  const num = (n: number) => (lang === 'ar' ? String(n).replace(/\d/g, (d) => '٠١٢٣٤٥٦٧٨٩'[Number(d)]) : String(n));
  const last = prog.last;
  const isDone = (u: string, n: number) => !!prog.done[`${u}/${n}`];
  // "Continue": the last lesson while it is not passed; then the first lesson not passed in that unit,
  // then after it (or, when all after it are passed, the first one not passed from the start)
  // the alphabet (lesson 0) is offered to someone who has not started yet, or has it open now
  const abc = !last ? Object.keys(prog.done).length === 0 : last.lesson === 0 && !prog.done[`${last.unit}/0`];
  const all = idx.units.filter((u) => u.ready).flatMap((u) => u.lessons.filter((l) => l.steps > 0 && (l.n > 0 || abc)).map((l) => ({ u, l })));
  const at = Math.max(0, all.findIndex((x) => x.u.id === last?.unit && x.l.n === last?.lesson));
  const open = (k: number) => !isDone(all[k].u.id, all[k].l.n);
  // the last lesson; else the first one not passed in its unit (from the unit's start); else onward
  let k = all.length && open(at) ? at : all.findIndex((x, i) => x.u.id === all[at]?.u.id && open(i));
  if (k < 0) k = all.findIndex((_, i) => i >= at && open(i));
  if (k < 0) k = all.findIndex((_, i) => open(i));
  if (k < 0) k = at;
  const now = all[k]?.u ?? idx.units[0];

  // the unit on the big card: the one to go on with, or the one tapped in the list
  const unit = idx.units.find((u) => u.id === picked) ?? now;
  const own = unit.id === now.id ? all[k]?.l : undefined;
  const ready = unit.ready && unit.lessons.length > 0;
  const lesson = own ?? unit.lessons.find((l) => l.steps > 0 && l.n > 0 && !isDone(unit.id, l.n)) ?? unit.lessons.find((l) => l.steps > 0);
  const resume = lesson && last && last.unit === unit.id && last.lesson === lesson.n ? `?s=${last.step}` : ''; // not started: the lesson opens at its beginning
  const ls = counted(unit.lessons);
  const begun = ls.some((l) => isDone(unit.id, l.n)) || (last?.unit === unit.id && !!resume);
  const book = shown ?? unit.book;
  const units = idx.units.filter((u) => u.book === book);
  const word = lines(unit.title.ar || tx(unit.title));
  const pick = (id: string) => {
    setPicked(id);
    scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };
  const staff = !!user && user.role !== 'student';
  return (
    <Shell>
      <div className={`home ${staff ? 'staff' : ''}`}>
        <section className="unit-hero">
          <div className="uh-sheet">
            <span key={unit.id} className={`pen n${Math.min(word.out.length, 4)} ${word.long > 6 ? 'lg' : ''}`} lang="ar" dir="rtl">
              {word.out.map((w, i) => (
                <i key={i}>{w}</i>
              ))}
            </span>
            <svg className="seal" viewBox="0 0 60 60" aria-hidden="true">
              <path d="M30 1L38.5 9.5L50.5 9.5L50.5 21.5L59 30L50.5 38.5V50.5H38.5L30 59L21.5 50.5H9.5V38.5L1 30L9.5 21.5V9.5H21.5Z" />
              <text x="30" y="38" textAnchor="middle">{num(unit.n)}</text>
            </svg>
          </div>
          <div className="uh-cap">
            <h1>{lang === 'ar' ? `${t('unit')} ${num(unit.n)}` : tx(unit.title)}</h1>
            <p>
              {!ready || !lesson ? t('soon') : ls.length > 0 && ls.every((l) => isDone(unit.id, l.n)) ? t('doneShort') : `${t('lesson')} ${num(lessonNo(lesson.n, unit.lessons))}. ${tx(lesson.title) || KIND[lesson.kind][lang]}`}
            </p>
            {ready && ls.length > 0 && (
              <div className="nine" role="img" aria-label={`${ls.filter((l) => isDone(unit.id, l.n)).length}/${ls.length}`}>
                {ls.map((l) => (
                  <i key={l.n} className={isDone(unit.id, l.n) ? 'd' : l === lesson ? 'c' : ''} />
                ))}
              </div>
            )}
            <div className="uh-act">
              {ready && lesson && (
                <button className="btn" onClick={() => go(`/lesson/${unit.id}/${lesson.n}${resume}`)}>
                  {t(begun ? 'continue' : 'start')}
                </button>
              )}
              <button className="btn ghost" onClick={() => go(`/unit/${unit.id}`)}>
                {t('allLessons')}
              </button>
            </div>
          </div>
        </section>

        <section className="toc">
          <div className="toc-h">
            <h2>{t('contents')}</h2>
            <button onClick={() => go(`/book/${book}`)}>
              {t('book')} {num(book)} <Icon name="arrow" />
            </button>
          </div>
          {idx.books.length > 1 && <PillToggle options={idx.books.map((b) => [b.n, num(b.n)])} value={book} onChange={setShown} />}
          {units.length === 0 && <p className="toc-none">{t('soon')}</p>}
          <ol>
            {units.map((u) => {
              const all = counted(u.lessons);
              const passed = all.length > 0 && all.every((l) => isDone(u.id, l.n));
              return (
                <li key={u.id} className={passed ? 'on' : u.id === now.id ? 'cu' : ''}>
                  <button aria-pressed={u.id === unit.id} onClick={() => pick(u.id)}>
                    <b>{num(u.n)}</b>
                    {lang !== 'ar' && <span>{tx(u.title)}</span>}
                    <i lang="ar" dir="rtl">{u.title.ar}</i>
                  </button>
                </li>
              );
            })}
          </ol>
        </section>

        <section className="home-rest">
          <ModeSwitch />
          <ModeMiddle />
          <div className="secs">
            {(
              [
                ['words', 'openbook', 'words'],
                ['grammar', 'grammar', 'grammar'],
                ['forms', 'forms', 'forms'],
              ] as const
            ).map(([to, icon, name]) => (
              <button key={to} onClick={() => go(`/${to}`)}>
                <Icon name={icon} />
                <b>{t(name)}</b>
              </button>
            ))}
          </div>
        </section>
      </div>
      <Footer />
    </Shell>
  );
}

function Skeleton() {
  return (
    <div className="home" aria-hidden="true">
      <div className="skel hero-skel" />
      <div className="skel toc-skel" />
    </div>
  );
}
