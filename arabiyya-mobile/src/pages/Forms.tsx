// Word forms («Формы слова»): pre-generated tables (content-src/morph.py → content/forms.json).
// Every form is split into coloured parts: root, pattern letters, prefix, ending, separate particle.
// List (/forms) → word (/forms/<id>) with table tabs, colour legend, family of the same root and a quiz.
import { say, useSynced } from '../livesync';
import { inLive } from '../backend';
import { useEffect, useMemo, useState } from 'react';
import { createPortal } from 'react-dom';
import { useI18n } from '../i18n';
import { useSettings } from '../store';
import { go } from '../router';
import { stripMarks, cleanAnswer, fullVowels, fullVowelsParts } from '../script';
import { Icon } from '../components/ui';
import { Crumbs, PillToggle, Shell } from '../components/shell';
import { formKey, loadForms, loadIndex, loadWords, useLoad } from '../content';
import { count, N_NOUNS, N_VERBS, N_WORDS, UnitList } from '../components/UnitList';
import { FormsWrite, type FormTask } from '../components/FormsWrite';
import type { Lang, UnitMeta } from '../types';

/** The same "random" numbers on both screens. */
const seeded = (key: string) => {
  let h = 7;
  for (const c of key) h = (h * 31 + c.charCodeAt(0)) | 0;
  return () => {
    h = (Math.imul(h, 1103515245) + 12345) | 0;
    return ((h >>> 8) & 0xffff) / 0x10000;
  };
};

type Seg = [string, string];
type Cell = Seg[];
interface Label { ar?: string; ru: string; en: string }
interface Col extends Label { sub?: Label } // sub = the small line under a column's name
interface Table { id: string; short: Label; title: Label; // short = the button, title = the heading over the table
  cols?: Col[]; rows: { label: Label; cells: Cell[] }[]; note?: Label }
interface FormItem { id: string; pos: 'verb' | 'noun'; ar: string; past?: string; ru: string; en: string; root: string; unit: string; tables: Table[]; family: string[]; keys: string[] }

const L = {
  verbs: { ru: 'Глаголы', en: 'Verbs', ar: 'الأفعال' },
  nouns: { ru: 'Имена', en: 'Nouns', ar: 'الأسماء' },
  all: { ru: 'Все', en: 'All', ar: 'الكل' },
  search: { ru: 'Поиск: слово или перевод', en: 'Search: word or meaning', ar: 'بحث' },
  root: { ru: 'Корень', en: 'Root', ar: 'الجذر' },
  family: { ru: 'Однокоренные слова', en: 'Same root', ar: 'من الجذر نفسه' },
  quiz: { ru: 'Проверь себя', en: 'Test yourself', ar: 'اختبر نفسك' },
  write: { ru: 'Написать', en: 'Write', ar: 'اُكْتُبْ' },
  table: { ru: 'Таблица', en: 'Table', ar: 'الجدول' },
  pick: { ru: 'Выберите правильную форму', en: 'Choose the right form', ar: 'اختر الصيغة الصحيحة' },
  next: { ru: 'Дальше', en: 'Next', ar: 'التالي' },
  score: { ru: 'Верно', en: 'Correct', ar: 'صحيح' },
  unit: { ru: 'Юнит', en: 'Unit', ar: 'الوحدة' },
  r: { ru: 'корень', en: 'root', ar: 'الجذر' },
  p: { ru: 'шаблон', en: 'pattern', ar: 'الوزن' },
  x: { ru: 'приставка', en: 'prefix', ar: 'سابقة' },
  s: { ru: 'окончание', en: 'ending', ar: 'لاحقة' },
  q: { ru: 'частица', en: 'particle', ar: 'أداة' },
  tapHint: { ru: 'Нажмите на форму, чтобы послушать', en: 'Tap a form to hear it', ar: 'اضغط للاستماع' },
  verb: { ru: 'глагол', en: 'verb', ar: 'فعل' },
  noun: { ru: 'имя', en: 'noun', ar: 'اسم' },
  empty: { ru: 'Ничего не найдено', en: 'Nothing found', ar: 'لا شيء' },
};
const tx = (l: Record<string, string> | Label, lang: Lang) => (l as unknown as Record<string, string>)[lang] || l.en;
const cellText = (c: Cell) => c.map(([, s]) => s).join('').trim();

export function Word({ cell, marks }: { cell: Cell; marks: boolean }) {
  return (
    <span className="fm-word" dir="rtl">
      {(marks ? fullVowelsParts(cell.map(([, s]) => s)) : cell.map(([, s]) => stripMarks(s))).map((s, i) => (
        <span key={i} className={`fm fm-${cell[i][0]}`}>
          {s}
        </span>
      ))}
    </span>
  );
}

function Legend({ lang }: { lang: Lang }) {
  return (
    <div className="fm-legend">
      {(['r', 'p', 'x', 's', 'q'] as const).map((k) => (
        <span key={k} className="fm-key">
          <i className={`fm-dot fm-${k}`} />
          {tx(L[k], lang)}
        </span>
      ))}
    </div>
  );
}

export function Forms({ id }: { id?: string }) {
  const [items, setItems] = useState<FormItem[]>();
  useEffect(() => void loadForms().then((x) => setItems(x as unknown as FormItem[])), []);
  if (!items) return <Shell>{null}</Shell>;
  const item = id ? items.find((x) => x.id === id) : undefined;
  if (item) return <FormView item={item} items={items} />;
  return id && /^b\d(u\d+)?$/.test(id) ? <FormUnit key={id} id={id} items={items} /> : <FormUnits items={items} />;
}

/** #/forms: the units of a level with the number of words that have tables. */
function FormUnits({ items }: { items: FormItem[] }) {
  const { t, lang } = useI18n();
  const words = useLoad(loadWords, []);
  const [q, setQ] = useSynced('q', '', false);
  const say2 = (l: FormItem[]) => {
    const v = l.filter((x) => x.pos === 'verb').length;
    return [v && count(v, lang, N_VERBS), l.length - v && count(l.length - v, lang, N_NOUNS)].filter(Boolean).join(', ');
  };
  const row = (u: UnitMeta) => {
    const l = items.filter((x) => x.unit === u.id);
    return { text: l.length ? <>{count(l.length, lang, N_WORDS)} <span className="ul-more">· {say2(l)}</span></> : t('soon'), to: l.length ? () => go('/forms/' + u.id) : undefined };
  };
  const found = items.filter((x) => (cleanAnswer(q) && cleanAnswer(x.ar).includes(cleanAnswer(q))) || (x[lang === 'ar' ? 'en' : lang] || '').toLowerCase().includes(q.trim().toLowerCase()));
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('forms')]]} />
      <h1 className="display page-title">{t('forms')}</h1>
      <p className="muted fm-intro">{t('formsCardText')}</p>
      <UnitList
        row={row}
        all={(b) => {
          const l = items.filter((x) => x.unit.startsWith(`b${b}u`));
          const all = (words ?? []).filter((x) => x.unit.startsWith(`b${b}u`)).length;
          return l.length ? { title: t('allUnits'), text: `${count(l.length, lang, N_WORDS)} ${t('withTables').replace('{n}', String(all))}`, to: () => go('/forms/b' + b) } : null;
        }}
        search={{ q, onChange: setQ, placeholder: tx(L.search, lang) }}
        results={q.trim() ? <FormRows list={found} /> : undefined}
      />
    </Shell>
  );
}

/** #/forms/b1u07: the words of one unit; #/forms/b1: the whole level. */
function FormUnit({ id, items }: { id: string; items: FormItem[] }) {
  const { t, tx: tl, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const [pos, setPos] = useSynced<'all' | 'verb' | 'noun'>('fmpos', 'all');
  if (!idx) return <Shell>{null}</Shell>;
  const unit = idx.units.find((u) => u.id === id);
  const list = items.filter((x) => (unit ? x.unit === id : x.unit.startsWith(id + 'u')) && (pos === 'all' || x.pos === pos));
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('forms'), '/forms'], [unit ? `${t('unit')} ${unit.n}` : `${t('book')} ${id.slice(1)}`]]} />
      <h1 className="display page-title">{unit ? `${unit.n}. ${tl(unit.title)}` : t('allUnits')}</h1>
      <div className="filters">
        <PillToggle<'all' | 'verb' | 'noun'> options={[['all', tx(L.all, lang)], ['verb', tx(L.verbs, lang)], ['noun', tx(L.nouns, lang)]]} value={pos} onChange={(v) => setPos(v)} />
      </div>
      <FormRows list={list} noUnit={!!unit} />
    </Shell>
  );
}

function FormRows({ list, noUnit }: { list: FormItem[]; noUnit?: boolean }) {
  const { lang } = useI18n();
  return (
    <div className="fm-list">
      {list.map((x) => (
        <button key={x.id} className="panel tap fm-row" onClick={() => go('/forms/' + x.id)}>
          <span className="fm-row-ar" dir="rtl">{fullVowels(x.ar)}</span>
          <span className="fm-row-t">
            <b>{lang === 'ar' ? x.en : x[lang]}</b>
            <span className="muted">
              {tx(x.pos === 'verb' ? L.verb : L.noun, lang)} · {tx(L.root, lang)} <bdi dir="rtl">{x.root}</bdi>
              {!noUnit && ` · ${tx(L.unit, lang)} ${Number(x.unit.slice(3))}`}
            </span>
          </span>
          <span className="accent flip"><Icon name="arrow" /></span>
        </button>
      ))}
      {!list.length && <p className="muted">{tx(L.empty, lang)}</p>}
    </div>
  );
}

function FormView({ item, items }: { item: FormItem; items: FormItem[] }) {
  const { t } = useI18n();
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('forms'), '/forms'], [`${t('unit')} ${Number(item.unit.slice(3))}`, `/forms/${item.unit}`], [item.ar]]} />
      <FormBody item={item} items={items} onOpen={(id) => go('/forms/' + id)} />
    </Shell>
  );
}

/** The word's head, table tabs, legend, quiz and family: used by the page and by the sheet in «Слова». */
function FormBody({ item, items, onOpen }: { item: FormItem; items: FormItem[]; onOpen: (id: string) => void }) {
  const { lang } = useI18n();
  const { harakat } = useSettings();
  const [tab, setTab] = useSynced(`fmtab:${item.id}`, 0);
  const [mode, setMode] = useSynced<'table' | 'quiz' | 'write'>(`fmmode:${item.id}`, 'table');
  const tasks = useMemo(() => writeTasks(item, lang), [item, lang]);
  const table = item.tables[Math.min(tab, item.tables.length - 1)];
  const fam = item.family.map((f) => items.find((x) => x.id === f)).filter(Boolean) as FormItem[];
  return (
    <>
      <div className="fm-head panel">
        <button className="fm-big" dir="rtl" onClick={() => say(item.ar)}>{harakat ? fullVowels(item.ar) : stripMarks(item.ar)}</button>
        <div className="fm-head-t">
          <b>{lang === 'ar' ? item.en : item[lang]}</b>
          <span className="muted">{tx(item.pos === 'verb' ? L.verb : L.noun, lang)}{item.past ? ` · ${item.past}` : ''}</span>
          <span className="fm-root">
            {tx(L.root, lang)}:{' '}
            <span className="fm-rootchips" dir="rtl">
              {item.root.split(' ').map((c, i) => (
                <b key={i} className="fm fm-r fm-rootl">{c}</b>
              ))}
            </span>
          </span>
        </div>
      </div>
      <div className={`fm-tabs n${item.tables.length}`} role="tablist">
        {item.tables.map((tb, i) => (
          <button key={tb.id} role="tab" aria-selected={i === tab} className={i === tab ? 'on' : ''} onClick={() => (setTab(i), mode === 'write' && setMode('table'))}>
            {tx(tb.short, lang)}
          </button>
        ))}
      </div>
      <div className="fm-bar">
        <Legend lang={lang} />
        <div className="fm-modes">
          {(['quiz', 'write'] as const).map((m) => (
            <button key={m} className={`btn ${mode === m ? '' : 'ghost'} fm-quiz-btn`} aria-pressed={mode === m} onClick={() => setMode(mode === m ? 'table' : m)}>
              <Icon name={mode === m ? 'grammar' : m === 'quiz' ? 'star' : 'pen'} /> {tx(mode === m ? L.table : L[m], lang)}
            </button>
          ))}
        </div>
      </div>
      {mode !== 'write' && <h2 className="fm-title">{tx(table.title, lang)}</h2>}
      {mode === 'write' ? <FormsWrite key={item.id} id={item.id} meaning={lang === 'ar' ? item.en : item[lang]} tasks={tasks} lang={lang} /> : mode === 'quiz' ? <Quiz key={item.id + tab} id={item.id + tab} table={table} marks={harakat} lang={lang} /> : <TableView table={table} marks={harakat} lang={lang} />}
      {mode !== 'write' && table.note && <p className="ibox fm-note">{tx(table.note, lang)}</p>}
      {fam.length > 0 && (
        <>
          <h3 className="fm-h3">{tx(L.family, lang)}</h3>
          <div className="fm-family">
            {fam.map((f) => (
              <button key={f.id} className="fm-chip" onClick={() => onOpen(f.id)}>
                <span dir="rtl">{fullVowels(f.ar)}</span> <span className="muted">{lang === 'ar' ? f.en : f[lang]}</span>
              </button>
            ))}
          </div>
        </>
      )}
    </>
  );
}

/** Everything «Написать» can ask about a word: each different form once. */
function writeTasks(item: FormItem, lang: Lang): FormTask[] {
  const out = new Map<string, FormTask>();
  for (const tb of item.tables)
    for (const r of tb.rows)
      r.cells.forEach((c, j) => {
        const text = cellText(c);
        const col = tb.cols?.[j];
        const ask = [tx(tb.title, lang), col && tx(col, lang) + (col.sub ? ` (${tx(col.sub, lang)})` : ''), tx(r.label, lang)].filter(Boolean).join(' · ');
        if (text && !out.has(text)) out.set(text, { text, ask, ar: r.label.ar });
      });
  return [...out.values()];
}

/** Forms of one word in a sheet over the current page (Words: cards and typing), so practice is not lost. */
export function FormsSheet({ id, onClose }: { id: string; onClose: () => void }) {
  const { t } = useI18n();
  const [items, setItems] = useState<FormItem[]>();
  const [cur, setCur] = useSynced(`fmcur:${id}`, id, false);
  useEffect(() => void loadForms().then((x) => setItems(x as unknown as FormItem[])), []);
  useEffect(() => {
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    addEventListener('keydown', esc);
    document.body.classList.add('no-scroll');
    return () => (removeEventListener('keydown', esc), document.body.classList.remove('no-scroll'));
  }, [onClose]);
  const item = items?.find((x) => x.id === cur);
  return createPortal(
    <div className="fm-sheet-bg" onClick={onClose}>
      <div className="fm-sheet" role="dialog" aria-label={t('forms')} onClick={(e) => e.stopPropagation()}>
        <div className="fm-sheet-top">
          <b>{t('forms')}</b>
          <button className="icon-btn" onClick={onClose} aria-label={t('close')}>
            <Icon name="close" />
          </button>
        </div>
        {item && items && <FormBody key={item.id} item={item} items={items} onOpen={setCur} />}
      </div>
    </div>,
    document.body,
  );
}

/** Form id for an Arabic word (or undefined when the word has no forms table). */
export function useFormId(ar: string | undefined) {
  const [map, setMap] = useState<Map<string, string>>();
  useEffect(() => {
    loadForms().then((items) => setMap(new Map(items.flatMap((x) => x.keys.map((k) => [k, x.id] as [string, string])))));
  }, []);
  return ar ? map?.get(formKey(ar)) : undefined;
}

function TableView({ table, marks, lang }: { table: Table; marks: boolean; lang: Lang }) {
  return (
    <div className="fm-table panel">
      {table.cols && (
        <div className={`fm-tr fm-th c${table.cols.length}`}>
          <span />
          {table.cols.map((c, i) => (
            <span key={i}>
              {tx(c, lang)}
              {c.sub && <small className="fm-sub">{tx(c.sub, lang)}</small>}
            </span>
          ))}
        </div>
      )}
      {table.rows.map((r, i) => (
        <div key={i} className={`fm-tr c${r.cells.length}`}>
          <span className="fm-lab">
            {r.label.ar && <span className="fm-lab-ar" dir="rtl">{fullVowels(r.label.ar)}</span>}
            <span className="muted">{tx(r.label, lang)}</span>
          </span>
          {r.cells.map((c, j) => (
            <button key={j} className="fm-cell" onClick={() => say(cellText(c))}>
              <Word cell={c} marks={marks} />
            </button>
          ))}
        </div>
      ))}
      <p className="muted fm-hint">{tx(L.tapHint, lang)}</p>
    </div>
  );
}

function Quiz({ id, table, marks, lang }: { id: string; table: Table; marks: boolean; lang: Lang }) {
  const all = table.rows.flatMap((r, i) => r.cells.map((c, j) => ({ i, j, c, s: cellText(c) })));
  // numbers in the list, so that both screens of a live lesson show the same question
  const pickQ = (rnd: () => number = Math.random) => {
    const q = Math.floor(rnd() * all.length);
    const uniq = [...new Map(all.flatMap((x, k) => (x.s !== all[q].s ? [[x.s, k] as [string, number]] : []))).values()].slice();
    const mix = (l: number[]) => l.map((k) => [rnd(), k]).sort((a, b) => a[0] - b[0]).map((x) => x[1]);
    return { q, opts: mix([...mix(uniq).slice(0, 3), q]) };
  };
  const [no, setSt] = useSynced(`fq:${id}`, () => pickQ(inLive() ? seeded(id) : Math.random));
  const [picked, setPicked] = useSynced<number | null>(`fqp:${id}`, null);
  const [score, setScore] = useSynced(`fqs:${id}`, { ok: 0, n: 0 });
  const st = { q: all[no.q], opts: no.opts.map((k) => all[k]) };
  const row = table.rows[st.q.i];
  const col = table.cols?.[st.q.j];
  const choose = (k: number) => {
    if (picked !== null) return;
    setPicked(k);
    const ok = st.opts[k].s === st.q.s;
    setScore((s) => ({ ok: s.ok + (ok ? 1 : 0), n: s.n + 1 }));
    if (ok) say(st.q.s);
  };
  return (
    <div className="fm-quiz panel">
      <div className="fm-quiz-top">
        <span className="muted">{tx(L.pick, lang)}</span>
        <span className="ctag">{tx(L.score, lang)}: {score.ok} / {score.n}</span>
      </div>
      <div className="fm-quiz-q">
        {row.label.ar && <span className="fm-big-s" dir="rtl">{fullVowels(row.label.ar)}</span>}
        <b>{tx(row.label, lang)}</b>
        {col && <span className="muted">{tx(col, lang)}{col.sub ? ` (${tx(col.sub, lang)})` : ''}</span>}
      </div>
      <div className="fm-opts">
        {st.opts.map((o, k) => {
          const cls = picked === null ? '' : o.s === st.q.s ? 'right' : k === picked ? 'wrong' : '';
          return (
            <button key={k} className={`opt fm-opt ${cls} ${picked === null ? 'fm-plain' : ''}`} onClick={() => choose(k)}>
              <Word cell={o.c} marks={marks} />
            </button>
          );
        })}
      </div>
      {picked !== null && (
        <button className="btn fm-next" onClick={() => (setSt(pickQ()), setPicked(null))}>
          {tx(L.next, lang)} <Icon name="arrow" />
        </button>
      )}
    </div>
  );
}
