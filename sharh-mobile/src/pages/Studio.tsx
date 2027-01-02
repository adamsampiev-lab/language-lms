// Tutor area (/studio): tutors and the admin make their own levels, units, lessons and blocks with
// simple forms, no code. Blocks are the app's own step types, so lessons look like the built-in ones.
//   /studio                    levels
//   /studio/<level>            the level: units and their lessons
//   /studio/<level>/<unit>/<lesson>   the lesson: its blocks
// Saving is automatic (a moment after each change). Pictures are made smaller in the browser
// (at most 100 KB) and stored separately.
import { count } from '../plural';
import { LessonVideos, VideoEditor } from '../components/VideoForm';
import { useVideo } from '../video';
import { useA } from '../acc-strings';
import { Files, filesTitle } from '../components/Files';
import { useEffect, useRef, useState, useSyncExternalStore, type ReactNode } from 'react';
import { backend, isBoss, useAccount, type Profile } from '../backend';
import { loadIndex, loadStatic, refreshCustom, useLoad } from '../content';
import { ADD_FROM, baseOf, lessonNo, newKey, shownLessons, unitId, type CLesson, type CLevel, type CUnit } from '../custom';
import { useI18n } from '../i18n';
import { go } from '../router';
import { KIND } from '../strings';
import type { L, LessonKind, Step } from '../types';
import { Icon, Pic } from '../components/ui';
import { Crumbs, Eyebrow, Panel, Shell } from '../components/shell';
import { MyContacts } from '../components/MyContacts';
import { TutorCode } from '../components/TutorCode';
import { Core } from './StudioCore';

// ---------------------------------------------------------------------------------------------
// Texts 
const S = {
  studio: { ru: 'Кабинет репетитора', ar: 'مكتب المعلّم' },
  onlyTutors: { ru: 'Кабинет доступен только репетитору.', ar: 'هذه الصفحة للمعلّم فقط.' },
  toAccount: { ru: 'Войти', ar: 'تسجيل الدخول' },
  newLevel: { ru: 'Мой уровень', ar: 'مستواي' },
  levelTitle: { ru: 'Название уровня', ar: 'اسم المستوى' },
  levelSub: { ru: 'Коротко о нём (необязательно)', ar: 'وصف قصير (اختياري)' },
  published: { ru: 'Показывать ученикам', ar: 'إظهاره للطلاب' },
  publishedOn: { ru: 'Опубликован', ar: 'منشور' },
  draft: { ru: 'Черновик', ar: 'مسودّة' },
  draftHint: { ru: 'Черновик видит только репетитор.', ar: 'المسودّة يراها المعلّم فقط.' },
  author: { ru: 'Автор', ar: 'المؤلّف' },
  readOnly: { ru: 'Это уровень другого репетитора: можно смотреть, менять нельзя.', ar: 'هذا مستوى معلّم آخر: يمكنك المشاهدة دون التعديل.' },
  unit: { ru: 'Юнит', ar: 'الوحدة' },
  lesson: { ru: 'Урок', ar: 'الدرس' },
  units: { ru: 'юнитов', ar: 'وحدات' },
  addUnit: { ru: 'Добавить юнит', ar: 'أضف وحدة' },
  addLesson: { ru: 'Добавить урок', ar: 'أضف درسًا' },
  titleAr: { ru: 'Название по-арабски (необязательно)', ar: 'العنوان بالعربية (اختياري)' },
  titleTr: { ru: 'Название (перевод)', ar: 'العنوان (ترجمة)' },
  kind: { ru: 'Тип урока', ar: 'نوع الدرس' },
  blocks: { ru: 'блоков', ar: 'أقسام' },
  emptyLesson: { ru: 'Пустой урок ученики не увидят.', ar: 'الدرس الفارغ لا يراه الطلاب.' },
  addBlock: { ru: 'Добавить блок', ar: 'أضف قسمًا' },
  whichBlock: { ru: 'Какой блок добавить?', ar: 'أيّ قسم تضيف؟' },
  preview: { ru: 'Посмотреть как ученик', ar: 'شاهده كما يراه الطالب' },
  saving: { ru: 'Сохраняю…', ar: 'جارٍ الحفظ…' },
  saved: { ru: 'Сохранено', ar: 'تمّ الحفظ' },
  saveErr: { ru: 'Не сохранилось. Проверьте интернет.', ar: 'لم يُحفظ. تحقّق من الاتصال.' },
  del: { ru: 'Удалить', ar: 'حذف' },
  delLesson: { ru: 'Удалить урок', ar: 'احذف الدرس' },
  delLessonSure: { ru: 'Точно удалить урок?', ar: 'هل تؤكّد حذف الدرس؟' },
  sure: { ru: 'Точно удалить?', ar: 'هل تؤكّد الحذف؟' },
  up: { ru: 'Выше', ar: 'إلى أعلى' },
  down: { ru: 'Ниже', ar: 'إلى أسفل' },
  taskAr: { ru: 'Задание по-арабски (необязательно)', ar: 'التعليمة بالعربية (اختياري)' },
  taskTr: { ru: 'Задание (перевод)', ar: 'التعليمة (ترجمة)' },
  arabic: { ru: 'Арабский', ar: 'العربية' },
  translation: { ru: 'Перевод', ar: 'الترجمة' },
  who: { ru: 'Кто говорит', ar: 'المتكلّم' },
  addRow: { ru: 'Добавить строку', ar: 'أضف سطرًا' },
  paste: { ru: 'Вставить списком', ar: 'الصق قائمة' },
  pasteAdd: { ru: 'Добавить из списка', ar: 'أضف من القائمة' },
  pasteWords: { ru: 'Одна строка = одно слово: арабский = перевод', ar: 'كلّ سطر كلمة: العربية = الترجمة' },
  pasteDialogue: { ru: 'Одна строка = одна реплика: Имя: арабский = перевод', ar: 'كلّ سطر جملة: الاسم: العربية = الترجمة' },
  pasteTasks: { ru: 'Одна строка = одно задание', ar: 'كلّ سطر مهمّة' },
  question: { ru: 'Вопрос', ar: 'السؤال' },
  addQuestion: { ru: 'Добавить вопрос', ar: 'أضف سؤالًا' },
  options: { ru: 'Варианты ответа (отметьте правильный)', ar: 'الإجابات (حدّد الصحيحة)' },
  addOption: { ru: 'Добавить вариант', ar: 'أضف إجابة' },
  right: { ru: 'Правильный', ar: 'صحيحة' },
  tasks: { ru: 'Задания', ar: 'المهامّ' },
  link: { ru: 'Ссылка (необязательно): видео, документ, Google Диск…', ar: 'رابط (اختياري): فيديو، مستند، Google Drive…' },
  linkLabel: { ru: 'Текст на кнопке ссылки', ar: 'نصّ زرّ الرابط' },
  textAr: { ru: 'Текст по-арабски', ar: 'النصّ العربي' },
  textTr: { ru: 'Перевод текста', ar: 'ترجمة النصّ' },
  picture: { ru: 'Картинка', ar: 'صورة' },
  picNote: {
    ru: 'Картинка: JPG, PNG или WebP, не больше 100 КБ. Если файл больше, приложение само уменьшит его.',
    ar: 'الصورة: JPG أو PNG أو WebP حتى 100 كيلوبايت. الأكبر يصغّره التطبيق بنفسه.',
  },
  picBig: { ru: 'Не получилось уменьшить картинку до 100 КБ. Возьмите другую.', ar: 'تعذّر تصغير الصورة إلى 100 كيلوبايت. اختر صورة أخرى.' },
  orPicture: { ru: 'или картинка', ar: 'أو صورة' },
  pairsNote: { ru: 'Нужно минимум 2 пары. Справа перевод или картинка.', ar: 'زوجان على الأقلّ. في الجهة المقابلة ترجمة أو صورة.' },
  hidden: { ru: 'Пока не заполнено: ученик этот блок не увидит.', ar: 'لم يُملأ بعد: لن يراه الطلاب.' },
};
type SK = keyof typeof S;
function useS() {
  const { lang } = useI18n();
  return (k: SK) => S[k][lang];
}

// Blocks the tutor can add
export type BlockType = 'text' | 'vocab' | 'dialogue' | 'match' | 'choice' | 'video' | 'homework' | 'material';
export const BLOCKS: { id: BlockType; icon: string; ru: [string, string]; ar: [string, string] }[] = [
  { id: 'text', icon: 'page', ru: ['Текст', 'Арабский текст с переводом и картинкой'], ar: ['نصّ', 'نصّ عربي مع ترجمة وصورة'] },
  { id: 'vocab', icon: 'cards', ru: ['Слова', 'Карточки: слово, перевод, картинка'], ar: ['كلمات', 'بطاقات: كلمة وترجمة وصورة'] },
  { id: 'dialogue', icon: 'chat', ru: ['Диалог', 'Реплики с переводом и озвучкой'], ar: ['حوار', 'جمل مع ترجمة وصوت'] },
  { id: 'match', icon: 'grid', ru: ['Пары', 'Соединить слово с переводом или картинкой'], ar: ['أزواج', 'صِل الكلمة بترجمتها أو صورتها'] },
  { id: 'choice', icon: 'checkcircle', ru: ['Вопрос с вариантами', 'Выбрать правильный ответ'], ar: ['سؤال بخيارات', 'اختيار الإجابة الصحيحة'] },
  { id: 'video', icon: 'video', ru: ['Видео', 'Ссылка или файл, превью и вопросы к видео'], ar: ['فيديو', 'رابط أو ملفّ مع أسئلة'] },
  { id: 'homework', icon: 'pen', ru: ['Домашнее задание', 'Список заданий с галочками'], ar: ['واجب منزلي', 'مهامّ يُعلَّم عليها'] },
  { id: 'material', icon: 'link', ru: ['Доп. материал', 'Ссылка на видео, файл или сайт с пояснением'], ar: ['مادّة إضافية', 'رابط فيديو أو ملفّ أو موقع مع ملاحظة'] },
];
const both = (s: string): L => ({ ru: s, en: s });
/** A new block's heading: in Arabic and in Russian, whatever the interface language. */
export function newStep(t: BlockType): Step {
  const b = BLOCKS.find((x) => x.id === t)!;
  const title = { ar: '', ...both(b.ru[0]) };
  switch (t) {
    case 'text':
      return { t: 'text', title, ar: '', tr: both('') };
    case 'material':
      return { t: 'text', title, ar: '', tr: both(''), link: '', linkLabel: '' };
    case 'vocab':
      return { t: 'vocab', title: { ar: 'مُفْرَدات', ...both(title.ru!) }, items: [{ ar: '', tr: both('') }] };
    case 'dialogue':
      return { t: 'dialogue', title: { ar: 'حِوار', ...both(title.ru!) }, lines: [{ s: '', ar: '', tr: both('') }] };
    case 'match':
      return { t: 'match', title: { ar: 'صِلْ', ...both('Соедините пары') }, pairs: [{ ar: '', bt: both('') }, { ar: '', bt: both('') }] };
    case 'choice':
      return { t: 'choice', title: { ar: 'اِخْتَرِ الْجَوابَ الصَّحيحَ', ...both('Выберите правильный ответ') }, items: [{ q: '', opts: [{ ar: '' }, { ar: '' }], a: 0 }] };
    case 'video':
      return { t: 'vblock', title: { ar: 'فيديو', ...both(title.ru!) }, vid: '' };
    case 'homework':
      return { t: 'homework', title: { ar: 'الواجِب', ...both(title.ru!) }, items: [both('')] };
  }
}
const blockOf = (st: Step): BlockType => (st.t === 'text' ? (st.link !== undefined ? 'material' : 'text') : st.t === 'vblock' ? 'video' : (st.t as BlockType));

// ---------------------------------------------------------------------------------------------
// Levels, kept here while the tutor works; each change is saved a moment later
interface St {
  levels: CLevel[] | null;
  status: '' | 'saving' | 'saved' | 'err';
}
let st: St = { levels: null, status: '' };
let me: Profile | null = null;
const subs = new Set<() => void>();
const setSt = (x: Partial<St>) => {
  st = { ...st, ...x };
  subs.forEach((l) => l());
};
const useSt = () =>
  useSyncExternalStore(
    (l) => (subs.add(l), () => subs.delete(l)),
    () => st,
  );
const timers = new Map<string, ReturnType<typeof setTimeout>>();
async function saveNow(id: string) {
  clearTimeout(timers.get(id));
  timers.delete(id);
  const lv = st.levels?.find((l) => l.id === id);
  if (!lv) return;
  setSt({ status: 'saving' });
  try {
    if (isBoss(me) && lv.ownerUid === me?.uid) lv.common = true; // one tutor: every student sees what is added
    await (await backend()).saveLevel(lv);
    refreshCustom();
    setSt({ status: timers.size ? 'saving' : 'saved' });
  } catch {
    setSt({ status: 'err' });
  }
}
const flush = () => Promise.all([...timers.keys()].map(saveNow));
function edit(id: string, f: (lv: CLevel) => void) {
  if (!st.levels) return;
  setSt({
    levels: st.levels.map((l) => {
      if (l.id !== id) return l;
      const c = structuredClone(l);
      f(c);
      return c;
    }),
    status: 'saving',
  });
  clearTimeout(timers.get(id));
  timers.set(
    id,
    setTimeout(() => saveNow(id), 900),
  );
}
async function loadLevels(u: Profile) {
  me = u;
  try {
    // a tutor edits only own levels; the admin sees and edits all
    setSt({ levels: (await (await backend()).listLevels(u)).filter((l) => canEdit(u, l)) });
  } catch {
    setSt({ levels: [], status: 'err' });
  }
}
window.addEventListener('beforeunload', () => void flush());
const move = <T,>(a: T[], i: number, d: number) => {
  const j = i + d;
  if (j < 0 || j >= a.length) return;
  [a[i], a[j]] = [a[j], a[i]];
};
const canEdit = (u: Profile, lv: CLevel) => u.role === 'admin' || lv.ownerUid === u.uid;

// ---------------------------------------------------------------------------------------------
export function Studio({ parts }: { parts: string[] }) {
  const s = useS();
  const { t } = useI18n();
  const { ready, user } = useAccount();
  const { levels } = useSt();
  useEffect(() => {
    if (user && user.role !== 'student') loadLevels(user);
  }, [user?.uid, user?.role]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => void flush(), [parts.join('/')]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!ready) return <Shell>{null}</Shell>;
  if (!user || user.role === 'student')
    return (
      <Shell>
        <Crumbs items={[[t('home'), '/'], [s('studio')]]} />
        <h1 className="display page-title">{s('studio')}</h1>
        <Panel>
          <p>{s('onlyTutors')}</p>
          {!user && (
            <button className="btn" onClick={() => (sessionStorage.setItem('afterAuth', '/studio'), go('/account'))}>
              {s('toAccount')}
            </button>
          )}
        </Panel>
      </Shell>
    );
  if (parts[0] === 'core') return user.role === 'admin' ? <Core parts={parts.slice(1)} /> : <LevelList user={user} levels={levels ?? []} />;
  if (!levels) return <Shell>{<div className="loading" />}</Shell>;
  if (parts[0] === 'add') {
    const bn = Number((parts[1] ?? '').slice(1)) || 1;
    return <AddLevel user={user} book={bn} lv={levels.find((l) => baseOf(l) === bn && l.ownerUid === user.uid)} />;
  }
  const [lid, ukey, lkey] = parts;
  const lv = lid ? levels.find((l) => l.id === lid) : undefined;
  if (lid && !lv) return <LevelList user={user} levels={levels} />;
  if (lv && ukey && lkey) {
    const u = lv.units.find((x) => x.key === ukey);
    const l = u?.lessons.find((x) => x.key === lkey);
    if (u && l) return <LessonEditor lv={lv} u={u} l={l} ro={!canEdit(user, lv)} />;
  }
  if (lv && baseOf(lv)) return <AddLevel user={user} book={baseOf(lv)} lv={lv} />;
  if (lv) return <LevelEditor lv={lv} ro={!canEdit(user, lv)} />;
  return <LevelList user={user} levels={levels} />;
}

function SaveState() {
  const s = useS();
  const { status } = useSt();
  if (!status) return null;
  return (
    <span className={`save-state ${status}`}>
      {status === 'saved' && <Icon name="check" />}
      {s(status === 'saving' ? 'saving' : status === 'saved' ? 'saved' : 'saveErr')}
    </span>
  );
}

/** One block of the tutor area: an icon, a title and what is inside (owner 2027-01-01). */
function Block({ icon, title, children }: { icon: string; title: string; children: ReactNode }) {
  return (
    <Panel className="cab-block">
      <h2 className="cab-h">
        <span className="cab-ico">
          <Icon name={icon} />
        </span>
        {title}
      </h2>
      {children}
    </Panel>
  );
}
function LevelRow({ title, sub, onClick }: { title: string; sub: string; onClick: () => void }) {
  return (
    <div className="pf-item">
      <button className="pf-row" onClick={onClick}>
        <Icon name="pen" />
        <span className="pf-t">
          <b>{title}</b>
          <small dir="auto">{sub}</small>
        </span>
        <span className="pf-go" aria-hidden="true" />
      </button>
    </div>
  );
}

function LevelList({ user, levels }: { user: Profile; levels: CLevel[] }) {
  const s = useS();
  const a = useA();
  const { t, lang } = useI18n();
  const idx = useLoad(loadStatic, []);
  const [busy, setBusy] = useState(false);
  const admin = user.role === 'admin';
  const create = async () => {
    setBusy(true);
    try {
      const lv: CLevel = { id: '', ownerUid: user.uid, ownerName: user.name, title: a('cabMine'), sub: '', published: false, common: isBoss(user), order: Date.now(), units: [] };
      const id = await (await backend()).saveLevel(lv);
      setSt({ levels: [...(st.levels ?? []), { ...lv, id }] });
      refreshCustom();
      go(`/studio/${id}`);
    } catch {
      setSt({ status: 'err' });
    } finally {
      setBusy(false);
    }
  };
  const main = (idx?.books ?? []).filter((b) => idx!.units.some((u) => u.book === b.n && u.ready));
  const own = levels.filter((l) => !baseOf(l)).sort((x, y) => x.order - y.order);
  const others = levels.filter((l) => baseOf(l) && l.ownerUid !== user.uid && l.units.some((u) => u.lessons.length)); // the admin sees what tutors added
  const by = (l: CLevel) => (l.ownerUid !== user.uid ? `${s('author')}: ${l.ownerName}` : '');
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [a('account'), '/account'], [a('studio')]]} />
      <h1 className="display page-title">{a('studio')}</h1>
      <div className="cab">
        <Block icon="users" title={a('tcTitle')}>
          <TutorCode />
        </Block>
        <Block icon="pen" title={a('cabLessons')}>
          <div className="pf-list">
            {main.map((b) => (
              <LevelRow key={b.n} title={`${t('book')} ${b.n}`} sub={a(admin ? 'cabMainAll' : 'cabMainAdd')} onClick={() => go(admin ? `/studio/core/b${b.n}` : `/studio/add/b${b.n}`)} />
            ))}
            {others.map((l) => (
              <LevelRow key={l.id} title={`${t('book')} ${baseOf(l)}: ${a('cabAdded')}`} sub={by(l)} onClick={() => go(`/studio/${l.id}`)} />
            ))}
            {own.map((l) => (
              <LevelRow
                key={l.id}
                title={l.title || a('cabMine')}
                sub={[by(l), s(l.published ? 'publishedOn' : 'draft'), count(l.units.length, 'unit', lang)].filter(Boolean).join(', ')}
                onClick={() => go(`/studio/${l.id}`)}
              />
            ))}
          </div>
          <button className="btn cab-new" onClick={create} disabled={busy}>
            + {a('cabNew')}
          </button>
        </Block>
        <Block icon="send" title={a('pfContacts')}>
          <MyContacts p={user} />
        </Block>
      </div>
    </Shell>
  );
}

/** A main level for a tutor: its lessons are only shown, own lessons are added, edited and deleted. */
function AddLevel({ user, book, lv }: { user: Profile; book: number; lv?: CLevel }) {
  const a = useA();
  const { t, tx, lang } = useI18n();
  const idx = useLoad(loadIndex, []);
  const [open, setOpen] = useState(() => sessionStorage.getItem('studio.unit') ?? '');
  const [sure, setSure] = useState('');
  const [busy, setBusy] = useState(false);
  if (!idx) return <Shell>{<div className="loading" />}</Shell>;
  const units = idx.units.filter((u) => u.book === book && u.ready && !u.draft);
  const flip = (id: string) => (sessionStorage.setItem('studio.unit', open === id ? '' : id), setOpen(open === id ? '' : id));
  const add = async (unit: string) => {
    if (busy) return;
    setBusy(true);
    try {
      let id = lv?.id ?? '';
      if (!id) {
        const nl: CLevel = { id: '', ownerUid: user.uid, ownerName: user.name, title: `${t('book')} ${book}`, sub: `+b${book}`, published: true, common: isBoss(user), order: Date.now(), units: [] };
        id = await (await backend()).saveLevel(nl);
        setSt({ levels: [...(st.levels ?? []), { ...nl, id }] });
      }
      const key = newKey();
      edit(id, (x) => {
        let u = x.units.find((y) => y.key === unit);
        if (!u) x.units.push((u = { key: unit, ar: '', title: '', lessons: [] }));
        const n = Math.max(u.next ?? ADD_FROM, ...u.lessons.map((l) => (l.n ?? 0) + 1));
        u.next = n + 1;
        u.lessons.push({ key, n, ar: '', title: a('cabMyLesson'), kind: 'vocab', steps: [] });
      });
      go(`/studio/${id}/${unit}/${key}`);
    } catch {
      setSt({ status: 'err' });
    } finally {
      setBusy(false);
    }
  };
  return (
    <Shell>
      <Crumbs items={[[a('studio'), '/studio'], [`${t('book')} ${book}`]]} />
      <div className="studio-head">
        <h1 className="display page-title">
          {t('book')} {book}
        </h1>
        <SaveState />
      </div>
      <p className="muted">{a('cabAddHint')}</p>
      <div className="pf-list">
        {units.map((u) => {
          const own = lv?.units.find((x) => x.key === u.id)?.lessons ?? [];
          const on = open === u.id;
          return (
            <div key={u.id} className="pf-item">
              <button className="pf-row" aria-expanded={on} onClick={() => flip(u.id)}>
                <span className="pf-t">
                  <b>
                    {t('unit')} {u.n}
                  </b>
                  <small dir="auto">
                    {tx(u.title)}
                    {own.length > 0 && ` · ${a('cabOwnN')}: ${own.length}`}
                  </small>
                </span>
                <span className="pf-go" aria-hidden="true" />
              </button>
              {on && (
                <div className="cab-lessons">
                  {u.lessons
                    .filter((l) => l.n < ADD_FROM)
                    .map((l) => (
                      <div key={l.n} className="cab-l">
                        <span>
                          {l.n}. {tx(l.title) || KIND[l.kind][lang]}
                        </span>
                        <small className="muted">{a('cabMain')}</small>
                      </div>
                    ))}
                  {own.map((l) => (
                    <div key={l.key} className="cab-l own">
                      <span dir="auto">
                        {lessonNo(l.n ?? ADD_FROM, u.lessons)}. {l.title || a('cabMyLesson')}
                        {l.steps.length === 0 && <small className="muted"> · {a('cabEmpty')}</small>}
                      </span>
                      <span className="btn-row">
                        <button className="btn small ghost" onClick={() => go(`/studio/${lv!.id}/${u.id}/${l.key}`)}>
                          {a('cabEdit')}
                        </button>
                        {sure === l.key ? (
                          <button
                            className="btn small danger"
                            autoFocus
                            onBlur={() => setSure('')}
                            onClick={() =>
                              edit(lv!.id, (x) => {
                                const y = x.units.find((z) => z.key === u.id)!;
                                y.lessons = y.lessons.filter((z) => z.key !== l.key);
                              })
                            }
                          >
                            {a('cabSure')}
                          </button>
                        ) : (
                          <button className="btn small ghost danger" onClick={() => setSure(l.key)}>
                            {a('cabDel')}
                          </button>
                        )}
                      </span>
                    </div>
                  ))}
                  <button className="btn small" disabled={busy || own.length >= 45} onClick={() => void add(u.id)}>
                    + {a('cabAdd')}
                  </button>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </Shell>
  );
}

export function Fld({ label, value, onChange, ar, area, ro, placeholder }: { label: string; value: string; onChange: (v: string) => void; ar?: boolean; area?: boolean; ro?: boolean; placeholder?: string }) {
  const props = {
    value,
    readOnly: ro,
    placeholder,
    dir: ar ? 'rtl' : 'auto',
    lang: ar ? 'ar' : undefined,
    className: ar ? 'ar-input' : '',
    onChange: (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => onChange(e.target.value),
  };
  return (
    <label className="fld">
      <span>{label}</span>
      {area ? <textarea rows={ar ? 4 : 3} {...props} /> : <input {...props} />}
    </label>
  );
}

export function RowTools({ i, n, onMove, onDel, ro }: { i: number; n: number; onMove: (d: number) => void; onDel: () => void; ro?: boolean }) {
  const s = useS();
  const [sure, setSure] = useState(false);
  if (ro) return null;
  return (
    <span className="row-tools">
      <button className="icon-btn" disabled={i === 0} onClick={() => onMove(-1)} title={s('up')} aria-label={s('up')}>
        <span className="rot-up">
          <Icon name="arrow" />
        </span>
      </button>
      <button className="icon-btn" disabled={i === n - 1} onClick={() => onMove(1)} title={s('down')} aria-label={s('down')}>
        <span className="rot-down">
          <Icon name="arrow" />
        </span>
      </button>
      {sure ? (
        <button className="btn small danger" onClick={onDel} onBlur={() => setSure(false)} autoFocus>
          {s('sure')}
        </button>
      ) : (
        <button className="icon-btn" onClick={() => setSure(true)} title={s('del')} aria-label={s('del')}>
          <Icon name="trash" />
        </button>
      )}
    </span>
  );
}

function LevelEditor({ lv, ro }: { lv: CLevel; ro: boolean }) {
  const s = useS();
  const { t, lang } = useI18n();
  const [sure, setSure] = useState(false);
  const e = (f: (x: CLevel) => void) => !ro && edit(lv.id, f);
  const remove = async () => {
    await (await backend()).deleteLevel(lv.id);
    setSt({ levels: (st.levels ?? []).filter((l) => l.id !== lv.id) });
    refreshCustom();
    go('/studio', true);
  };
  return (
    <Shell>
      <Crumbs items={[[s('studio'), '/studio'], [lv.title]]} />
      <div className="studio-head">
        <h1 className="display page-title">{lv.title || s('newLevel')}</h1>
        <SaveState />
      </div>
      {ro && <p className="form-ok">{s('readOnly')}</p>}
      <Panel className="stack">
        <Fld label={s('levelTitle')} value={lv.title} ro={ro} onChange={(v) => e((x) => void (x.title = v))} />
        <Fld label={s('levelSub')} value={lv.sub} ro={ro} onChange={(v) => e((x) => void (x.sub = v))} />
        <label className="chk">
          <input type="checkbox" checked={lv.published} disabled={ro} onChange={(ev) => e((x) => void (x.published = ev.target.checked))} />
          <span>
            {s('published')}
            {!lv.published && <small className="muted"> · {s('draftHint')}</small>}
          </span>
        </label>
      </Panel>

      {lv.units.map((u, k) => (
        <Panel key={u.key} className="stack studio-unit">
          <div className="studio-row">
            <Eyebrow>
              {s('unit')} {k + 1}
            </Eyebrow>
            <RowTools i={k} n={lv.units.length} ro={ro} onMove={(d) => e((x) => move(x.units, k, d))} onDel={() => e((x) => void x.units.splice(k, 1))} />
          </div>
          <Fld label={s('titleTr')} value={u.title} ro={ro} onChange={(v) => e((x) => void (x.units[k].title = v))} />
          <Fld label={s('titleAr')} value={u.ar} ar ro={ro} onChange={(v) => e((x) => void (x.units[k].ar = v))} />
          <ol className="studio-lessons">
            {u.lessons.map((l, j) => (
              <li key={l.key} className="studio-lesson">
                <button className="studio-lesson-go" onClick={() => go(`/studio/${lv.id}/${u.key}/${l.key}`)}>
                  <span className="sl-n">{j + 1}</span>
                  <span className="sl-t">
                    <strong>{l.title || `${s('lesson')} ${j + 1}`}</strong>
                    <small className="muted">
                      {KIND[l.kind][lang]} · {l.steps.length} {s('blocks')}
                    </small>
                  </span>
                  <Icon name="pen" />
                </button>
                <RowTools i={j} n={u.lessons.length} ro={ro} onMove={(d) => e((x) => move(x.units[k].lessons, j, d))} onDel={() => e((x) => void x.units[k].lessons.splice(j, 1))} />
              </li>
            ))}
          </ol>
          {!ro && (
            <button
              className="btn ghost"
              onClick={() => {
                const key = newKey();
                e((x) => void x.units[k].lessons.push({ key, ar: '', title: `${s('lesson')} ${u.lessons.length + 1}`, kind: 'vocab', steps: [] }));
                go(`/studio/${lv.id}/${u.key}/${key}`);
              }}
            >
              + {s('addLesson')}
            </button>
          )}
        </Panel>
      ))}
      {!ro && (
        <button className="btn block" onClick={() => e((x) => void x.units.push({ key: newKey(), ar: '', title: `${s('unit')} ${x.units.length + 1}`, lessons: [] }))}>
          + {s('addUnit')}
        </button>
      )}
      {!ro && (
        <div className="studio-danger">
          {sure ? (
            <button className="btn danger" onClick={remove}>
              {s('sure')}
            </button>
          ) : (
            <button className="btn text" onClick={() => setSure(true)}>
              <Icon name="trash" /> {s('del')}: {lv.title}
            </button>
          )}
        </div>
      )}
      <p className="muted small">
        {t('home')} → {s('studio')}
      </p>
    </Shell>
  );
}

function LessonEditor({ lv, u, l, ro }: { lv: CLevel; u: CUnit; l: CLesson; ro: boolean }) {
  const s = useS();
  const { lang } = useI18n();
  const [picking, setPicking] = useState(false);
  const uk = lv.units.indexOf(u);
  const lk = u.lessons.indexOf(l);
  const [sure, setSure] = useState(false);
  const remove = () => {
    const key = l.key;
    go(baseOf(lv) ? `/studio/add/b${baseOf(lv)}` : `/studio/${lv.id}`);
    edit(lv.id, (x) => void (x.units[uk].lessons = x.units[uk].lessons.filter((y) => y.key !== key)));
  };
  const e = (f: (x: CLesson) => void) => !ro && edit(lv.id, (x) => f(x.units[uk].lessons[lk]));
  const preview = async () => {
    await flush();
    const shown = shownLessons(u);
    const at = shown.findIndex((x) => x.key === l.key);
    const n = l.n ?? at + 1;
    if (at >= 0) go(`/lesson/${unitId(lv, u)}/${n}`);
  };
  const add = (t: BlockType) => {
    e((x) => void x.steps.push(newStep(t)));
    setPicking(false);
    setTimeout(() => document.querySelector('.studio-block:last-of-type')?.scrollIntoView({ behavior: 'smooth', block: 'start' }), 60);
  };
  return (
    <Shell>
      <Crumbs
        items={[
          [s('studio'), '/studio'],
          [lv.title, `/studio/${lv.id}`],
          [baseOf(lv) ? `${s('unit')} ${Number(u.key.replace(/^b\d+[ux]/, ''))} · ${s('lesson')} ${lessonNo(l.n ?? ADD_FROM)}` : `${s('unit')} ${uk + 1} · ${s('lesson')} ${lk + 1}`],
        ]}
      />
      <div className="studio-head">
        <h1 className="display page-title">{l.title || `${s('lesson')} ${lk + 1}`}</h1>
        <SaveState />
      </div>
      <div className="panel stack lesson-group">
      <Panel className="stack">
        <Fld label={s('titleTr')} value={l.title} ro={ro} onChange={(v) => e((x) => void (x.title = v))} />
        <Fld label={s('titleAr')} value={l.ar} ar ro={ro} onChange={(v) => e((x) => void (x.ar = v))} />
        <label className="fld">
          <span>{s('kind')}</span>
          <select value={l.kind} disabled={ro} onChange={(ev) => e((x) => void (x.kind = ev.target.value as LessonKind))}>
            {Object.keys(KIND).map((k) => (
              <option key={k} value={k}>
                {KIND[k][lang]}
              </option>
            ))}
          </select>
        </label>
      </Panel>
      {l.steps.length === 0 && <p className="muted">{s('emptyLesson')}</p>}
      {l.steps.map((step, i) => (
        <BlockEditor
          key={i + ':' + l.steps.length}
          step={step}
          i={i}
          n={l.steps.length}
          ro={ro}
          onChange={(f) => e((x) => f(x.steps[i]))}
          onMove={(d) => e((x) => move(x.steps, i, d))}
          onDel={() => e((x) => void x.steps.splice(i, 1))}
        />
      ))}
      {!ro &&
        (picking ? (
          <Panel className="stack">
            <Eyebrow>{s('whichBlock')}</Eyebrow>
            <div className="block-grid">
              {BLOCKS.map((b) => (
                <button key={b.id} className="block-tile" onClick={() => add(b.id)}>
                  <Icon name={b.icon} />
                  <strong>{b[lang][0]}</strong>
                  <small className="muted">{b[lang][1]}</small>
                </button>
              ))}
            </div>
          </Panel>
        ) : (
          <button className="btn block" onClick={() => setPicking(true)}>
            + {s('addBlock')}
          </button>
        ))}
      </div>
      <LessonFilesPanel unit={unitId(lv, u)} n={l.n ?? shownLessons(u).findIndex((x) => x.key === l.key) + 1} />
      <button className="btn ghost block" onClick={preview} disabled={l.steps.length === 0}>
        <Icon name="eye" /> {s('preview')}
      </button>
      {!ro && (
        <div className="studio-danger">
          {sure ? (
            <button className="btn danger" onBlur={() => setSure(false)} autoFocus onClick={remove}>
              {s('delLessonSure')}
            </button>
          ) : (
            <button className="btn ghost danger" onClick={() => setSure(true)}>
              <Icon name="trash" /> {s('delLesson')}
            </button>
          )}
        </div>
      )}
    </Shell>
  );
}

// ---------------------------------------------------------------------------------------------
// One block: its form
type Ed = (f: (st: Step) => void) => void;
function BlockEditor({ step, i, n, ro, onChange, onMove, onDel }: { step: Step; i: number; n: number; ro: boolean; onChange: Ed; onMove: (d: number) => void; onDel: () => void }) {
  const s = useS();
  const { lang } = useI18n();
  const bt = blockOf(step);
  const b = BLOCKS.find((x) => x.id === bt);
  const [open, setOpen] = useState(true);
  return (
    <Panel className="stack studio-block">
      <div className="studio-row">
        <button className="block-head" onClick={() => setOpen(!open)} aria-expanded={open}>
          <span className="block-ico">
            <Icon name={b?.icon ?? 'page'} />
          </span>
          <strong>
            {i + 1}. {b ? b[lang][0] : step.t}
          </strong>
        </button>
        <RowTools i={i} n={n} ro={ro} onMove={onMove} onDel={onDel} />
      </div>
      {open && (
        <fieldset className="stack block-body" disabled={ro}>
          <Fld label={s('taskTr')} value={step.title.ru ?? ''} onChange={(v) => onChange((x) => void (x.title = { ...x.title, ...both(v) }))} />
          <Fld label={s('taskAr')} value={step.title.ar ?? ''} ar onChange={(v) => onChange((x) => void (x.title = { ...x.title, ar: v }))} />
          {step.t === 'text' && <TextForm step={step} onChange={onChange} material={bt === 'material'} />}
          {step.t === 'vocab' && <VocabForm step={step} onChange={onChange} />}
          {step.t === 'dialogue' && <DialogueForm step={step} onChange={onChange} />}
          {step.t === 'match' && <MatchForm step={step} onChange={onChange} />}
          {step.t === 'choice' && <ChoiceForm step={step} onChange={onChange} />}
          {step.t === 'homework' && <HomeworkForm step={step} onChange={onChange} />}
          {step.t === 'vblock' && <VideoBlockForm vid={step.vid} onVid={(id) => onChange((x) => void ((x as Extract<Step, { t: 'vblock' }>).vid = id))} />}
        </fieldset>
      )}
      {!ro && open && <BlockHiddenNote step={step} />}
    </Panel>
  );
}
function BlockHiddenNote({ step }: { step: Step }) {
  const s = useS();
  const [ok, setOk] = useState(true);
  useEffect(() => {
    import('../custom').then((m) => setOk(!!m.cleanStep(step)));
  }, [step]);
  return ok ? null : <p className="muted small">{s('hidden')}</p>;
}

type F<T extends Step['t']> = { step: Extract<Step, { t: T }>; onChange: Ed };
const isAr = (x: string) => /[\u0600-\u06FF]/.test(x);
/** "كتاب = книга" (or with a tab / dash): Arabic and translation, in either order. */
function splitLine(line: string): [string, string] {
  const m = line.split(/\s*(?:=|\t|\s[—–-]\s)\s*/);
  let a = (m[0] ?? '').trim();
  let b = m.slice(1).join(' ').trim();
  if (!isAr(a) && isAr(b)) [a, b] = [b, a];
  return [a, b];
}
const lines = (x: string) =>
  x
    .split('\n')
    .map((l) => l.trim())
    .filter(Boolean);

function PasteBox({ hint, onAdd }: { hint: string; onAdd: (text: string) => void }) {
  const s = useS();
  const [open, setOpen] = useState(false);
  const [v, setV] = useState('');
  if (!open)
    return (
      <button type="button" className="btn text small" onClick={() => setOpen(true)}>
        <Icon name="copy" /> {s('paste')}
      </button>
    );
  return (
    <div className="paste-box">
      <small className="muted">{hint}</small>
      <textarea rows={5} value={v} dir="auto" onChange={(e) => setV(e.target.value)} placeholder={'كِتاب = книга\nقَلَم = ручка'} />
      <button
        type="button"
        className="btn small"
        onClick={() => {
          onAdd(v);
          setV('');
          setOpen(false);
        }}
      >
        {s('pasteAdd')}
      </button>
    </div>
  );
}

function TextForm({ step, onChange, material }: F<'text'> & { material: boolean }) {
  const s = useS();
  return (
    <>
      <Fld label={s('textAr')} area ar value={step.ar ?? ''} onChange={(v) => onChange((x) => void ((x as typeof step).ar = v))} />
      <Fld label={s('textTr')} area value={step.tr?.ru ?? ''} onChange={(v) => onChange((x) => void ((x as typeof step).tr = both(v)))} />
      <ImagePick img={step.img} onChange={(img) => onChange((x) => void ((x as typeof step).img = img))} />
      {(material || step.link !== undefined) && (
        <>
          <Fld label={s('link')} value={step.link ?? ''} placeholder="https://" onChange={(v) => onChange((x) => void ((x as typeof step).link = v.trim()))} />
          <Fld label={s('linkLabel')} value={step.linkLabel ?? ''} onChange={(v) => onChange((x) => void ((x as typeof step).linkLabel = v))} />
        </>
      )}
    </>
  );
}

function VocabForm({ step, onChange }: F<'vocab'>) {
  const s = useS();
  const ed = (f: (x: typeof step) => void) => onChange((x) => f(x as typeof step));
  return (
    <div className="rows">
      {step.items.map((w, k) => (
        <div key={k} className="row-card">
          <div className="row-fields">
            <input className="ar-input" dir="rtl" lang="ar" placeholder={s('arabic')} value={w.ar} onChange={(e) => ed((x) => void (x.items[k].ar = e.target.value))} />
            <input dir="auto" placeholder={s('translation')} value={w.tr?.ru ?? ''} onChange={(e) => ed((x) => void (x.items[k].tr = both(e.target.value)))} />
          </div>
          <ImagePick small img={w.img} onChange={(img) => ed((x) => void (x.items[k].img = img))} />
          <button type="button" className="icon-btn" onClick={() => ed((x) => void x.items.splice(k, 1))} aria-label={s('del')}>
            <Icon name="close" />
          </button>
        </div>
      ))}
      <div className="btn-row">
        <button type="button" className="btn ghost small" onClick={() => ed((x) => void x.items.push({ ar: '', tr: both('') }))}>
          + {s('addRow')}
        </button>
        <PasteBox
          hint={s('pasteWords')}
          onAdd={(v) =>
            ed((x) => {
              x.items = x.items.filter((w) => w.ar.trim());
              for (const l of lines(v)) {
                const [a, b] = splitLine(l);
                x.items.push({ ar: a, tr: both(b) });
              }
            })
          }
        />
      </div>
      <PicNote />
    </div>
  );
}

function DialogueForm({ step, onChange }: F<'dialogue'>) {
  const s = useS();
  const ed = (f: (x: typeof step) => void) => onChange((x) => f(x as typeof step));
  return (
    <div className="rows">
      <ImagePick img={step.img} onChange={(img) => ed((x) => void (x.img = img))} />
      {step.lines.map((l, k) => (
        <div key={k} className="row-card">
          <div className="row-fields">
            <input className="ar-input who-input" dir="auto" placeholder={s('who')} value={l.s} onChange={(e) => ed((x) => void (x.lines[k].s = e.target.value))} />
            <input className="ar-input" dir="rtl" lang="ar" placeholder={s('arabic')} value={l.ar} onChange={(e) => ed((x) => void (x.lines[k].ar = e.target.value))} />
            <input dir="auto" placeholder={s('translation')} value={l.tr?.ru ?? ''} onChange={(e) => ed((x) => void (x.lines[k].tr = both(e.target.value)))} />
          </div>
          <button type="button" className="icon-btn" onClick={() => ed((x) => void x.lines.splice(k, 1))} aria-label={s('del')}>
            <Icon name="close" />
          </button>
        </div>
      ))}
      <div className="btn-row">
        <button
          type="button"
          className="btn ghost small"
          onClick={() =>
            ed((x) => {
              const prev = x.lines.map((y) => y.s).filter(Boolean);
              const names = [...new Set(prev)];
              const last = prev[prev.length - 1];
              x.lines.push({ s: names.length === 2 ? names.find((y) => y !== last)! : '', ar: '', tr: both('') });
            })
          }
        >
          + {s('addRow')}
        </button>
        <PasteBox
          hint={s('pasteDialogue')}
          onAdd={(v) =>
            ed((x) => {
              x.lines = x.lines.filter((y) => y.ar.trim());
              for (const l of lines(v)) {
                const m = /^([^:：]{1,30})[:：]\s*(.*)$/.exec(l);
                const [a, b] = splitLine(m ? m[2] : l);
                x.lines.push({ s: m ? m[1].trim() : '', ar: a, tr: both(b) });
              }
            })
          }
        />
      </div>
    </div>
  );
}

function MatchForm({ step, onChange }: F<'match'>) {
  const s = useS();
  const ed = (f: (x: typeof step) => void) => onChange((x) => f(x as typeof step));
  return (
    <div className="rows">
      <small className="muted">{s('pairsNote')}</small>
      {step.pairs.map((p, k) => (
        <div key={k} className="row-card">
          <div className="row-fields">
            <input className="ar-input" dir="rtl" lang="ar" placeholder={s('arabic')} value={p.ar} onChange={(e) => ed((x) => void (x.pairs[k].ar = e.target.value))} />
            <input dir="auto" placeholder={s('translation')} value={p.bt?.ru ?? ''} onChange={(e) => ed((x) => void (x.pairs[k].bt = both(e.target.value)))} />
          </div>
          <ImagePick small label={s('orPicture')} img={p.img} onChange={(img) => ed((x) => void (x.pairs[k].img = img))} />
          <button type="button" className="icon-btn" onClick={() => ed((x) => void x.pairs.splice(k, 1))} aria-label={s('del')}>
            <Icon name="close" />
          </button>
        </div>
      ))}
      <div className="btn-row">
        <button type="button" className="btn ghost small" onClick={() => ed((x) => void x.pairs.push({ ar: '', bt: both('') }))}>
          + {s('addRow')}
        </button>
        <PasteBox
          hint={s('pasteWords')}
          onAdd={(v) =>
            ed((x) => {
              x.pairs = x.pairs.filter((y) => y.ar.trim());
              for (const l of lines(v)) {
                const [a, b] = splitLine(l);
                x.pairs.push({ ar: a, bt: both(b) });
              }
            })
          }
        />
      </div>
      <PicNote />
    </div>
  );
}

function ChoiceForm({ step, onChange }: F<'choice'>) {
  const s = useS();
  const ed = (f: (x: typeof step) => void) => onChange((x) => f(x as typeof step));
  return (
    <div className="rows">
      {step.items.map((q, k) => (
        <div key={k} className="q-card stack">
          <div className="studio-row">
            <Eyebrow>
              {s('question')} {k + 1}
            </Eyebrow>
            <button type="button" className="icon-btn" onClick={() => ed((x) => void x.items.splice(k, 1))} aria-label={s('del')}>
              <Icon name="close" />
            </button>
          </div>
          <input className="ar-input" dir="rtl" lang="ar" placeholder={s('question')} value={q.q ?? ''} onChange={(e) => ed((x) => void (x.items[k].q = e.target.value))} />
          <ImagePick small img={q.img} onChange={(img) => ed((x) => void (x.items[k].img = img))} />
          <small className="muted">{s('options')}</small>
          {q.opts.map((o, j) => (
            <div key={j} className="opt-row">
              <label className={`opt-right ${q.a === j ? 'on' : ''}`} title={s('right')}>
                <input type="radio" name={`q${k}-${step.items.length}`} checked={q.a === j} onChange={() => ed((x) => void (x.items[k].a = j))} />
                <Icon name={q.a === j ? 'checkcircle' : 'circle'} />
              </label>
              <input className="ar-input" dir="rtl" lang="ar" value={o.ar ?? ''} onChange={(e) => ed((x) => void (x.items[k].opts[j].ar = e.target.value))} />
              <button
                type="button"
                className="icon-btn"
                onClick={() =>
                  ed((x) => {
                    x.items[k].opts.splice(j, 1);
                    if (x.items[k].a >= j && x.items[k].a > 0) x.items[k].a--;
                  })
                }
                aria-label={s('del')}
              >
                <Icon name="close" />
              </button>
            </div>
          ))}
          <button type="button" className="btn text small" onClick={() => ed((x) => void x.items[k].opts.push({ ar: '' }))}>
            + {s('addOption')}
          </button>
        </div>
      ))}
      <button type="button" className="btn ghost small" onClick={() => ed((x) => void x.items.push({ q: '', opts: [{ ar: '' }, { ar: '' }], a: 0 }))}>
        + {s('addQuestion')}
      </button>
    </div>
  );
}

function HomeworkForm({ step, onChange }: F<'homework'>) {
  const s = useS();
  const ed = (f: (x: typeof step) => void) => onChange((x) => f(x as typeof step));
  return (
    <div className="rows">
      {step.items.map((it, k) => (
        <div key={k} className="row-card">
          <div className="row-fields">
            <input dir="auto" placeholder={`${s('tasks')} ${k + 1}`} value={it.ru ?? ''} onChange={(e) => ed((x) => void (x.items[k] = both(e.target.value)))} />
          </div>
          <button type="button" className="icon-btn" onClick={() => ed((x) => void x.items.splice(k, 1))} aria-label={s('del')}>
            <Icon name="close" />
          </button>
        </div>
      ))}
      <div className="btn-row">
        <button type="button" className="btn ghost small" onClick={() => ed((x) => void x.items.push(both('')))}>
          + {s('addRow')}
        </button>
        <PasteBox
          hint={s('pasteTasks')}
          onAdd={(v) =>
            ed((x) => {
              x.items = [...x.items.filter((y) => y.ru?.trim()), ...lines(v).map(both)];
            })
          }
        />
      </div>
    </div>
  );
}

// ---------------------------------------------------------------------------------------------
// Pictures: made smaller in the browser (WebP, at most 100 KB), then stored in the database.
const MAX = 100 * 1024;
const bytes = (dataUrl: string) => Math.ceil(((dataUrl.length - dataUrl.indexOf(',') - 1) * 3) / 4);
async function shrink(file: File): Promise<string | null> {
  const url = URL.createObjectURL(file);
  try {
    const img = new Image();
    img.src = url;
    await img.decode();
    for (const side of [960, 800, 640, 480, 360]) {
      const k = Math.min(1, side / Math.max(img.naturalWidth, img.naturalHeight));
      const c = document.createElement('canvas');
      c.width = Math.round(img.naturalWidth * k);
      c.height = Math.round(img.naturalHeight * k);
      c.getContext('2d')!.drawImage(img, 0, 0, c.width, c.height);
      for (const q of [0.85, 0.7, 0.55, 0.4]) {
        let d = c.toDataURL('image/webp', q);
        if (!d.startsWith('data:image/webp')) d = c.toDataURL('image/jpeg', q); // Safari without WebP encoding
        if (bytes(d) <= MAX) return d;
      }
    }
    return null;
  } catch {
    return null;
  } finally {
    URL.revokeObjectURL(url);
  }
}

function PicNote() {
  const s = useS();
  return <small className="muted pic-note">{s('picNote')}</small>;
}

export function ImagePick({ img, onChange, small, label, unit = '' }: { img?: string; onChange: (img: string | undefined) => void; small?: boolean; label?: string; unit?: string }) {
  const s = useS();
  const input = useRef<HTMLInputElement>(null);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState('');
  const pick = async (f?: File) => {
    if (!f) return;
    setErr('');
    setBusy(true);
    const d = await shrink(f);
    if (!d) {
      setErr(s('picBig'));
      setBusy(false);
      return;
    }
    try {
      onChange(await (await backend()).saveImage(d));
    } catch {
      setErr(s('saveErr'));
    }
    setBusy(false);
  };
  return (
    <div className={`img-pick ${small ? 'small' : ''}`}>
      {img ? (
        <span className="img-thumb">
          <Pic unit={unit} img={img} />
          <button type="button" className="icon-btn" onClick={() => onChange(undefined)} aria-label={s('del')}>
            <Icon name="close" />
          </button>
        </span>
      ) : (
        <button type="button" className={`btn ghost ${small ? 'small' : ''}`} disabled={busy} onClick={() => input.current?.click()}>
          {busy ? <span className="spin" /> : <Icon name="page" />} {small ? label || s('picture') : s('picture')}
        </button>
      )}
      <input ref={input} type="file" accept="image/*" hidden onChange={(e) => (pick(e.target.files?.[0]), (e.target.value = ''))} />
      {!small && !img && <PicNote />}
      {err && <small className="form-err">{err}</small>}
    </div>
  );
}

/** Under a lesson's blocks in both editors: videos attached to the lesson, then "Extra materials"
 *  (PDF and Word files students open in the lesson). */
export function LessonFilesPanel({ unit, n }: { unit: string; n: number }) {
  const { lang } = useI18n();
  return (
    <div className="lesson-extra">
    <LessonVideos unit={unit} lesson={n} />
    <Panel className="stack">
      <Eyebrow>{filesTitle(lang)}</Eyebrow>
      {n > 0 ? (
        <Files unit={unit} lesson={n} manage />
      ) : (
        <p className="muted small">{lang === 'ru' ? 'Сначала добавьте в урок хотя бы один блок.' : 'أضف إلى الدرس قسمًا واحدًا على الأقلّ أوّلًا.'}</p>
      )}
    </Panel>
    </div>
  );
}

/** The «Видео» block's form (owner 2026-12-24): the same editor as «Видео к урокам», kept in
 *  videos/{id}; the block only holds the id. Also used for the admin's ready-made lessons. */
export function VideoBlockForm({ vid, onVid }: { vid: string; onVid: (id: string) => void }) {
  const a = useA();
  const { user } = useAccount();
  const v = useVideo(vid);
  const [edit, setEdit] = useState(!vid);
  if (!user) return null;
  if (vid && v === undefined) return <div className="loading small" />;
  if (edit || !vid || !v)
    return (
      <div className="stack">
        {!vid && <p className="muted small">{a('vBlockHint')}</p>}
        <VideoEditor user={user} v={vid && v ? v : null} onDone={() => setEdit(false)} onSaved={onVid} />
      </div>
    );
  return (
    <div className="vid-card vid-card-in">
      <span className="vid-thumb">
        {v.thumb ? <img src={v.thumb} alt="" /> : null}
        <Icon name="video" />
      </span>
      <span className="vid-t">
        <b>{v.title}</b>
        <span className="muted small">{a('vQn').replace('{n}', String(v.questions.length))}</span>
        <button className="btn small ghost" style={{ alignSelf: 'flex-start' }} onClick={() => setEdit(true)}>
          <Icon name="pen" /> {a('vEdit')}
        </button>
      </span>
    </div>
  );
}
