import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { backend, newCode, newId, type LiveClass } from '../../backend';
import { APP, sectionById } from '../../config';
import { loadIndex } from '../../content';
import { useI18n } from '../../i18n';
import { money } from './Dashboard';
import { useStore } from './useStore';

interface Option { value: string; label: string }

export default function LiveClasses() {
  const { t, tx, lang } = useI18n();
  const [live, reload] = useStore(() => backend.listLive(), [] as LiveClass[]);
  const [options, setOptions] = useState<Option[]>([]);
  const tomorrow = new Date(Date.now() + 86400000).toISOString().slice(0, 10);
  const [date, setDate] = useState(tomorrow);
  const [time, setTime] = useState('17:00');
  const [kind, setKind] = useState<'one' | 'group'>('one');
  const [who, setWho] = useState('');
  const [lesson, setLesson] = useState('');
  const [link, setLink] = useState('');

  useEffect(() => {
    loadIndex().then((idx) => {
      const opts: Option[] = [];
      for (const u of idx.units) {
        const sec = sectionById(u.section);
        for (const c of u.classes) {
          opts.push({ value: `${u.section}/${u.level}/${u.unit}/${c.n}`, label: `${sec ? tx(sec.title) : u.section} ${u.level.toUpperCase()} · ${u.unit}.${c.n} ${tx(c.title)}` });
        }
      }
      setOptions(opts);
      setLesson((l) => l || opts[0]?.value || '');
    });
  }, [tx]);

  const add = async (e: React.FormEvent) => {
    e.preventDefault();
    const opt = options.find((o) => o.value === lesson);
    await backend.saveLive({ id: newId(), date, time, kind, who: who.trim() || '—', lesson, lessonTitle: opt?.label ?? '', link: link.trim(), code: newCode() });
    setWho('');
    setLink('');
    reload();
  };

  const sorted = [...live].sort((a, b) => (a.date + a.time).localeCompare(b.date + b.time));
  return (
    <>
      <h1>{t('tutor.nav.live')}</h1>
      <form className="card plain form" onSubmit={add}>
        <h3>{t('live.add')}</h3>
        <div className="fields">
          <label>{t('live.date')}<input type="date" value={date} onChange={(e) => setDate(e.target.value)} required /></label>
          <label>{t('live.time')}<input type="time" value={time} onChange={(e) => setTime(e.target.value)} required /></label>
          <label>{t('live.kind')}
            <select value={kind} onChange={(e) => setKind(e.target.value as 'one' | 'group')}>
              <option value="one">{t('live.one')}</option>
              <option value="group">{t('live.group')}</option>
            </select>
          </label>
          <label>{t('live.who')}<input value={who} onChange={(e) => setWho(e.target.value)} /></label>
          <label className="wide">{t('live.lesson')}
            <select value={lesson} onChange={(e) => setLesson(e.target.value)}>
              {options.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
            </select>
          </label>
          <label className="wide">{t('live.link')}<input type="url" placeholder="https://" value={link} onChange={(e) => setLink(e.target.value)} /></label>
          <button className="btn" type="submit">{t('live.schedule')}</button>
        </div>
      </form>

      <div className="list">
        {sorted.map((l) => (
          <div className="card row" key={l.id}>
            <div className="who-block">
              <strong>{l.date} · {l.time}</strong>
              <span>{l.who}</span>
              <span className="meta">{l.lessonTitle}</span>
            </div>
            <div className="chips">
              <span className="pill">{l.kind === 'one' ? t('live.one') : t('live.group')}</span>
              <span className="pill">{t('live.price')}: {money(l.kind === 'one' ? APP.prices.oneOnOneHour : APP.prices.groupHour, lang)}</span>
              <span className="pill code">{t('live.code')}: {l.code}</span>
            </div>
            <div className="actions">
              <Link className="btn small" to={`/tutor/live/${l.id}`}>{t('live.start')}</Link>
              {l.link ? <a className="btn small ghost" href={l.link} target="_blank" rel="noreferrer">{t('live.open')}</a> : null}
              <button className="btn small ghost danger" onClick={async () => { await backend.deleteLive(l.id); reload(); }}>{t('students.delete')}</button>
            </div>
          </div>
        ))}
      </div>
    </>
  );
}
