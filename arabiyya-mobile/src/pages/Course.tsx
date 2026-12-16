// Course map: books as tabs, units as a list. Everything is open: tap any unit.
import { useState } from 'react';
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Ar, TopBar } from '../components/ui';

export function Course() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const [book, setBook] = useState(() => Number(sessionStorage.getItem('book')) || 1);
  if (!idx) return <div className="loading" />;
  const b = idx.books.find((x) => x.n === book)!;
  const units = idx.units.filter((u) => u.book === book);
  return (
    <div>
      <TopBar title={t('course')} />
      <div className="seg">
        {idx.books.map((x) => (
          <button
            key={x.n}
            className={x.n === book ? 'on' : ''}
            onClick={() => {
              setBook(x.n);
              sessionStorage.setItem('book', String(x.n));
            }}
          >
            {t('book')} {x.n}
          </button>
        ))}
      </div>
      <p className="muted center">{tx(b.level)}</p>
      <ul className="units">
        {units.map((u) => {
          const done = u.lessons.filter((l) => prog.done[`${u.id}/${l.n}`]).length;
          const total = u.lessons.length || 1;
          return (
            <li key={u.id}>
              <button className="unit-row" onClick={() => go(`/unit/${u.id}`)}>
                <span className="unit-n">{u.n}</span>
                <span className="unit-t">
                  <Ar>{u.title.ar ?? ''}</Ar>
                  {lang !== 'ar' && <span className="muted">{tx(u.title)}</span>}
                </span>
                <span className="unit-meta">
                  {u.ready ? (
                    <span className="ring" style={{ ['--p' as string]: `${(done / total) * 100}%` }}>
                      {done}/{u.lessons.length}
                    </span>
                  ) : u.pages ? (
                    <span className="badge">{t('bookPages')}</span>
                  ) : (
                    <span className="badge dim">{t('soon')}</span>
                  )}
                </span>
              </button>
            </li>
          );
        })}
      </ul>
    </div>
  );
}
