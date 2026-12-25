// Extra materials of a lesson: PDF and Word files that tutors upload (from the lesson itself or the
// tutor area). Students open them; the page is in the lesson only when it has files, or for staff.
import { useEffect, useRef, useState, useSyncExternalStore } from 'react';
import { backend, useAccount, type LessonFile } from '../backend';
import { useI18n } from '../i18n';
import type { Lang } from '../types';
import { Icon } from './ui';

const T: Record<string, Record<Lang, string>> = {
  title: { ar: 'مواد إضافية', en: 'Extra materials', ru: 'Дополнительные материалы' },
  intro: {
    ar: 'هُنا يَتْرُكُ المُعَلِّمُ مِلَفّاتٍ إِضافِيَّةً وَرَوابِطَ إِلى مَوادِّ التَّطْبيقِ وَإِلى مَوادَّ خارِجِيَّةٍ.',
    en: 'Here the tutor leaves extra files, links to materials in the app and to outside materials.',
    ru: 'Здесь репетитор оставляет дополнительные файлы, ссылки к материалам приложения и ко внешним материалам.',
  },
  empty: { ar: 'لا توجد ملفات بعد.', en: 'No files yet.', ru: 'Пока нет файлов.' },
  emptyStaff: {
    ar: 'أضف ملفات PDF أو Word لهذا الدرس: يراها الطلاب هنا.',
    en: 'Add PDF or Word files for this lesson: students see them here.',
    ru: 'Добавьте PDF или Word к этому уроку: ученики увидят их здесь.',
  },
  add: { ar: 'إضافة ملف PDF أو Word', en: 'Add a PDF or Word file', ru: 'Добавить PDF или Word' },
  open: { ar: 'فتح', en: 'Open', ru: 'Открыть' },
  del: { ar: 'حذف', en: 'Delete', ru: 'Удалить' },
  sure: { ar: 'تأكيد الحذف', en: 'Really delete', ru: 'Точно удалить' },
  big: { ar: 'الملف أكبر من 20 ميغابايت.', en: 'The file is larger than 20 MB.', ru: 'Файл больше 20 МБ.' },
  bigDemo: { ar: 'في النسخة التجريبية: حتى 2 ميغابايت.', en: 'In the demo: up to 2 MB.', ru: 'В демо: до 2 МБ.' },
  kind: { ar: 'فقط PDF أو Word.', en: 'Only PDF or Word.', ru: 'Только PDF или Word.' },
  err: { ar: 'تعذّر الرفع. حاول مرة أخرى.', en: 'Upload failed. Try again.', ru: 'Не удалось загрузить. Попробуйте ещё раз.' },
  loading: { ar: 'جارٍ الرفع', en: 'Uploading', ru: 'Загрузка' },
};

// ---- per-lesson cache, shared by the lesson page and the editors
const cache = new Map<string, LessonFile[] | null>();
const subs = new Set<() => void>();
let ver = 0;
const bump = () => ((ver += 1), subs.forEach((f) => f()));
const lkey = (unit: string, n: number) => `${unit}~${n}`;
function fetchFiles(k: string, force = false) {
  if (cache.has(k) && !force) return;
  cache.set(k, cache.get(k) ?? null);
  backend()
    .then((b) => b.listFiles(k))
    .then(
      (l) => (cache.set(k, l), bump()),
      () => (cache.set(k, []), bump()),
    );
}
export function useLessonFiles(unit: string, n: number): LessonFile[] | null {
  const k = lkey(unit, n);
  useSyncExternalStore(
    (f) => (subs.add(f), () => subs.delete(f)),
    () => ver,
  );
  useEffect(() => fetchFiles(k), [k]);
  const { user } = useAccount();
  const l = cache.get(k) ?? null;
  // the admin's files are for everyone; a tutor's only for that tutor and their students (owner, 2026-12-24)
  return l && l.filter((f) => user?.role === 'admin' || f.common || f.by === (user?.role === 'tutor' ? user.uid : user?.tutorUid));
}

const isDoc = (name: string, type: string) => /\.(pdf|docx?|odt|rtf)$/i.test(name) || /pdf|word|officedocument/.test(type);
const kb = (n: number) => (n > 1048576 ? `${(n / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(n / 1024))} KB`);

function b64(file: File): Promise<string> {
  return new Promise((ok, no) => {
    const r = new FileReader();
    r.onload = () => ok(String(r.result).split(',')[1] ?? '');
    r.onerror = () => no(r.error);
    r.readAsDataURL(file);
  });
}

async function openFile(f: LessonFile) {
  const data = await (await backend()).fileData(f);
  const bin = atob(data);
  const u8 = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
  const url = URL.createObjectURL(new Blob([u8], { type: f.type || 'application/octet-stream' }));
  const pdf = /pdf/.test(f.type) || /\.pdf$/i.test(f.name);
  const a = document.createElement('a');
  a.href = url;
  if (pdf) a.target = '_blank';
  else a.download = f.name;
  a.rel = 'noopener';
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 60000);
}

/** The list of a lesson's files; staff also add and delete them. */
export function Files({ unit, lesson, manage }: { unit: string; lesson: number; manage?: boolean }) {
  const { lang } = useI18n();
  const t = (k: string) => T[k][lang];
  const { user } = useAccount();
  const staff = !!user && user.role !== 'student';
  const can = manage ?? staff;
  const files = useLessonFiles(unit, lesson);
  const input = useRef<HTMLInputElement>(null);
  const [busy, setBusy] = useState('');
  const [err, setErr] = useState('');
  const [sure, setSure] = useState('');
  const [opening, setOpening] = useState('');
  const k = lkey(unit, lesson);
  const demo = import.meta.env.VITE_DEMO === '1';

  const upload = async (list: FileList | null) => {
    setErr('');
    for (const file of Array.from(list ?? [])) {
      if (!isDoc(file.name, file.type)) return setErr(t('kind'));
      if (file.size > (demo ? 2 : 20) * 1048576) return setErr(t(demo ? 'bigDemo' : 'big'));
      try {
        setBusy(`${t('loading')} ${file.name}…`);
        const data = await b64(file);
        await (await backend()).uploadFile(k, file.name, file.type, data, (d, a) => setBusy(`${t('loading')} ${file.name}… ${Math.round((d / a) * 100)}%`), user?.role === 'admin');
      } catch {
        setErr(t('err'));
      }
    }
    setBusy('');
    if (input.current) input.current.value = '';
    fetchFiles(k, true);
  };
  const del = async (f: LessonFile) => {
    await (await backend()).deleteFile(f).catch(() => setErr(t('err')));
    setSure('');
    fetchFiles(k, true);
  };

  return (
    <div className="files stack">
      <p className="muted">{t('intro')}</p>
      {files === null ? (
        <div className="file-skel" aria-busy="true" />
      ) : files.length === 0 ? (
        <p className="muted">{can ? t('emptyStaff') : t('empty')}</p>
      ) : (
        <ul className="file-list">
          {files.map((f) => {
            const pdf = /pdf/.test(f.type) || /\.pdf$/i.test(f.name);
            return (
              <li key={f.id} className="file-row">
                <button
                  className="file-open"
                  onClick={async () => {
                    setOpening(f.id);
                    await openFile(f).catch(() => setErr(t('err')));
                    setOpening('');
                  }}
                >
                  <span className={`file-ico ${pdf ? 'pdf' : 'doc'}`}>{pdf ? 'PDF' : 'DOC'}</span>
                  <span className="file-t">
                    <strong>{f.name}</strong>
                    <small className="muted">{kb(f.size)}</small>
                  </span>
                  {opening === f.id ? <span className="loading small" /> : <Icon name="arrow" />}
                </button>
                {can && (user?.role === 'admin' || f.by === user?.uid) &&
                  (sure === f.id ? (
                    <button className="btn small danger" onClick={() => del(f)} onBlur={() => setSure('')} autoFocus>
                      {t('sure')}
                    </button>
                  ) : (
                    <button className="icon-btn" onClick={() => setSure(f.id)} aria-label={t('del')} title={t('del')}>
                      <Icon name="trash" />
                    </button>
                  ))}
              </li>
            );
          })}
        </ul>
      )}
      {can && (
        <>
          <input ref={input} type="file" hidden multiple accept=".pdf,.doc,.docx,.odt,.rtf,application/pdf,application/msword,application/vnd.openxmlformats-officedocument.wordprocessingml.document" onChange={(e) => upload(e.target.files)} />
          <button className="btn ghost block" disabled={!!busy} onClick={() => input.current?.click()}>
            <Icon name="folder" /> {busy || t('add')}
          </button>
        </>
      )}
      {err && <p className="form-err">{err}</p>}
    </div>
  );
}

export const filesTitle = (lang: Lang) => T.title[lang];
