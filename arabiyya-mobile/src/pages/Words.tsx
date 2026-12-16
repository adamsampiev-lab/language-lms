// All words from the course: flashcards (tap to flip) or a list, filtered by unit.
import { useMemo, useState } from 'react';
import { imgUrl, loadIndex, loadWords, useLoad } from '../content';
import { useI18n } from '../i18n';
import { useSettings } from '../store';
import { Ar, Play } from '../components/ui';
import { Crumbs, PillToggle, Shell } from '../components/shell';

export function Words() {
  const { t, lang } = useI18n();
  const { translation } = useSettings();
  const words = useLoad(loadWords, []);
  const idx = useLoad(loadIndex, []);
  const [unit, setUnit] = useState('all');
  const [mode, setMode] = useState<'flash' | 'list'>('flash');
  const [i, setI] = useState(0);
  const [flip, setFlip] = useState(false);
  const list = useMemo(() => (words ?? []).filter((w) => unit === 'all' || w.unit === unit), [words, unit]);
  if (!words || !idx) return <Shell>{null}</Shell>;
  const units = idx.units.filter((u) => words.some((w) => w.unit === u.id));
  const meaning = (w: (typeof list)[number]) => (lang === 'ar' ? '' : w.tr?.[lang] ?? '');
  const w = list[i % Math.max(list.length, 1)];
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('words')]]} />
      <h1 className="display page-title">{t('words')}</h1>
      <div className="filters">
        <select value={unit} onChange={(e) => (setUnit(e.target.value), setI(0))}>
          <option value="all">{t('all')}</option>
          {units.map((u) => (
            <option key={u.id} value={u.id}>
              {t('book')} {u.book} · {t('unit')} {u.n}
            </option>
          ))}
        </select>
        <PillToggle
          options={[
            ['flash', t('flash')],
            ['list', t('list')],
          ]}
          value={mode}
          onChange={(v) => setMode(v as 'flash' | 'list')}
        />
      </div>
      {!list.length ? (
        <p className="muted center">{t('wordsEmpty')}</p>
      ) : mode === 'flash' ? (
        <div className="flash">
          <p className="hint">{t('wordsHint')}</p>
          <button className={`flashcard ${flip ? 'flipped' : ''}`} onClick={() => setFlip(!flip)}>
            {w.img && <img className="pic" src={imgUrl(w.unit, w.img)} alt="" />}
            <Ar big>{w.ar}</Ar>
            {flip && translation && <div className="flash-tr">{meaning(w) || '—'}</div>}
          </button>
          <div className="flash-nav">
            <button className="btn ghost" onClick={() => (setI((i - 1 + list.length) % list.length), setFlip(false))}>
              {t('back')}
            </button>
            <Play text={w.ar} />
            <span className="muted small" dir="ltr">
              {(i % list.length) + 1} / {list.length}
            </span>
            <button className="btn" onClick={() => (setI((i + 1) % list.length), setFlip(false))}>
              {t('next')}
            </button>
          </div>
        </div>
      ) : (
        <ul className="wlist">
          {list.map((x, j) => (
            <li key={j}>
              <Play text={x.ar} small />
              <Ar>{x.ar}</Ar>
              <span className="muted">{translation ? meaning(x) : ''}</span>
            </li>
          ))}
        </ul>
      )}
    </Shell>
  );
}
