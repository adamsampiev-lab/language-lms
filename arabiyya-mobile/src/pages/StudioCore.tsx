// Tutor area, ready-made course (admin only): correct any lesson of Level 1… without code.
//   /studio/core/<book>                 units of the level
//   /studio/core/<book>/<unit>          its lessons
//   /studio/core/<book>/<unit>/<n>      the lesson: every block as a form (all 14 block types)
// The edited lessons of a unit are saved as one correction (overrides/<unit>); students get the
// corrected unit. "Restore" puts a lesson back as shipped. Changed Arabic has no recording until voiced.
import { useEffect, useState, useSyncExternalStore } from 'react';
import { backend } from '../backend';
import { forgetUnit, loadBuiltIn, loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { KIND, STEP } from '../strings';
import type { L, Lesson, Step } from '../types';
import { Icon } from '../components/ui';
import { Crumbs, Eyebrow, Panel, Shell } from '../components/shell';
import { BLOCKS, ImagePick, newStep, RowTools, type BlockType } from './Studio';

const T = {
  core: { ru: 'Готовые уровни', en: 'Ready-made levels' },
  coreHint: {
    ru: 'Исправляйте уроки готового курса: тексты, переводы, варианты ответов, картинки, порядок блоков. Ученики сразу видят исправленный урок.',
    en: 'Correct the lessons of the ready-made course: texts, translations, answers, pictures, block order. Students see the corrected lesson at once.',
  },
  level: { ru: 'Уровень', en: 'Level' },
  unit: { ru: 'Юнит', en: 'Unit' },
  lesson: { ru: 'Урок', en: 'Lesson' },
  units: { ru: 'юнитов', en: 'units' },
  blocks: { ru: 'блоков', en: 'blocks' },
  changed: { ru: 'изменён', en: 'edited' },
  studio: { ru: 'Кабинет репетитора', en: 'Tutor area' },
  restore: { ru: 'Вернуть исходный урок', en: 'Restore the original lesson' },
  restoreSure: { ru: 'Точно вернуть? Ваши правки этого урока пропадут', en: 'Restore? Your edits to this lesson will be lost' },
  preview: { ru: 'Посмотреть как ученик', en: 'View as a student' },
  addBlock: { ru: 'Добавить блок', en: 'Add a block' },
  whichBlock: { ru: 'Какой блок добавить?', en: 'Which block?' },
  audioNote: {
    ru: 'Изменённые или новые арабские фразы будут без звука, пока их не озвучим.',
    en: 'Changed or new Arabic phrases have no audio until they are voiced.',
  },
  saving: { ru: 'Сохраняется…', en: 'Saving…' },
  saved: { ru: 'Сохранено', en: 'Saved' },
  saveErr: { ru: 'Не сохранилось. Проверьте интернет', en: 'Not saved. Check the connection' },
  add: { ru: 'Добавить', en: 'Add' },
  del: { ru: 'Удалить', en: 'Delete' },
  numsHint: { ru: 'номера через запятую, с 0', en: 'numbers, comma-separated, from 0' },
  answerHint: { ru: 'номер правильного варианта, с 0', en: 'number of the right option, from 0' },
};
type TK = keyof typeof T;
function useT() {
  const { lang } = useI18n();
  return (k: TK) => (lang === 'ru' ? T[k].ru : T[k].en);
}

// Field names → labels
const LBL: Record<string, [string, string]> = {
  title: ['Задание', 'Task'],
  note: ['Пояснение', 'Note'],
  ar: ['Арабский', 'Arabic'],
  tr: ['Перевод', 'Translation'],
  ru: ['по-русски', 'Russian'],
  en: ['по-английски', 'English'],
  q: ['Вопрос', 'Question'],
  a: ['Ответ', 'Answer'],
  opts: ['Варианты', 'Options'],
  items: ['Пункты', 'Items'],
  lines: ['Реплики', 'Lines'],
  s: ['Кто говорит', 'Speaker'],
  pairs: ['Пары', 'Pairs'],
  b: ['Пара (текст)', 'Pair (text)'],
  bt: ['Пара (перевод)', 'Pair (translation)'],
  text: ['Текст', 'Text'],
  say: ['Что звучит', 'What is heard'],
  hideText: ['Скрыть текст до ответа', 'Hide the text until answered'],
  example: ['Пример', 'Example'],
  model: ['Образец ответа', 'Model answer'],
  cue: ['Подсказка', 'Cue'],
  rows: ['Строки таблицы', 'Table rows'],
  words: ['Слова', 'Words'],
  letter: ['Буква', 'Letter'],
  forms: ['Формы', 'Forms'],
  groups: ['Группы', 'Groups'],
  img: ['Картинка', 'Picture'],
  start: ['Начальный порядок', 'Starting order'],
  big: ['Крупный шрифт', 'Large text'],
  ref: ['Источник', 'Reference'],
  copy: ['Переписать', 'Copy out'],
  link: ['Ссылка', 'Link'],
  linkLabel: ['Текст кнопки', 'Button text'],
  src: ['Файл', 'File'],
  kind: ['Вид', 'Kind'],
};
const SKIP = new Set(['t', 'page', 'pages', 'mins', 'n']);
const AR_KEYS = new Set(['ar', 'q', 'say', 'text', 'letter', 'cue', 'b', 's']);
const isAr = (x: string) => /[\u0600-\u06FF]/.test(x);
const isL = (v: unknown): v is L =>
  !!v && typeof v === 'object' && !Array.isArray(v) && Object.keys(v).length > 0 && Object.entries(v).every(([k, x]) => ['ar', 'ru', 'en'].includes(k) && typeof x === 'string');

// ---------------------------------------------------------------------------------------------
// The unit being edited (one at a time), saved a moment after each change
interface CS {
  id: string;
  lessons: Lesson[] | null;
  orig: Lesson[] | null;
  status: '' | 'saving' | 'saved' | 'err';
}
let cs: CS = { id: '', lessons: null, orig: null, status: '' };
const subs = new Set<() => void>();
const setCs = (x: Partial<CS>) => {
  cs = { ...cs, ...x };
  subs.forEach((l) => l());
};
const useCs = () =>
  useSyncExternalStore(
    (l) => (subs.add(l), () => subs.delete(l)),
    () => cs,
  );
let timer: ReturnType<typeof setTimeout> | undefined;
async function saveNow() {
  clearTimeout(timer);
  timer = undefined;
  const { id, lessons, orig } = cs;
  if (!id || !lessons) return;
  try {
    const same = JSON.stringify(lessons) === JSON.stringify(orig);
    await (await backend()).saveOverride(id, same ? null : lessons);
    forgetUnit(id);
    setCs({ status: 'saved' });
  } catch {
    setCs({ status: 'err' });
  }
}
const flush = () => (timer ? saveNow() : Promise.resolve());
addEventListener('beforeunload', () => void flush());
async function openUnit(id: string) {
  if (cs.id === id && cs.lessons) return;
  await flush();
  setCs({ id, lessons: null, orig: null, status: '' });
  const [u, o] = await Promise.all([loadBuiltIn(id), (await backend()).getOverride(id).catch(() => null)]);
  if (cs.id === id) setCs({ lessons: o ?? structuredClone(u.lessons), orig: u.lessons });
}
function editLesson(n: number, f: (l: Lesson) => void) {
  if (!cs.lessons) return;
  setCs({
    lessons: cs.lessons.map((l) => {
      if (l.n !== n) return l;
      const c = structuredClone(l);
      f(c);
      return c;
    }),
    status: 'saving',
  });
  clearTimeout(timer);
  timer = setTimeout(saveNow, 900);
}
const move = <X,>(a: X[], i: number, d: number) => {
  const j = i + d;
  if (j >= 0 && j < a.length) [a[i], a[j]] = [a[j], a[i]];
};

// ---------------------------------------------------------------------------------------------
/** Card(s) on the Tutor area's first page. */
export function CoreLevels() {
  const t = useT();
  const { tx } = useI18n();
  const idx = useLoad(loadIndex, []);
  if (!idx) return null;
  const books = idx.books.filter((b) => !b.custom && idx.units.some((u) => u.book === b.n && u.ready));
  return (
    <>
      <h2 className="h2 studio-h2">{t('core')}</h2>
      <p className="muted">{t('coreHint')}</p>
      <div className="cards-col studio-list">
        {books.map((b) => (
          <Panel key={b.n} className="unit-card" onClick={() => go(`/studio/core/b${b.n}`)}>
            <Eyebrow>{tx(b.level)}</Eyebrow>
            <span className="studio-title">
              {t('level')} {b.n}
            </span>
            <span className="card-go">
              {idx.units.filter((u) => u.book === b.n && u.ready).length} {t('units')} <Icon name="arrow" />
            </span>
          </Panel>
        ))}
      </div>
    </>
  );
}

export function Core({ parts }: { parts: string[] }) {
  const [book, unit, n] = parts;
  useEffect(() => () => void flush(), [parts.join('/')]);
  if (unit && n) return <CoreLesson book={book} unit={unit} n={Number(n)} />;
  if (unit) return <CoreUnit book={book} unit={unit} />;
  return <CoreBook book={book || 'b1'} />;
}

function CoreBook({ book }: { book: string }) {
  const t = useT();
  const { t: tt, tx } = useI18n();
  const idx = useLoad(loadIndex, []);
  const bn = Number(book.slice(1));
  return (
    <Shell>
      <Crumbs items={[[tt('home'), '/'], [t('studio'), '/studio'], [`${t('level')} ${bn}`]]} />
      <h1 className="display page-title">
        {t('level')} {bn}
      </h1>
      <div className="cards-col studio-list">
        {idx?.units
          .filter((u) => u.book === bn && u.ready)
          .map((u) => (
            <Panel key={u.id} className="unit-card" onClick={() => go(`/studio/core/${book}/${u.id}`)}>
              <Eyebrow>
                {t('unit')} {u.n}
              </Eyebrow>
              <span className="studio-title">{tx(u.title)}</span>
              <span className="card-go">
                <Icon name="arrow" />
              </span>
            </Panel>
          ))}
      </div>
    </Shell>
  );
}

function CoreUnit({ book, unit }: { book: string; unit: string }) {
  const t = useT();
  const { tx, lang } = useI18n();
  const { lessons, orig, id } = useCs();
  useEffect(() => void openUnit(unit), [unit]);
  const bn = Number(book.slice(1));
  const un = Number(unit.slice(unit.indexOf('u') + 1));
  const ready = id === unit && lessons && orig;
  return (
    <Shell>
      <Crumbs items={[[t('studio'), '/studio'], [`${t('level')} ${bn}`, `/studio/core/${book}`], [`${t('unit')} ${un}`]]} />
      <div className="studio-head">
        <h1 className="display page-title">
          {t('unit')} {un}
        </h1>
        <SaveState />
      </div>
      {!ready ? (
        <div className="loading" />
      ) : (
        <ul className="studio-lessons">
          {lessons.map((l) => {
            const o = orig.find((x) => x.n === l.n);
            const changed = JSON.stringify(o) !== JSON.stringify(l);
            return (
              <li key={l.n} className="studio-lesson">
                <button className="studio-lesson-go" onClick={() => go(`/studio/core/${book}/${unit}/${l.n}`)}>
                  <Icon name="pen" />
                  <span>
                    <b>
                      {t('lesson')} {l.n}
                    </b>{' '}
                    · {tx(l.title) || KIND[l.kind]?.[lang]}
                    <br />
                    <small className="muted">
                      {l.steps.length} {t('blocks')}
                      {changed && <span className="st-tag on"> {t('changed')}</span>}
                    </small>
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
      )}
    </Shell>
  );
}

function SaveState() {
  const t = useT();
  const { status } = useCs();
  if (!status) return null;
  return (
    <span className={`save-state ${status}`}>
      {status === 'saved' && <Icon name="check" />}
      {t(status === 'saving' ? 'saving' : status === 'saved' ? 'saved' : 'saveErr')}
    </span>
  );
}

function CoreLesson({ book, unit, n }: { book: string; unit: string; n: number }) {
  const t = useT();
  const { tx, lang } = useI18n();
  const { lessons, orig, id } = useCs();
  const [picking, setPicking] = useState(false);
  const [sure, setSure] = useState(false);
  useEffect(() => void openUnit(unit), [unit]);
  const bn = Number(book.slice(1));
  const un = Number(unit.slice(unit.indexOf('u') + 1));
  const l = id === unit ? lessons?.find((x) => x.n === n) : undefined;
  const o = orig?.find((x) => x.n === n);
  const e = (f: (x: Lesson) => void) => editLesson(n, f);
  const add = (b: BlockType) => {
    e((x) => {
      const hw = x.steps.findIndex((s) => s.t === 'homework');
      x.steps.splice(hw >= 0 ? hw : x.steps.length, 0, newStep(b, lang));
    });
    setPicking(false);
  };
  return (
    <Shell>
      <Crumbs
        items={[
          [t('studio'), '/studio'],
          [`${t('level')} ${bn}`, `/studio/core/${book}`],
          [`${t('unit')} ${un}`, `/studio/core/${book}/${unit}`],
          [`${t('lesson')} ${n}`],
        ]}
      />
      <div className="studio-head">
        <h1 className="display page-title">{l ? tx(l.title) || `${t('lesson')} ${n}` : `${t('lesson')} ${n}`}</h1>
        <SaveState />
      </div>
      {!l ? (
        <div className="loading" />
      ) : (
        <>
          <p className="ibox">{t('audioNote')}</p>
          {l.steps.map((st, i) => (
            <CoreBlock
              key={i + ':' + l.steps.length + ':' + st.t}
              step={st}
              i={i}
              n={l.steps.length}
              unit={unit}
              onSet={(v) => e((x) => void (x.steps[i] = v))}
              onMove={(d) => e((x) => move(x.steps, i, d))}
              onDel={() => e((x) => void x.steps.splice(i, 1))}
            />
          ))}
          {picking ? (
            <Panel className="stack">
              <Eyebrow>{t('whichBlock')}</Eyebrow>
              <div className="block-grid">
                {BLOCKS.map((b) => (
                  <button key={b.id} className="block-tile" onClick={() => add(b.id)}>
                    <Icon name={b.icon} />
                    <strong>{(lang === 'ru' ? b.ru : b.en)[0]}</strong>
                    <small className="muted">{(lang === 'ru' ? b.ru : b.en)[1]}</small>
                  </button>
                ))}
              </div>
            </Panel>
          ) : (
            <button className="btn block" onClick={() => setPicking(true)}>
              + {t('addBlock')}
            </button>
          )}
          <button className="btn ghost block" onClick={async () => (await flush(), go(`/lesson/${unit}/${n}`))}>
            <Icon name="eye" /> {t('preview')}
          </button>
          {o && JSON.stringify(o) !== JSON.stringify(l) && (
            <div className="studio-danger">
              {sure ? (
                <button className="btn small danger" onClick={() => (e((x) => Object.assign(x, structuredClone(o))), setSure(false))} onBlur={() => setSure(false)} autoFocus>
                  {t('restoreSure')}
                </button>
              ) : (
                <button className="btn text" onClick={() => setSure(true)}>
                  ↺ {t('restore')}
                </button>
              )}
            </div>
          )}
        </>
      )}
    </Shell>
  );
}

function CoreBlock({ step, i, n, unit, onSet, onMove, onDel }: { step: Step; i: number; n: number; unit: string; onSet: (s: Step) => void; onMove: (d: number) => void; onDel: () => void }) {
  const { lang, tx } = useI18n();
  const [open, setOpen] = useState(false);
  const name = STEP[step.t]?.[lang] ?? step.t;
  return (
    <Panel className="stack studio-block">
      <div className="studio-row">
        <button className="block-head" onClick={() => setOpen(!open)} aria-expanded={open}>
          <span className="block-ico">
            <Icon name={open ? 'pen' : 'page'} />
          </span>
          <span>
            <strong>
              {i + 1}. {name}
            </strong>
            {!open && step.title && <small className="muted core-sub">{tx(step.title)}</small>}
          </span>
        </button>
        <RowTools i={i} n={n} onMove={onMove} onDel={onDel} />
      </div>
      {open && (
        <div className="stack block-body core-form">
          <Node value={step} k="" unit={unit} onSet={(v) => onSet(v as Step)} top />
        </div>
      )}
    </Panel>
  );
}

// ---------------------------------------------------------------------------------------------
// A form for any block: strings, translations, numbers, switches, pictures and lists of them
const blank = (v: unknown): unknown => {
  if (typeof v === 'string') return '';
  if (typeof v === 'number') return 0;
  if (typeof v === 'boolean') return false;
  if (Array.isArray(v)) return v.length && Array.isArray(v[0]) ? [] : v.every((x) => typeof x === 'string') ? ['', ''].slice(0, Math.min(2, v.length)) : [];
  if (v && typeof v === 'object') return Object.fromEntries(Object.entries(v).filter(([k]) => k !== 'img').map(([k, x]) => [k, blank(x)]));
  return v;
};

function Node({ value, k, unit, onSet, top }: { value: unknown; k: string; unit: string; onSet: (v: unknown) => void; top?: boolean }) {
  const { lang } = useI18n();
  const t = useT();
  const label = LBL[k] ? (lang === 'ru' ? LBL[k][0] : LBL[k][1]) : k;
  if (k === 'img' && (typeof value === 'string' || value === undefined))
    return (
      <div className="fld">
        <span>{label}</span>
        <ImagePick unit={unit} img={value as string | undefined} onChange={(v) => onSet(v)} />
      </div>
    );
  if (typeof value === 'string') {
    const ar = AR_KEYS.has(k) || isAr(value);
    const long = value.length > 60;
    const props = {
      value,
      dir: ar ? 'rtl' : 'auto',
      lang: ar ? 'ar' : undefined,
      className: ar ? 'ar-input' : '',
      onChange: (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => onSet(e.target.value),
    };
    return (
      <label className="fld">
        {k && <span>{label}</span>}
        {long ? <textarea rows={Math.min(8, Math.ceil(value.length / 50) + 1)} {...props} /> : <input {...props} />}
      </label>
    );
  }
  if (typeof value === 'number')
    return (
      <label className="fld">
        <span>
          {label} {k === 'a' && <small className="muted">({t('answerHint')})</small>}
        </span>
        <input type="number" min={0} value={value} onChange={(e) => onSet(Number(e.target.value) || 0)} />
      </label>
    );
  if (typeof value === 'boolean')
    return (
      <label className="chk">
        <input type="checkbox" checked={value} onChange={(e) => onSet(e.target.checked)} /> {label}
      </label>
    );
  if (isL(value))
    return (
      <div className="fld core-l">
        <span>{label}</span>
        <div className="core-l-row">
          {(['ar', 'ru', 'en'] as const)
            .filter((x) => x in value || (x !== 'ar' && k !== 'title'))
            .map((x) => (
              <input
                key={x}
                dir={x === 'ar' ? 'rtl' : 'auto'}
                lang={x}
                className={x === 'ar' ? 'ar-input' : ''}
                placeholder={LBL[x][lang === 'ru' ? 0 : 1]}
                value={value[x] ?? ''}
                onChange={(e) => onSet({ ...value, [x]: e.target.value })}
              />
            ))}
        </div>
      </div>
    );
  if (Array.isArray(value)) {
    if (value.length && value.every((x) => typeof x === 'number'))
      return (
        <label className="fld">
          <span>
            {label} <small className="muted">({t('numsHint')})</small>
          </span>
          <input
            value={value.join(', ')}
            onChange={(e) =>
              onSet(
                e.target.value
                  .split(/[,\s]+/)
                  .filter(Boolean)
                  .map(Number)
                  .filter((x) => !isNaN(x)),
              )
            }
          />
        </label>
      );
    const set = (i: number, v: unknown) => onSet(value.map((x, j) => (j === i ? v : x)));
    return (
      <div className="fld core-list">
        <span>{label}</span>
        <div className="rows">
          {value.map((x, i) => (
            <div key={i + ':' + value.length} className={`row-card core-item ${typeof x === 'string' ? 'flat' : ''}`}>
              <div className="core-item-body">
                <Node value={x} k="" unit={unit} onSet={(v) => set(i, v)} />
              </div>
              <RowTools
                i={i}
                n={value.length}
                onMove={(d) => {
                  const c = [...value];
                  move(c, i, d);
                  onSet(c);
                }}
                onDel={() => onSet(value.filter((_, j) => j !== i))}
              />
            </div>
          ))}
        </div>
        <button type="button" className="btn ghost small core-add" onClick={() => onSet([...value, blank(value[value.length - 1] ?? '')])}>
          + {t('add')}
        </button>
      </div>
    );
  }
  if (value && typeof value === 'object') {
    const o = value as Record<string, unknown>;
    return (
      <div className={top ? 'stack' : 'core-obj'}>
        {Object.keys(o)
          .filter((x) => !SKIP.has(x))
          .map((x) => (
            <Node key={x} value={o[x]} k={x} unit={unit} onSet={(v) => onSet(v === undefined ? Object.fromEntries(Object.entries(o).filter(([y]) => y !== x)) : { ...o, [x]: v })} />
          ))}
      </div>
    );
  }
  return null;
}
