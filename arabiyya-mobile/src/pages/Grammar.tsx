// Grammar: every unit's grammar lesson, book by book. Ready units open the lesson;
// units with scans open the book pages; the rest say "coming soon".
import { loadIndex, useLoad } from '../content';
import { fullVowels } from '../script';
import { useI18n } from '../i18n';
import { go } from '../router';
import { useProgress } from '../store';
import { Ar, Icon } from '../components/ui';
import { Crumbs, Footer, PillToggle, Shell } from '../components/shell';
import { useState } from 'react';

/** Isolates Arabic runs inside Russian/English text so quotes and commas stay in place. */
const AR_RUN = /([\u0600-\u06FF][\u0600-\u06FF\s/….]*[\u0600-\u06FF؟]|[\u0600-\u06FF])/g;
function Mixed({ text }: { text: string }) {
  return (
    <>
      {text.split(AR_RUN).map((part, i) =>
        i % 2 ? (
          <bdi key={i} dir="rtl" className="ar-in">
            {fullVowels(part)}
          </bdi>
        ) : (
          part
        ),
      )}
    </>
  );
}

export function Grammar() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  const [book, setBook] = useState(() => Number(sessionStorage.getItem('gbook')) || 1);
  if (!idx) return <Shell>{null}</Shell>;
  const units = idx.units.filter((u) => u.book === book);
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('grammar')]]} />
      <h1 className="display page-title">{t('grammar')}</h1>
      <div className="book-switch">
        <PillToggle
          options={idx.books.filter((b) => !b.custom).map((b) => [b.n, `${t('book')} ${b.n}`])}
          value={book}
          onChange={(v) => (setBook(v), sessionStorage.setItem('gbook', String(v)))}
        />
      </div>
      <div className="glist">
        {units.map((u) => {
          const gl = u.lessons.filter((l) => l.kind === 'grammar');
          const l = gl[0];
          const ready = !!l && l.steps > 0;
          const pages = !!l && !ready && !!u.pages;
          const open = () => go(ready ? `/lesson/${u.id}/${l!.n}` : `/pages/${u.id}/${l!.n}`);
          const generic = l && (!l.title.ru || l.title.ru === 'Грамматика');
          return (
            <button key={u.id} className={`grow-row ${ready || pages ? '' : 'dim'}`} disabled={!ready && !pages} onClick={open}>
              <span className={`g-n ${prog.done[`${u.id}/${l?.n}`] ? 'ok' : ''}`} title={prog.done[`${u.id}/${l?.n}`] ? t('doneShort') : undefined}>{u.n}</span>
              <span className="g-main">
                <span className="g-unit">
                  {t('unit')} {u.n} · <Ar>{u.title.ar ?? ''}</Ar>
                  {lang !== 'ar' && ` · ${tx(u.title)}`}
                </span>
                <span className="g-topic">{l && !generic ? <Mixed text={tx(l.title).replace(/^Грамматика: |^Grammar: /, '')} /> : ready || pages ? t('grammar') : t('soon')}</span>
              </span>
              <span className="g-go">
                {ready ? <Icon name="arrow" /> : pages ? <Icon name="page" /> : null}
              </span>
            </button>
          );
        })}
      </div>
      <Footer />
    </Shell>
  );
}
