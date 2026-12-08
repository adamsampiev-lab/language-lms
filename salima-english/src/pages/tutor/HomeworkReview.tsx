// Tutor: see what students sent, give stars and a comment, accept or ask to redo.
import { useState } from 'react';
import { Link } from 'react-router-dom';
import { backend } from '../../backend';
import { Stars, StatusPill, SubmissionBody } from '../../components/Homework';
import { classPath, type Submission } from '../../homework';
import { useI18n } from '../../i18n';
import { useStore } from './useStore';

const QUICK = ['hw.q1', 'hw.q2', 'hw.q3', 'hw.q4'];

export default function HomeworkReview() {
  const { t } = useI18n();
  const [subs, reload] = useStore(() => backend.listSubmissions(), []);
  const [filter, setFilter] = useState<'new' | 'done' | 'all'>('new');
  const [openId, setOpenId] = useState<string>('');
  const list = subs
    .filter((s) => (filter === 'new' ? s.status === 'sent' : filter === 'done' ? s.status !== 'sent' : true))
    .sort((a, b) => b.sentAt.localeCompare(a.sentAt));
  const open = subs.find((s) => s.id === openId) ?? list[0];
  const waiting = subs.filter((s) => s.status === 'sent').length;

  return (
    <>
      <h1>{t('tutor.nav.homework')}</h1>
      <div className="chips tabs">
        {([['new', `${t('hw.f.new')} (${waiting})`], ['done', t('hw.f.done')], ['all', t('hw.f.all')]] as const).map(([k, label]) => (
          <button key={k} className={'btn small ' + (filter === k ? '' : 'ghost')} onClick={() => { setFilter(k); setOpenId(''); }}>{label}</button>
        ))}
      </div>
      {!list.length ? <p className="note">{t('hw.t.none')}</p> : (
        <div className="review-layout">
          <div className="list review-list">
            {list.map((s) => (
              <button key={s.id} className={'card plain review-row' + (open?.id === s.id ? ' on' : '')} onClick={() => setOpenId(s.id)}>
                <strong>{s.studentName}</strong>
                <span>{s.classTitle}</span>
                <span className="note">{new Date(s.sentAt).toLocaleString()}</span>
                <StatusPill s={s} />
              </button>
            ))}
          </div>
          {open ? <ReviewPanel key={open.id} s={open} onSaved={reload} /> : null}
        </div>
      )}
    </>
  );
}

function ReviewPanel({ s, onSaved }: { s: Submission; onSaved: () => void }) {
  const { t } = useI18n();
  const [stars, setStars] = useState(s.stars ?? 0);
  const [comment, setComment] = useState(s.comment ?? '');
  const [saved, setSaved] = useState(false);
  const path = classPath(s.classId);
  const save = async (status: 'reviewed' | 'redo') => {
    await backend.saveSubmission({ ...s, status, stars: stars || undefined, comment: comment.trim() || undefined, reviewedAt: new Date().toISOString() });
    setSaved(true);
    onSaved();
  };
  return (
    <div className="card plain review-panel">
      <div className="chips">
        <h3>{s.studentName}</h3>
        <StatusPill s={s} />
      </div>
      <p className="note">
        {path ? <Link to={path}>{s.classTitle}</Link> : s.classTitle} · {new Date(s.sentAt).toLocaleString()}
      </p>
      <p className="hw-task"><strong>{t('hw.task')}:</strong> {s.task}</p>
      <SubmissionBody s={s} />
      {!s.text && !s.photos.length && !s.audio ? <p className="note">—</p> : null}

      <h4>{t('hw.rate')}</h4>
      <div className="star-pick" role="group" aria-label={t('hw.rate')}>
        {[1, 2, 3, 4, 5].map((n) => (
          <button key={n} type="button" className={n <= stars ? 'on' : ''} aria-pressed={n <= stars} onClick={() => setStars(n === stars ? 0 : n)}>★</button>
        ))}
        {stars ? <Stars n={stars} /> : null}
      </div>
      <h4>{t('hw.comment')}</h4>
      <div className="chips">
        {QUICK.map((k) => (
          <button key={k} type="button" className="btn ghost small" onClick={() => setComment((c) => (c ? c + ' ' : '') + t(k))}>{t(k)}</button>
        ))}
      </div>
      <textarea rows={4} value={comment} onChange={(e) => setComment(e.target.value)} placeholder={t('hw.comment.ph')} />
      <div className="chips">
        <button className="btn gold" onClick={() => save('reviewed')}>✓ {t('hw.accept')}</button>
        <button className="btn ghost" onClick={() => save('redo')}>↻ {t('hw.askredo')}</button>
      </div>
      {saved ? <p className="win">★ {t('hw.saved')}</p> : null}
    </div>
  );
}
