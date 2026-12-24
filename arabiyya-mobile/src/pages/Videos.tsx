// Tutor area › «Видео к урокам» (owner 2026-12-23): add a video to any lesson by link (YouTube, VK
// Видео, Rutube, Google Drive, Vimeo, file link) or by uploading a file; a thumbnail (automatic for
// links where possible, a frame of the file, or an own picture); questions; who sees it.
import { useEffect, useMemo, useRef, useState } from 'react';
import { backend, useAccount, type LessonVideo, type Profile } from '../backend';
import { useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { go } from '../router';
import { loadIndex, useLoad } from '../content';
import { Icon } from '../components/ui';
import { Crumbs, Panel, Shell } from '../components/shell';
import { forgetVideo, imageToThumb, parseLink, PROVIDER_NAME, refreshVideos, shrinkCanvas } from '../video';

const DEMO = import.meta.env.VITE_DEMO === '1';
/** videos placed as a lesson block keep unit 'block', lesson 0 (the lesson finds them by id) */
export const BLOCK = 'block';
const MAX_MB = DEMO ? 60 : 500;

export function Videos({ user }: { user: Profile }) {
  const a = useA();
  const { t } = useI18n();
  const [list, setList] = useState<LessonVideo[] | null>(null);
  const [edit, setEdit] = useState<LessonVideo | 'new' | null>(sessionStorage.getItem('yusr.vnew') ? 'new' : null);
  const load = () =>
    backend()
      .then((b) => b.myVideos())
      .then(setList, () => setList([]));
  useEffect(() => {
    sessionStorage.removeItem('yusr.vnew');
    load();
  }, []);
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('studio'), '/studio'], [a('vStudio')]]} />
      <h1 className="display page-title">{a('vStudio')}</h1>
      {edit ? (
        <VideoEditor user={user} v={edit === 'new' ? null : edit} onDone={() => (setEdit(null), load())} />
      ) : (
        <button className="btn block" onClick={() => setEdit('new')}>
          <Icon name="plus" /> {a('vAdd')}
        </button>
      )}
      {!edit && (
        <div className="vid-list">
          {list === null ? (
            <div className="loading" />
          ) : list.length === 0 ? (
            <p className="muted">{a('vNone')}</p>
          ) : (
            list.map((v) => <VideoCard key={v.id} v={v} onClick={() => setEdit(v)} />)
          )}
        </div>
      )}
    </Shell>
  );
}

function lessonLabel(a: ReturnType<typeof useA>, unit: string, lesson: number) {
  if (unit === BLOCK) return a('vInBlock');
  const m = /^b(\d+)u(\d+)$/.exec(unit);
  return m ? `${a('calUnit')} ${Number(m[2])} · ${a('calLessonN')} ${lesson}` : `${unit} · ${lesson}`;
}

function VideoCard({ v, onClick }: { v: LessonVideo; onClick: () => void }) {
  const a = useA();
  const p = parseLink(v.url);
  return (
    <Panel className="vid-card" onClick={onClick}>
      <span className="vid-thumb">
        {v.thumb ? <img src={v.thumb} alt="" loading="lazy" onError={(e) => (e.currentTarget.style.display = 'none')} /> : null}
        <Icon name="video" />
      </span>
      <span className="vid-t">
        <b>{v.title}</b>
        <span className="muted small">{lessonLabel(a, v.unit, v.lesson)}</span>
        <span className="muted small">
          {v.kind === 'file' ? a('vFile') : PROVIDER_NAME[p.provider]} · {a('vQn').replace('{n}', String(v.questions.length))} · {v.all ? a('vWhoAll') : a('vWhoMine')}
        </span>
        {v.unit !== BLOCK && <button
          className="link-btn"
          onClick={(e) => {
            e.stopPropagation();
            go(`/lesson/${v.unit}/${v.lesson}`);
          }}
        >
          {a('vOpen')} →
        </button>}
      </span>
    </Panel>
  );
}

export function VideoEditor({ user, v, onDone, onSaved }: { user: Profile; v: LessonVideo | null; onDone: () => void; onSaved?: (id: string) => void }) {
  const place = !!onSaved; // a «Видео» block of a lesson: no lesson picker, the admin's are for everyone
  const a = useA();
  const { lang } = useI18n();
  const index = useLoad(loadIndex, []);
  const units = useMemo(() => (index?.units ?? []).filter((u) => u.ready || u.lessons.length), [index]);
  const [unit, setUnit] = useState(place ? BLOCK : v?.unit ?? 'b1u01');
  const [lesson, setLesson] = useState(place ? 0 : v?.lesson ?? 1);
  const [title, setTitle] = useState(v?.title ?? '');
  const [kind, setKind] = useState<'link' | 'file'>(v?.kind ?? 'link');
  const [url, setUrl] = useState(v?.kind === 'link' ? v.url : '');
  const [file, setFile] = useState<File | null>(null);
  const [fileUrl, setFileUrl] = useState('');
  const [thumb, setThumb] = useState(v?.thumb ?? '');
  const [ownThumb, setOwnThumb] = useState(!!v?.thumb?.startsWith('data:'));
  const [qs, setQs] = useState<string[]>(v?.questions.length ? v.questions : ['']);
  const [all, setAll] = useState(v?.all ?? (place && user.role === 'admin'));
  const [busy, setBusy] = useState(false);
  const [pct, setPct] = useState(-1);
  const [err, setErr] = useState('');
  const [autoBad, setAutoBad] = useState(false);
  const frame = useRef<HTMLVideoElement>(null);
  const [pos, setPos] = useState(0);
  const p = parseLink(url);
  const u = units.find((x) => x.id === unit);

  // the automatic picture of a link, unless the tutor chose an own one
  useEffect(() => {
    if (kind === 'link' && !ownThumb) {
      setThumb(p.thumb);
      setAutoBad(false);
    }
  }, [url, kind, ownThumb]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => () => void (fileUrl && URL.revokeObjectURL(fileUrl)), [fileUrl]);

  const pickFile = (f: File | undefined) => {
    setErr('');
    if (!f) return;
    if (f.size > MAX_MB * 1048576) return setErr(`${a('vTooBig')} (${a('vMax').replace('{n}', String(MAX_MB))})`);
    setFile(f);
    setFileUrl(URL.createObjectURL(f));
    if (!title) setTitle(f.name.replace(/\.\w+$/, '').slice(0, 120));
    setOwnThumb(false);
    setThumb('');
  };
  const takeFrame = () => {
    const el = frame.current;
    if (!el || !el.videoWidth) return;
    setThumb(shrinkCanvas(el, el.videoWidth, el.videoHeight));
    setOwnThumb(false);
  };
  const ownPicture = async (f: File | undefined) => {
    if (!f) return;
    setThumb(await imageToThumb(f));
    setOwnThumb(true);
  };

  const save = async () => {
    setErr('');
    const questions = qs.map((q) => q.trim()).filter(Boolean).slice(0, 20);
    if (!title.trim()) return setErr(a('vTitle') + '?');
    if (kind === 'link' && (!url.trim() || !/^https?:\/\//.test(url.trim()))) return setErr(a('vErrLink'));
    if (kind === 'file' && !file && !(v?.kind === 'file')) return setErr(a('vPickFile'));
    setBusy(true);
    try {
      const b = await backend();
      let src = { url: v?.kind === 'file' && kind === 'file' ? v.url : url.trim(), path: v?.kind === 'file' && kind === 'file' ? v.path : '' };
      if (kind === 'file' && file) {
        setPct(0);
        src = await b.uploadVideo(file, setPct).catch((e) => {
          throw Object.assign(new Error('upload'), { cause: e });
        });
        if (v?.path && v.path !== src.path) await b.deleteVideoFile(v.path).catch(() => {});
      }
      if (kind === 'link' && v?.path) await b.deleteVideoFile(v.path).catch(() => {});
      const id = await b.saveVideo({
        ...(v ? { id: v.id } : {}),
        tutorUid: v?.tutorUid ?? user.uid,
        tutorName: v?.tutorName ?? user.name,
        unit,
        lesson,
        title: title.trim().slice(0, 200),
        kind,
        url: src.url,
        path: src.path,
        thumb: thumb.length < 180000 ? thumb : '',
        questions: questions.map((q) => q.slice(0, 500)),
        all: user.role === 'admin' ? all : false,
      });
      refreshVideos(unit, lesson);
      if (v && (v.unit !== unit || v.lesson !== lesson)) refreshVideos(v.unit, v.lesson);
      forgetVideo(id);
      onSaved?.(id);
      onDone();
    } catch (e) {
      setErr((e as Error).message === 'upload' ? a('vErrUpload') : a('errUnknown'));
    } finally {
      setBusy(false);
      setPct(-1);
    }
  };

  return (
    <Panel className="cal-edit vid-edit reveal">
      {!place && <h3 className="display">{v ? a('vEdit') : a('vAdd')}</h3>}
      {!place && <div className="cal-row">
        <label className="fld">
          <span>{a('vWhere')}</span>
          <select value={unit} onChange={(e) => (setUnit(e.target.value), setLesson(1))}>
            {units.map((x) => (
              <option key={x.id} value={x.id}>
                {a('calUnit')} {x.n} · {x.title[lang === 'ar' ? 'ar' : lang] || x.title.en}
              </option>
            ))}
          </select>
        </label>
        <label className="fld" style={{ maxWidth: 110 }}>
          <span>{a('calLessonN')}</span>
          <select value={lesson} onChange={(e) => setLesson(Number(e.target.value))}>
            {(u?.lessons ?? []).map((l) => (
              <option key={l.n} value={l.n}>
                {l.n}
              </option>
            ))}
          </select>
        </label>
      </div>}
      <label className="fld">
        <span>{a('vTitle')}</span>
        <input value={title} maxLength={200} onChange={(e) => setTitle(e.target.value)} />
      </label>
      <div className="fld">
        <span>{a('vSource')}</span>
        <div className="pills">
          <button type="button" className={kind === 'link' ? 'on' : ''} onClick={() => (setKind('link'), setOwnThumb(false))}>
            {a('vLink')}
          </button>
          <button type="button" className={kind === 'file' ? 'on' : ''} onClick={() => (setKind('file'), setOwnThumb(false), setThumb(v?.kind === 'file' ? v.thumb : ''))}>
            {a('vFile')}
          </button>
        </div>
      </div>
      {kind === 'link' ? (
        <label className="fld">
          <span>{a('vLinkHint')}</span>
          <input type="url" dir="ltr" value={url} placeholder="https://…" onChange={(e) => setUrl(e.target.value)} />
          {url.trim() && <span className={`vid-prov ${p.provider === 'other' ? 'warn' : ''}`}>{PROVIDER_NAME[p.provider]}</span>}
        </label>
      ) : (
        <label className="fld">
          <span>
            {a('vPickFile')} ({a('vMax').replace('{n}', String(MAX_MB))})
          </span>
          <input type="file" accept="video/*" onChange={(e) => pickFile(e.target.files?.[0])} />
          {!file && v?.kind === 'file' && <span className="muted small">✓ {v.title}</span>}
        </label>
      )}

      <div className="fld">
        <span>{a('vThumb')}</span>
        <div className="vid-thumb-edit">
          <span className="vid-thumb big">
            {thumb ? <img src={thumb} alt="" onError={() => kind === 'link' && !ownThumb && setAutoBad(true)} /> : null}
            <Icon name="video" />
          </span>
          <div className="vid-thumb-tools">
            {kind === 'link' && !ownThumb && url.trim() && <span className="muted small">{p.thumb && !autoBad ? `✓ ${a('vThumbAuto')}` : a('vThumbNone')}</span>}
            {kind === 'file' && fileUrl && (
              <>
                <video ref={frame} src={fileUrl} muted playsInline preload="auto" className="vid-frame" onLoadedMetadata={(e) => (e.currentTarget.currentTime = Math.min(1, e.currentTarget.duration / 3))} onSeeked={() => !ownThumb && takeFrame()} />
                <input
                  type="range"
                  min={0}
                  max={1000}
                  value={pos}
                  onChange={(e) => {
                    const k = Number(e.target.value);
                    setPos(k);
                    const el = frame.current;
                    if (el?.duration) el.currentTime = (el.duration * k) / 1000;
                    setOwnThumb(false);
                  }}
                  aria-label={a('vThumbFrame')}
                />
                <span className="muted small">↔ {a('vThumbFrame')}</span>
              </>
            )}
            <label className="btn ghost small">
              <Icon name="image" /> {a('vThumbImg')}
              <input type="file" accept="image/*" hidden onChange={(e) => ownPicture(e.target.files?.[0])} />
            </label>
            {ownThumb && kind === 'link' && (
              <button className="btn text small" onClick={() => setOwnThumb(false)}>
                {a('vThumbAuto')}
              </button>
            )}
          </div>
        </div>
      </div>

      <div className="fld">
        <span>{a('vQuestions')}</span>
        <small className="muted">{a('vQHint')}</small>
        {qs.map((q, i) => (
          <div className="vid-q" key={i}>
            <b>{i + 1}.</b>
            <input value={q} maxLength={500} onChange={(e) => setQs(qs.map((x, k) => (k === i ? e.target.value : x)))} />
            <button className="icon-btn" aria-label="×" onClick={() => setQs(qs.length > 1 ? qs.filter((_, k) => k !== i) : [''])}>
              <Icon name="close" />
            </button>
          </div>
        ))}
        {qs.length < 20 && (
          <button className="btn text small" style={{ alignSelf: 'flex-start' }} onClick={() => setQs([...qs, ''])}>
            + {a('vQAdd')}
          </button>
        )}
      </div>

      {user.role === 'admin' && (
        <div className="fld">
          <span>{a('vWho')}</span>
          <div className="pills">
            <button type="button" className={!all ? 'on' : ''} onClick={() => setAll(false)}>
              {a('vWhoMine')}
            </button>
            <button type="button" className={all ? 'on' : ''} onClick={() => setAll(true)}>
              {a('vWhoAll')}
            </button>
          </div>
        </div>
      )}

      {pct >= 0 && (
        <div className="vid-up">
          <span className="vb-bar">
            <i style={{ width: `${pct}%` }} />
          </span>
          <span>
            {a('vUploading')} {pct}%
          </span>
        </div>
      )}
      {err && <p className="form-err">{err}</p>}
      <div className="step-btns">
        <button className="btn ghost" onClick={onDone} disabled={busy}>
          {a('cancel')}
        </button>
        <button className="btn" onClick={save} disabled={busy}>
          {a('vSave')}
        </button>
      </div>
      {v && (
        <button
          className="btn text small danger"
          disabled={busy}
          onClick={async () => {
            await (await backend()).deleteVideo(v);
            refreshVideos(v.unit, v.lesson);
            forgetVideo(v.id);
            onSaved?.('');
            onDone();
          }}
        >
          {a('vDelete')}
        </button>
      )}
    </Panel>
  );
}

// a link on the Studio start page
export function VideosLink() {
  const a = useA();
  const { user } = useAccount();
  if (!user || user.role === 'student') return null;
  return (
    <Panel className="feature" onClick={() => go('/studio/videos')}>
      <span className="feature-icon">
        <Icon name="video" />
      </span>
      <span className="feature-t">
        <span className="feature-title">{a('vStudio')}</span>
        <span className="muted">{a('vStudioText')}</span>
      </span>
      <span className="accent flip">
        <Icon name="arrow" />
      </span>
    </Panel>
  );
}
