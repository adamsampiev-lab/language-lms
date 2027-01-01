// «Правило доступа» on the Users page: what the rule does, who it touches (name, sign-up, furthest
// lesson, what stays open), and the switch (only the admin). It changes locks only, never progress.
import { useState } from 'react';
import { accessInfo, backend, type Profile } from '../backend';
import { fmtDate, useA } from '../acc-strings';
import { useI18n } from '../i18n';
import { lessonPos, saveAppInfo, useAppInfo } from '../access';
import { PRICING } from '../config';
import { Panel } from './shell';
import { useAccessText } from './Pay';

const FREE = `${PRICING.freeUnit}/${PRICING.freeLessons}`;
const pos = (w: string) => lessonPos(w.slice(0, w.lastIndexOf('/')), Number(w.slice(w.lastIndexOf('/') + 1)));

/** "b1u03/2" → «Уровень 1 · Юнит 3 · Урок 2» */
export function useWhere() {
  const { t } = useI18n();
  return (w: string) => {
    const m = /^b(\d+)([ux])(\d+)\/(\d+)$/.exec(w);
    return m ? `${t('book')} ${m[1]} · ${t('unit')} ${Number(m[3]) + (m[2] === 'x' ? 16 : 0)} · ${t('lesson')} ${m[4]}` : w;
  };
}

export function AccessRule({ students, admin }: { students: Profile[]; admin: boolean }) {
  const a = useA();
  const { lang } = useI18n();
  const where = useWhere();
  const accText = useAccessText();
  const { rule } = useAppInfo();
  const [far, setFar] = useState<Record<string, string> | null>(null);
  const [open, setOpen] = useState(false);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState(false);
  const show = async () => {
    setOpen(!open);
    if (open || far) return;
    const b = await backend();
    const all = await Promise.all(
      students.map(async (u) => {
        const p = await b.progressOf(u.uid).catch(() => null);
        const last = Object.keys({ ...p?.steps, ...p?.done }).sort((x, y) => pos(y) - pos(x))[0];
        return [u.uid, last ?? ''];
      }),
    );
    setFar(Object.fromEntries(all));
  };
  const toggle = async () => {
    setBusy(true);
    setErr(false);
    await saveAppInfo({ rule: !rule }).catch(() => setErr(true));
    setBusy(false);
  };
  return (
    <Panel className="stack rule-box">
      <b>{a('ruleT')}</b>
      <p className="muted small">{a('ruleText')}</p>
      <p className={rule ? 'form-ok' : 'pend-box'}>{a(rule ? 'ruleOn' : 'ruleOff')}</p>
      <button className="btn small ghost" aria-expanded={open} onClick={show}>
        {a('ruleShow')} ({students.length})
      </button>
      {open &&
        (far ? (
          <>
            <ul className="rule-list">
              {students.map((u) => {
                const acc = accessInfo(u);
                const to = pos(u.openTo) > pos(FREE) ? u.openTo : FREE;
                return (
                  <li key={u.uid}>
                    <b>{u.name}</b>
                    <span className="muted small">
                      {a('joined')} {fmtDate(u.createdAt, lang)} · {a('ruleLast')}: {far[u.uid] ? where(far[u.uid]) : '—'}
                    </span>
                    <span className={`small ${acc.has || pos(far[u.uid]) <= pos(to) ? 'ok-text' : 'bad-text'}`}>
                      {a('ruleWill')}: {acc.free ? accText(acc) : acc.has ? `${a('ruleAll')} ${fmtDate(acc.until, lang)}` : `${a('ruleUpTo')} ${where(to)}`}
                    </span>
                  </li>
                );
              })}
            </ul>
            {admin && (
              <button className={`btn ${rule ? 'ghost' : ''}`} disabled={busy} onClick={toggle}>
                {a(rule ? 'ruleTurnOff' : 'ruleTurnOn')}
              </button>
            )}
          </>
        ) : (
          <div className="loading small" />
        ))}
      {err && <p className="form-err">{a('errUnknown')}</p>}
    </Panel>
  );
}
