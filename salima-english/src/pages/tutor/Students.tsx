import { useState } from 'react';
import { backend, newId, type Kind, type Plan, type Student } from '../../backend';
import { useI18n } from '../../i18n';
import { money, planPrice } from './Dashboard';
import { useStore } from './useStore';

export default function Students() {
  const { t, lang } = useI18n();
  const [students, reload] = useStore(() => backend.listStudents(), [] as Student[]);
  const [name, setName] = useState('');
  const [kind, setKind] = useState<Kind>('adults');
  const [plan, setPlan] = useState<Plan>('one');

  const add = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim()) return;
    await backend.saveStudent({ id: newId(), name: name.trim(), kind, plan, access: false, paid: false });
    setName('');
    reload();
  };
  const update = async (s: Student, patch: Partial<Student>) => {
    await backend.saveStudent({ ...s, ...patch });
    reload();
  };
  const planLabel = (p: Plan) => t('students.plan.' + p);

  return (
    <>
      <h1>{t('tutor.nav.students')}</h1>
      <form className="card plain form" onSubmit={add}>
        <h3>{t('students.add')}</h3>
        <div className="fields">
          <label>{t('students.name')}<input value={name} onChange={(e) => setName(e.target.value)} required /></label>
          <label>{t('students.kind')}
            <select value={kind} onChange={(e) => setKind(e.target.value as Kind)}>
              <option value="kids">{t('nav.kids')}</option>
              <option value="adults">{t('nav.adults')}</option>
            </select>
          </label>
          <label>{t('students.plan')}
            <select value={plan} onChange={(e) => setPlan(e.target.value as Plan)}>
              <option value="one">{planLabel('one')}</option>
              <option value="group">{planLabel('group')}</option>
              <option value="self">{planLabel('self')}</option>
            </select>
          </label>
          <button className="btn" type="submit">{t('students.add')}</button>
        </div>
      </form>

      <div className="list">
        {students.map((s) => (
          <div className="card row" key={s.id}>
            <div className="who-block">
              <strong>{s.name}</strong>
              <span className="meta">{s.kind === 'kids' ? t('nav.kids') : t('nav.adults')} · {planLabel(s.plan)}</span>
              {s.kind === 'kids' ? <span className="meta">{t('students.parent')}</span> : null}
            </div>
            <div className="chips">
              <span className={'pill ' + (s.paid ? 'ok' : 'warn')}>
                {s.paid ? t('students.paid') : `${t('students.pending')} · ${money(planPrice(s.plan), lang)}`}
              </span>
              <span className={'pill ' + (s.access ? 'ok' : 'off')}>{s.access ? t('students.access.on') : t('students.access.off')}</span>
            </div>
            <div className="actions">
              {!s.paid ? <button className="btn small gold" onClick={() => update(s, { paid: true, access: true })}>{t('students.confirm')}</button> : null}
              <button className="btn small ghost" onClick={() => update(s, { access: !s.access })}>
                {s.access ? t('students.access.off') : t('students.access.on')}
              </button>
              <button className="btn small ghost danger" onClick={async () => { await backend.deleteStudent(s.id); reload(); }}>{t('students.delete')}</button>
            </div>
          </div>
        ))}
      </div>
    </>
  );
}
