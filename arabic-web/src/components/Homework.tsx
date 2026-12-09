// Student side of homework: write, add photos, record a voice message, send; then see the tutor's feedback.
import { useEffect, useRef, useState } from 'react';
import { backend, newId } from '../backend';
import { blobToDataUrl, photoToDataUrl, type Submission } from '../homework';
import { useI18n } from '../i18n';
import { useMe } from '../me';
import { ArabicInput } from './ArabicInput';
import { useClassCtx } from './classContext';

export function Stars({ n }: { n: number }) {
  return <span className="stars" aria-label={`${n}/5`}>{'★'.repeat(n)}<span className="off">{'★'.repeat(5 - n)}</span></span>;
}

export function StatusPill({ s }: { s: Submission }) {
  const { t } = useI18n();
  const cls = s.status === 'reviewed' ? 'ok' : s.status === 'redo' ? 'warn' : 'off';
  return <span className={'pill ' + cls}>{t('hw.status.' + s.status)}</span>;
}

/** The teacher's instruction: gold box with its own label. */
export function TaskBlock({ task }: { task: string }) {
  const { t } = useI18n();
  return (
    <div className="task-block">
      <div className="label">{t('hw.task.from')}</div>
      <p>{task}</p>
    </div>
  );
}

/** Everything a student sent, shown read-only (also used by the tutor). */
export function SubmissionBody({ s }: { s: Submission }) {
  const { t } = useI18n();
  return (
    <div className="hw-body answer-block">
      <div className="label">{t('hw.answer')} · {s.studentName}</div>
      {s.text ? <p className="hw-text" dir="auto">{s.text}</p> : null}
      {s.photos.length ? (
        <div className="hw-photos">
          {s.photos.map((p, i) => (
            <a key={i} href={p} target="_blank" rel="noreferrer"><img src={p} alt={`${t('hw.photo')} ${i + 1}`} /></a>
          ))}
        </div>
      ) : null}
      {s.audio ? <audio controls src={s.audio} /> : null}
    </div>
  );
}

export function FeedbackView({ s }: { s: Submission }) {
  const { t } = useI18n();
  if (s.status === 'sent') return <p className="note">{t('hw.waiting')}</p>;
  return (
    <div className={'feedback ' + s.status}>
      <div className="label">{t('hw.feedback')}</div>
      <h4>{s.stars ? <Stars n={s.stars} /> : null}</h4>
      {s.comment ? <p>{s.comment}</p> : null}
      {s.status === 'redo' ? <p><strong>{t('hw.redo.note')}</strong></p> : null}
    </div>
  );
}

export function HomeworkBox({ task }: { task: string }) {
  const { t } = useI18n();
  const cls = useClassCtx();
  const [me, students, setMe] = useMe();
  const [subs, setSubs] = useState<Submission[]>([]);
  const [text, setText] = useState('');
  const [photos, setPhotos] = useState<string[]>([]);
  const [audio, setAudio] = useState<string | undefined>();
  const [rec, setRec] = useState(false);
  const [err, setErr] = useState('');
  const [sentNow, setSentNow] = useState(false);
  const recorder = useRef<MediaRecorder | null>(null);

  const load = () => backend.listSubmissions().then(setSubs);
  useEffect(() => { load(); }, []);
  const mine = subs.filter((s) => me && s.studentId === me.id && s.classId === cls?.id).sort((a, b) => b.sentAt.localeCompare(a.sentAt));

  const addPhotos = async (files: FileList | null) => {
    if (!files) return;
    setErr('');
    try {
      const out = await Promise.all([...files].slice(0, 4).map((f) => photoToDataUrl(f)));
      setPhotos((p) => [...p, ...out].slice(0, 4));
    } catch {
      setErr(t('hw.err.photo'));
    }
  };

  const toggleRec = async () => {
    setErr('');
    if (rec) { recorder.current?.stop(); return; }
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mr = new MediaRecorder(stream, { audioBitsPerSecond: 32000 });
      const chunks: Blob[] = [];
      mr.ondataavailable = (e) => chunks.push(e.data);
      mr.onstop = async () => {
        stream.getTracks().forEach((x) => x.stop());
        setRec(false);
        setAudio(await blobToDataUrl(new Blob(chunks, { type: mr.mimeType })));
      };
      recorder.current = mr;
      mr.start();
      setRec(true);
      setTimeout(() => mr.state === 'recording' && mr.stop(), 90000); // 90 s maximum
    } catch {
      setErr(t('hw.err.mic'));
    }
  };

  const send = async () => {
    if (!me || !cls) return;
    if (!text.trim() && !photos.length && !audio) { setErr(t('hw.err.empty')); return; }
    const s: Submission = {
      id: newId(), studentId: me.id, studentName: me.name, classId: cls.id, classTitle: cls.title, task,
      text: text.trim(), photos, audio, sentAt: new Date().toISOString(), status: 'sent',
    };
    try {
      await backend.saveSubmission(s);
    } catch {
      setErr(t('hw.err.full'));
      return;
    }
    setText(''); setPhotos([]); setAudio(undefined); setErr(''); setSentNow(true);
    load();
  };

  return (
    <div className="homework-box">
      <TaskBlock task={task} />

      <label className="who-pick">
        {t('hw.who')}
        <select value={me?.id ?? ''} onChange={(e) => { setMe(e.target.value); setSentNow(false); }}>
          <option value="">—</option>
          {students.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}
        </select>
      </label>

      {me ? (
        <div className="card plain hw-form">
          <h3>{t('hw.send.title')}</h3>
          <ArabicInput rows={4} placeholder={t('hw.placeholder')} value={text} onChange={setText} />
          <div className="chips">
            <label className="btn ghost small file">
              📷 {t('hw.add.photo')}
              <input type="file" accept="image/*" multiple onChange={(e) => { addPhotos(e.target.files); e.target.value = ''; }} hidden />
            </label>
            <button type="button" className={'btn small ' + (rec ? 'danger' : 'ghost')} onClick={toggleRec}>
              {rec ? `■ ${t('hw.rec.stop')}` : `🎤 ${t('hw.rec.start')}`}
            </button>
          </div>
          {photos.length ? (
            <div className="hw-photos">
              {photos.map((p, i) => (
                <div key={i} className="ph"><img src={p} alt="" /><button type="button" aria-label={t('hw.remove')} onClick={() => setPhotos(photos.filter((_, k) => k !== i))}>×</button></div>
              ))}
            </div>
          ) : null}
          {audio ? <div className="chips"><audio controls src={audio} /><button type="button" className="btn ghost small" onClick={() => setAudio(undefined)}>{t('hw.remove')}</button></div> : null}
          {err ? <p className="err">{err}</p> : null}
          <button className="btn gold" onClick={send} disabled={rec}>{t('hw.send')}</button>
          {sentNow ? <p className="win">★ {t('hw.sent')}</p> : null}
        </div>
      ) : (
        <p className="note">{t('hw.pick')}</p>
      )}

      {mine.length ? (
        <div className="hw-history">
          <h3>{t('hw.yours')}</h3>
          {mine.map((s) => (
            <div className="card plain hw-item" key={s.id}>
              <div className="chips"><strong>{new Date(s.sentAt).toLocaleString()}</strong><StatusPill s={s} /></div>
              <SubmissionBody s={s} />
              <FeedbackView s={s} />
            </div>
          ))}
        </div>
      ) : null}
    </div>
  );
}
