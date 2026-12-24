// Tutor area, ready-made course (admin only): correct any lesson of Level 1… without code.
//   /studio/core/<book>                 units of the level
//   /studio/core/<book>/<unit>          its lessons
//   /studio/core/<book>/<unit>/<n>      the lesson: every block as a form (all 14 block types)
// The edited lessons of a unit are saved as one correction (overrides/<unit>); students get the
// corrected unit. "Restore" puts a lesson back as shipped. Changed Arabic has no recording until voiced.
import { useEffect, useState, useSyncExternalStore } from 'react';
import { backend } from '../backend';
import { forgetUnit, isExtraUnit, lessonMeta, loadBuiltIn, loadStatic, refreshExtras, useLoad, type BookExtra } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { KIND, STEP } from '../strings';
import type { L, Lesson, LessonKind, Step } from '../types';
import { Icon } from '../components/ui';
import { Crumbs, Eyebrow, Panel, Shell } from '../components/shell';
import { BLOCKS, ImagePick, newStep, RowTools, LessonFilesPanel, VideoBlockForm, type BlockType } from './Studio';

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
  newUnit: { ru: 'Новый юнит', en: 'New unit' },
  newLesson: { ru: 'Новый урок', en: 'New lesson' },
  addUnit: { ru: 'Добавить юнит', en: 'Add a unit' },
  addLesson: { ru: 'Добавить урок', en: 'Add a lesson' },
  added: { ru: 'новый', en: 'new' },
  unitTitle: { ru: 'Название юнита', en: 'Unit title' },
  lessonTitle: { ru: 'Название урока', en: 'Lesson title' },
  kind: { ru: 'Вид урока', en: 'Lesson type' },
  emptyLesson: { ru: 'В уроке пока нет блоков. Добавьте первый.', en: 'No blocks yet. Add the first one.' },
  delUnit: { ru: 'Удалить юнит', en: 'Delete the unit' },
  delUnitSure: { ru: 'Точно удалить юнит со всеми уроками?', en: 'Delete the unit with all its lessons?' },
  sure: { ru: 'Точно удалить?', en: 'Delete?' },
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
// The level's additions (new units, lesson lists) and the unit being edited, saved a moment after each change
interface CS {
  book: number;
  extra: BookExtra | null;
  id: string; // unit being edited
  lessons: Lesson[] | null;
  orig: Lesson[] | null; // as shipped (null for a unit added here)
  status: '' | 'saving' | 'saved' | 'err';
}
let cs: CS = { book: 0, extra: null, id: '', lessons: null, orig: null, status: '' };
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
let unitDirty = false;
let extraDirty = false;
async function saveNow() {
  clearTimeout(timer);
  timer = undefined;
  const { id, lessons, orig, extra, book } = cs;
  try {
    const be = await backend();
    if (unitDirty && id && lessons) {
      if (isExtraUnit(id)) {
        const u = extra?.units.find((x) => x.id === id);
        if (u) u.lessons = lessons;
      } else {
        const same = JSON.stringify(lessons) === JSON.stringify(orig);
        await be.saveOverride(id, same ? null : lessons);
        if (extra) {
          if (same) delete extra.meta[id];
          else extra.meta[id] = lessonMeta(lessons);
        }
      }
      forgetUnit(id);
      extraDirty = true;
    }
    if (extraDirty && extra) await be.saveOverride('_b' + book, extra.units.length || Object.keys(extra.meta).length ? extra : null);
    unitDirty = extraDirty = false;
    refreshExtras();
    setCs({ status: 'saved' });
  } catch {
    setCs({ status: 'err' });
  }
}
const flush = () => (timer ? saveNow() : Promise.resolve());
addEventListener('beforeunload', () => void flush());
const later = () => {
  setCs({ status: 'saving' });
  clearTimeout(timer);
  timer = setTimeout(saveNow, 900);
};
async function openBook(book: number) {
  if (cs.book === book && cs.extra) return;
  await flush();
  setCs({ book, extra: null, id: '', lessons: null, orig: null, status: '' });
  const x = await (await backend()).getOverride<BookExtra>('_b' + book).catch(() => null);
  if (cs.book === book) setCs({ extra: { units: x?.units ?? [], meta: x?.meta ?? {} } });
}
async function openUnit(book: number, id: string) {
  await openBook(book);
  if (cs.id === id && cs.lessons) return;
  await flush();
  setCs({ id, lessons: null, orig: null });
  if (isExtraUnit(id)) {
    const u = cs.extra?.units.find((x) => x.id === id);
    setCs({ lessons: structuredClone(u?.lessons ?? []), orig: null });
    return;
  }
  const [u, o] = await Promise.all([loadBuiltIn(id), (await backend()).getOverride(id).catch(() => null)]);
  if (cs.id === id) setCs({ lessons: o ?? structuredClone(u.lessons), orig: u.lessons });
}
function editLessons(f: (ls: Lesson[]) => void) {
  if (!cs.lessons) return;
  const c = structuredClone(cs.lessons);
  f(c);
  setCs({ lessons: c });
  unitDirty = true;
  later();
}
const editLesson = (n: number, f: (l: Lesson) => void) =>
  editLessons((ls) => {
    const l = ls.find((x) => x.n === n);
    if (l) f(l);
  });
function editExtra(f: (x: BookExtra) => void) {
  if (!cs.extra) return;
  const c = structuredClone(cs.extra);
  f(c);
  setCs({ extra: c });
  extraDirty = true;
  later();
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
  const idx = useLoad(loadStatic, []);
  if (!idx) return null;
  const books = idx.books.filter((b) => idx.units.some((u) => u.book === b.n && u.ready));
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
              <Icon name="arrow" />
            </span>
          </Panel>
        ))}
      </div>
    </>
  );
}

export function Core({ parts }: { parts: string[] }) {
  const [book, unit, n] = parts;
  const bn = Number((book || 'b1').slice(1)) || 1;
  useEffect(() => () => void flush(), [parts.join('/')]);
  if (unit && n) return <CoreLesson bn={bn} unit={unit} n={Number(n)} />;
  if (unit) return <CoreUnit bn={bn} unit={unit} />;
  return <CoreBook bn={bn} />;
}

/** Units of a level: the shipped ones and those added here, with their numbers. */
function useUnits(bn: number) {
  const idx = useLoad(loadStatic, []);
  const { extra } = useCs();
  if (!idx || !extra) return null;
  const own = idx.units.filter((u) => u.book === bn && u.ready).map((u) => ({ id: u.id, n: u.n, title: u.title, added: false }));
  const last = Math.max(0, ...idx.units.filter((u) => u.book === bn).map((u) => u.n));
  return [...own, ...extra.units.map((u, i) => ({ id: u.id, n: last + i + 1, title: u.title, added: true }))];
}

function CoreBook({ bn }: { bn: number }) {
  const t = useT();
  const { t: tt, tx, lang } = useI18n();
  useEffect(() => void openBook(bn), [bn]);
  const list = useUnits(bn);
  const add = () => {
    const ids = new Set(cs.extra?.units.map((u) => u.id));
    let k = 1;
    while (ids.has(`b${bn}x${String(k).padStart(2, '0')}`)) k++;
    const id = `b${bn}x${String(k).padStart(2, '0')}`;
    editExtra((x) => void x.units.push({ id, title: { ar: '', ru: T.newUnit.ru, en: T.newUnit.en }, lessons: [] }));
    go(`/studio/core/b${bn}/${id}`);
  };
  return (
    <Shell>
      <Crumbs items={[[tt('home'), '/'], [t('studio'), '/studio'], [`${t('level')} ${bn}`]]} />
      <div className="studio-head">
        <h1 className="display page-title">
          {t('level')} {bn}
        </h1>
        <SaveState />
      </div>
      {!list ? (
        <div className="loading" />
      ) : (
        <div className="cards-col studio-list">
          {list.map((u) => (
            <Panel key={u.id} className="unit-card" onClick={() => go(`/studio/core/b${bn}/${u.id}`)}>
              <Eyebrow>
                {t('unit')} {u.n}
                {u.added && <span className="st-tag on"> {t('added')}</span>}
              </Eyebrow>
              <span className="studio-title">{tx(u.title) || (lang === 'ru' ? T.newUnit.ru : T.newUnit.en)}</span>
              <span className="card-go">
                <Icon name="arrow" />
              </span>
            </Panel>
          ))}
          <button className="btn block" onClick={add}>
            + {t('addUnit')}
          </button>
        </div>
      )}
    </Shell>
  );
}

function CoreUnit({ bn, unit }: { bn: number; unit: string }) {
  const t = useT();
  const { tx, lang } = useI18n();
  const { lessons, orig, id, extra } = useCs();
  const [sure, setSure] = useState(false);
  useEffect(() => void openUnit(bn, unit), [bn, unit]);
  const list = useUnits(bn);
  const me = list?.find((u) => u.id === unit);
  const added = isExtraUnit(unit);
  const xu = extra?.units.find((u) => u.id === unit);
  const ready = id === unit && lessons;
  const addLesson = () => {
    const n = Math.max(0, ...(lessons ?? []).map((l) => l.n)) + 1;
    editLessons((ls) => void ls.push({ n, kind: 'vocab', title: { ar: '', ru: T.newLesson.ru, en: T.newLesson.en }, pages: [], steps: [] }));
    go(`/studio/core/b${bn}/${unit}/${n}`);
  };
  return (
    <Shell>
      <Crumbs items={[[t('studio'), '/studio'], [`${t('level')} ${bn}`, `/studio/core/b${bn}`], [`${t('unit')} ${me?.n ?? ''}`]]} />
      <div className="studio-head">
        <h1 className="display page-title">
          {t('unit')} {me?.n ?? ''}
        </h1>
        <SaveState />
      </div>
      {added && xu && (
        <Panel className="stack">
          <LFields label={t('unitTitle')} value={xu.title} onSet={(v) => editExtra((x) => void (x.units.find((u) => u.id === unit)!.title = v))} />
        </Panel>
      )}
      {!ready ? (
        <div className="loading" />
      ) : (
        <>
          <ul className="studio-lessons">
            {lessons.map((l) => {
              const o = orig?.find((x) => x.n === l.n);
              const isNew = !o;
              const changed = !isNew && JSON.stringify(o) !== JSON.stringify(l);
              return (
                <li key={l.n} className="studio-lesson">
                  <button className="studio-lesson-go" onClick={() => go(`/studio/core/b${bn}/${unit}/${l.n}`)}>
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
                        {isNew && !added && <span className="st-tag on"> {t('added')}</span>}
                      </small>
                    </span>
                  </button>
                  {isNew && <DelBtn onDel={() => editLessons((ls) => void ls.splice(ls.findIndex((x) => x.n === l.n), 1))} />}
                </li>
              );
            })}
          </ul>
          <button className="btn block" onClick={addLesson}>
            + {t('addLesson')}
          </button>
          {added && (
            <div className="studio-danger">
              {sure ? (
                <button
                  className="btn small danger"
                  onBlur={() => setSure(false)}
                  autoFocus
                  onClick={() => {
                    setCs({ id: '', lessons: null });
                    unitDirty = false;
                    editExtra((x) => void (x.units = x.units.filter((u) => u.id !== unit)));
                    go(`/studio/core/b${bn}`);
                  }}
                >
                  {t('delUnitSure')}
                </button>
              ) : (
                <button className="btn text" onClick={() => setSure(true)}>
                  <Icon name="trash" /> {t('delUnit')}
                </button>
              )}
            </div>
          )}
        </>
      )}
    </Shell>
  );
}

function DelBtn({ onDel }: { onDel: () => void }) {
  const t = useT();
  const [sure, setSure] = useState(false);
  return sure ? (
    <button className="btn small danger" onClick={onDel} onBlur={() => setSure(false)} autoFocus>
      {t('sure')}
    </button>
  ) : (
    <button className="icon-btn" onClick={() => setSure(true)} aria-label={t('del')} title={t('del')}>
      <Icon name="trash" />
    </button>
  );
}

function LFields({ label, value, onSet }: { label: string; value: L; onSet: (v: L) => void }) {
  const { lang } = useI18n();
  return (
    <div className="fld core-l">
      <span>{label}</span>
      <div className="core-l-row">
        {(['ar', 'ru', 'en'] as const).map((x) => (
          <input
            key={x}
            dir={x === 'ar' ? 'rtl' : 'auto'}
            lang={x}
            className={x === 'ar' ? 'ar-input' : ''}
            placeholder={LBL[x === 'ar' ? 'ar' : x][lang === 'ru' ? 0 : 1]}
            value={value[x] ?? ''}
            onChange={(e) => onSet({ ...value, [x]: e.target.value })}
          />
        ))}
      </div>
    </div>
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

function CoreLesson({ bn, unit, n }: { bn: number; unit: string; n: number }) {
  const t = useT();
  const { tx, lang } = useI18n();
  const { lessons, orig, id } = useCs();
  const [picking, setPicking] = useState(false);
  const [sure, setSure] = useState(false);
  const [fresh, setFresh] = useState(-1);
  useEffect(() => void openUnit(bn, unit), [bn, unit]);
  const list = useUnits(bn);
  const un = list?.find((u) => u.id === unit)?.n ?? '';
  const l = id === unit ? lessons?.find((x) => x.n === n) : undefined;
  const o = orig?.find((x) => x.n === n);
  const e = (f: (x: Lesson) => void) => editLesson(n, f);
  const add = (b: BlockType) => {
    e((x) => {
      const hw = x.steps.findIndex((s) => s.t === 'homework');
      const at = hw >= 0 ? hw : x.steps.length;
      x.steps.splice(at, 0, newStep(b, lang));
      setFresh(at);
    });
    setPicking(false);
  };
  return (
    <Shell>
      <Crumbs
        items={[
          [t('studio'), '/studio'],
          [`${t('level')} ${bn}`, `/studio/core/b${bn}`],
          [`${t('unit')} ${un}`, `/studio/core/b${bn}/${unit}`],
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
          <Panel className="stack">
            <LFields label={t('lessonTitle')} value={l.title} onSet={(v) => e((x) => void (x.title = v))} />
            <label className="fld">
              <span>{t('kind')}</span>
              <select value={l.kind} onChange={(ev) => e((x) => void (x.kind = ev.target.value as LessonKind))}>
                {Object.keys(KIND).map((k) => (
                  <option key={k} value={k}>
                    {KIND[k][lang]}
                  </option>
                ))}
              </select>
            </label>
          </Panel>
          <p className="ibox">{t('audioNote')}</p>
          {l.steps.length === 0 && <p className="muted">{t('emptyLesson')}</p>}
          {l.steps.map((st, i) => (
            <CoreBlock
              key={i + ':' + l.steps.length + ':' + st.t}
              step={st}
              i={i}
              n={l.steps.length}
              unit={unit}
              startOpen={i === fresh}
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
          <LessonFilesPanel unit={unit} n={n} />
          <button className="btn ghost block" disabled={!l.steps.length} onClick={async () => (await flush(), go(`/lesson/${unit}/${n}`))}>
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

function CoreBlock({ step, i, n, unit, startOpen, onSet, onMove, onDel }: { step: Step; i: number; n: number; unit: string; startOpen?: boolean; onSet: (s: Step) => void; onMove: (d: number) => void; onDel: () => void }) {
  const { lang, tx } = useI18n();
  const [open, setOpen] = useState(!!startOpen);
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
          {step.t === 'vblock' ? (
            <VideoBlockForm vid={step.vid} onVid={(id) => onSet({ ...step, vid: id })} />
          ) : (
            <Node value={step} k="" unit={unit} onSet={(v) => onSet(v as Step)} top />
          )}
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
