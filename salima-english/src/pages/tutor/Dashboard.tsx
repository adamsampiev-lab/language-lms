import { Link } from 'react-router-dom';
import { APP } from '../../config';
import { backend } from '../../backend';
import { useI18n } from '../../i18n';
import { useStore } from './useStore';

export const money = (n: number, lang: string) => new Intl.NumberFormat(lang === 'ru' ? 'ru-RU' : 'en-GB').format(n) + (lang === 'ru' ? ' ₽' : ' RUB');
export const planPrice = (p: 'one' | 'group' | 'self') => (p === 'one' ? APP.prices.oneOnOneHour : p === 'group' ? APP.prices.groupHour : APP.prices.selfStudySubscription);

export default function Dashboard() {
  const { t, lang } = useI18n();
  const [students] = useStore(() => backend.listStudents(), []);
  const [live] = useStore(() => backend.listLive(), []);
  const [subs] = useStore(() => backend.listSubmissions(), []);
  const today = new Date().toISOString().slice(0, 10);
  const upcoming = live.filter((l) => l.date >= today).sort((a, b) => (a.date + a.time).localeCompare(b.date + b.time));
  const next = upcoming[0];
  const pending = students.filter((s) => !s.paid).length;
  const confirmed = students.filter((s) => s.paid).reduce((sum, s) => sum + planPrice(s.plan), 0);
  const stats: [string, string | number][] = [
    [t('tutor.stat.students'), students.length],
    [t('tutor.stat.active'), students.filter((s) => s.access).length],
    [t('tutor.stat.pending'), pending],
    [t('tutor.stat.upcoming'), upcoming.length],
    [t('tutor.stat.homework'), subs.filter((x) => x.status === 'sent').length],
  ];
  return (
    <>
      <h1>{t('tutor.title')}</h1>
      <div className="stats">
        {stats.map(([label, value]) => (
          <div className="stat" key={label}><div className="n">{value}</div><div>{label}</div></div>
        ))}
      </div>
      <div className="card plain next">
        <h3>{t('tutor.next')}</h3>
        {next ? (
          <>
            <p><strong>{next.date} · {next.time}</strong> — {next.who}</p>
            <p>{next.lessonTitle}</p>
            <Link className="btn" to={`/tutor/live/${next.id}`}>{t('live.start')}</Link>
          </>
        ) : (
          <p>{t('tutor.none')}</p>
        )}
      </div>
      <div className="card plain next">
        <h3>{t('tutor.income')}</h3>
        <div className="amount">{money(confirmed, lang)}</div>
      </div>
    </>
  );
}
