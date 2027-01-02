// Home «Библиотека» (the client's choice 2027-01-02): the chosen unit as a book with a gold-tooled cover and
// «Продолжить», the level as a shelf of books, then the mode switch.
import { useState } from 'react';
import { lessonNo } from '../custom';
import { counted, loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { useAccount } from '../backend';
import { useAccess } from '../access';
import { go } from '../router';
import { Icon, Mixed } from '../components/ui';
import { Cover, Spine } from '../components/Book';
import { Footer, ModeSwitch, PillToggle, Shell } from '../components/shell';
import { KIND } from '../strings';
import { ModeMiddle } from '../components/ModeHome';

export function Home() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const { user } = useAccount();
  const { isOpen, known } = useAccess();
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
  const shut = (n: number) => known && !isOpen(unit.id, n);
  const ls = counted(unit.lessons);
  const begun = ls.some((l) => isDone(unit.id, l.n)) || (last?.unit === unit.id && !!resume);
  const book = shown ?? unit.book;
  const units = idx.units.filter((u) => u.book === book);
  const all16 = units.filter((u) => u.ready);
  const passed = (u: (typeof units)[number]) => counted(u.lessons).length > 0 && counted(u.lessons).every((l) => isDone(u.id, l.n));
  const lessonTo = (n: number) => go(`/lesson/${unit.id}/${n}${lesson?.n === n ? resume : ''}`);
  const pick = (id: string) => {
    setPicked(id);
    scrollTo({ top: 0, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };
  const staff = !!user && user.role !== 'student';
  return (
    <Shell>
      <div className={`home ${staff ? 'staff' : ''}`}>
        <section className="desk">
          <Cover key={unit.id} n={unit.n} title={unit.title.ar || tx(unit.title)} />
          <div className="inf">
            <p className="vol">
              {t('unit')} {num(unit.n)} {t('of')} {num(idx.units.filter((u) => u.book === unit.book).length)}
            </p>
            <h1>{lang === 'ar' ? unit.title.ar : tx(unit.title)}</h1>
            <p className="sub">
              {!ready || !lesson ? t('soon') : ls.length > 0 && passed(unit) ? t('doneShort') : <>{t('lesson')} {num(lessonNo(lesson.n, unit.lessons))}. <Mixed text={tx(lesson.title) || KIND[lesson.kind][lang]} /></>}
            </p>
            {ready && ls.length > 0 && (
              <div className="nine" role="img" aria-label={`${ls.filter((l) => isDone(unit.id, l.n)).length}/${ls.length}`}>
                {ls.map((l) => (
                  <i key={l.n} className={isDone(unit.id, l.n) ? 'd' : l === lesson ? 'c' : ''} />
                ))}
              </div>
            )}
            <div className="inf-act">
              {ready && lesson && (
                <button className="btn" onClick={() => lessonTo(lesson.n)}>
                  {shut(lesson.n) ? <><Icon name="lock" /> {t('unitPaid')}</> : t(begun ? 'continue' : 'start')}
                </button>
              )}
              <button className="btn ghost" onClick={() => go(`/unit/${unit.id}`)}>
                {t('allLessons')}
              </button>
            </div>
          </div>
          {ready && ls.length > 0 && (
            <ol className="inside">
              {ls.map((l) => (
                <li key={l.n}>
                  <button onClick={() => lessonTo(l.n)}>
                    <b className={isDone(unit.id, l.n) ? 'd' : l === lesson ? 'c' : ''}>{shut(l.n) ? <Icon name="lock" /> : num(lessonNo(l.n, unit.lessons))}</b>
                    <span><Mixed text={tx(l.title) || KIND[l.kind][lang]} /></span>
                  </button>
                </li>
              ))}
            </ol>
          )}
        </section>

        <section className="shelf">
          <div className="shelf-h">
            <h2>
              {t('book')} {num(book)}
            </h2>
            {all16.length > 0 && (
              <p>
                {t('shelfDone')} {num(units.filter(passed).length)} {t('of')} {num(units.length)}
              </p>
            )}
          </div>
          {idx.books.length > 1 && <PillToggle options={idx.books.map((b) => [b.n, num(b.n)])} value={book} onChange={setShown} />}
          {units.length === 0 && <p className="shelf-none">{t('soon')}</p>}
          <ol>
            {units.map((u) => (
              <Spine key={u.id} n={u.n} title={u.title.ar || tx(u.title)} label={`${u.n}. ${tx(u.title)}`} done={passed(u)} now={u.id === now.id} soon={!u.ready} chosen={u.id === unit.id} onClick={() => pick(u.id)} />
            ))}
          </ol>
        </section>

        <section className="home-rest">
          <ModeSwitch />
          <ModeMiddle />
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
      <div className="skel shelf-skel" />
    </div>
  );
}
