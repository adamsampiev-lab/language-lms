// Home: photo hero card with "Continue", then the four books as level cards, then Words.
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useProgress } from '../store';
import { go } from '../router';
import { Icon } from '../components/ui';
import { Eyebrow, Footer, Panel, Shell } from '../components/shell';
import { KIND } from '../strings';
import { imgUrl } from '../content';

export function Home() {
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const prog = useProgress();
  if (!idx) return <Shell>{null}</Shell>;
  const last = prog.last;
  const unit = idx.units.find((u) => u.id === (last?.unit ?? 'b1u01')) ?? idx.units[0];
  const lesson = unit.lessons.find((l) => l.n === (last?.lesson ?? 1)) ?? unit.lessons[0];
  return (
    <Shell>
      <div className="hero panel">
        <div className="hero-img">
          <img src={imgUrl('b1u01', 'p28_0')} alt="" />
          <span className="credit">{t('photoCredit')}</span>
        </div>
        <div className="hero-body">
          <Eyebrow>Yusr · Al-Arabiyya Bayna Yadaik</Eyebrow>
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

      <div className="h2-row">
        <h2>{t('chooseBook')}</h2>
        <span className="muted">{t('levels')}</span>
      </div>
      <div className="level-grid">
        {idx.books.map((b) => {
          const units = idx.units.filter((u) => u.book === b.n);
          const ready = units.filter((u) => u.ready).length;
          const pages = units.filter((u) => !u.ready && u.pages).length;
          return (
            <Panel key={b.n} className="level" onClick={() => go(`/book/${b.n}`)}>
              <span className="level-n">
                {t('book')} {b.n}
              </span>
              <span className="muted">{tx(b.level)}</span>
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

      <Panel className="feature" onClick={() => go('/words')}>
        <span className="feature-icon">
          <Icon name="openbook" />
        </span>
        <span className="feature-t">
          <span className="feature-title">{t('words')}</span>
          <span className="muted">{t('wordsCardText')}</span>
          <span className="chips">
            {idx.books.map((b) => (
              <span key={b.n} className="chip-s">
                {b.n}
              </span>
            ))}
          </span>
        </span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
      </Panel>
      <Panel className="feature" onClick={() => go('/grammar')}>
        <span className="feature-icon">
          <Icon name="grammar" />
        </span>
        <span className="feature-t">
          <span className="feature-title">{t('grammar')}</span>
          <span className="muted">{t('grammarCardText')}</span>
          <span className="chips">
            {idx.books.map((b) => (
              <span key={b.n} className="chip-s">
                {b.n}
              </span>
            ))}
          </span>
        </span>
        <span className="accent flip">
          <Icon name="arrow" />
        </span>
      </Panel>
      <Footer />
    </Shell>
  );
}
