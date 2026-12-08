// "My homework": everything the student sent and the tutor's feedback.
import { Link } from 'react-router-dom';
import { backend } from '../backend';
import { FeedbackView, StatusPill, SubmissionBody, TaskBlock } from '../components/Homework';
import { classPath } from '../homework';
import { useI18n } from '../i18n';
import { useMe } from '../me';
import { useStore } from './tutor/useStore';

export default function HomeworkPage() {
  const { t } = useI18n();
  const [me, students, setMe] = useMe();
  const [subs] = useStore(() => backend.listSubmissions(), []);
  const mine = subs.filter((s) => me && s.studentId === me.id).sort((a, b) => b.sentAt.localeCompare(a.sentAt));
  return (
    <div className="page">
      <h1>{t('hw.page.title')}</h1>
      <label className="who-pick">
        {t('hw.who')}
        <select value={me?.id ?? ''} onChange={(e) => setMe(e.target.value)}>
          <option value="">—</option>
          {students.map((s) => <option key={s.id} value={s.id}>{s.name}</option>)}
        </select>
      </label>
      {!me ? <p className="note">{t('hw.pick')}</p> : null}
      {me && !mine.length ? <p className="note">{t('hw.none')}</p> : null}
      <div className="list">
        {mine.map((s) => {
          const path = classPath(s.classId);
          return (
            <div className="card plain hw-item" key={s.id}>
              <div className="chips">
                <strong>{path ? <Link to={path}>{s.classTitle}</Link> : s.classTitle}</strong>
                <StatusPill s={s} />
                <span className="note">{new Date(s.sentAt).toLocaleString()}</span>
              </div>
              <TaskBlock task={s.task} />
              <SubmissionBody s={s} />
              <FeedbackView s={s} />
            </div>
          );
        })}
      </div>
    </div>
  );
}
