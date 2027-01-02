// #/signup/<tutor>: a new student applies here by the tutor's link, without an account:
// form → level (a short test that can be skipped) → suitable time → sent.
import { useEffect, useState } from 'react';
import { backend } from '../backend';
import { days, freeSlots, LETTERS, levelAfter, rowsOf, TEST, type SignupForm, type SignupPage } from '../signup';
import { useS, type SKey } from '../signup-strings';
import { go } from '../router';
import { Panel, Shell } from '../components/shell';
import { SlotGrid } from '../components/SlotGrid';
import { Icon } from '../components/ui';

type How = SignupForm['how'];
interface Draft {
  step: 'intro' | 'form' | 'level' | 'test' | 'time' | 'sent';
  kid: boolean;
  name: string;
  tel: string;
  kids: { name: string; age: string }[];
  goal: number;
  freq: number;
  agree: boolean;
  who: number; // whose level is being found
  q: number;
  hits: number;
  levels: { level: number; how: How }[];
  slots: string[];
}
const EMPTY: Draft = { step: 'intro', kid: false, name: '', tel: '', kids: [{ name: '', age: '' }], goal: -1, freq: 2, agree: false, who: 0, q: 0, hits: 0, levels: [], slots: [] };
const STEPS = ['form', 'level', 'time'];

export function Signup({ tutorUid }: { tutorUid: string }) {
  const { lang, s, slot, age, kind } = useS();
  const KEY = 'yusr.signup.' + tutorUid; // the draft survives a reload of the page
  const [page, setPage] = useState<SignupPage | null | undefined | 'err'>(undefined);
  const [f, setF] = useState<Draft>(() => {
    try {
      return { ...EMPTY, ...JSON.parse(sessionStorage.getItem(KEY) || '{}') };
    } catch {
      return EMPTY;
    }
  });
  const [err, setErr] = useState<SKey | ''>('');
  const [busy, setBusy] = useState(false);
  const load = () => {
    setPage(undefined);
    backend()
      .then((b) => b.getSignupPage(tutorUid))
      .then(setPage, () => setPage('err'));
  };
  useEffect(load, [tutorUid]);
  const put = (x: Partial<Draft>) => {
    setErr('');
    setF((v) => {
      const n = { ...v, ...x };
      sessionStorage.setItem(KEY, JSON.stringify(n));
      return n;
    });
  };
  useEffect(() => {
    window.scrollTo(0, 0); // braces: a newer browser returns a promise, which is not a clean-up
  }, [f.step, f.who]);

  if (page === undefined)
    return (
      <Shell banner={false}>
        <div className="loading" />
      </Shell>
    );
  if (!page || page === 'err' || (!page.on && f.step !== 'sent'))
    return (
      <Shell banner={false}>
        <Panel className="stack su-narrow">
          <p>{s(page === 'err' ? 'noNet' : 'closed')}</p>
          {page === 'err' && (
            <button className="btn" onClick={load}>
              {s('retry')}
            </button>
          )}
        </Panel>
      </Shell>
    );

  const people = f.kid ? f.kids.map((k) => ({ name: k.name.trim(), age: Number(k.age) })) : [{ name: f.name.trim(), age: 0 }];
  const free = freeSlots(page);
  const need = Math.min(f.freq, days(free));
  const picked = f.slots.filter((x) => free.includes(x)).sort();

  const check = (): SKey | '' => {
    if (!f.name.trim()) return 'fillName';
    if (f.tel.replace(/\D/g, '').length < 10 || !/^[0-9+() -]{7,30}$/.test(f.tel.trim())) return 'fillTel';
    if (f.kid && f.kids.some((k) => !k.name.trim() || !/^\d+$/.test(k.age) || +k.age < 4 || +k.age > 17)) return 'fillKid';
    if (f.goal < 0) return 'fillGoal';
    if (!f.agree) return 'fillAgree';
    return '';
  };
  const setLevel = (level: number, how: How) => {
    const levels = [...f.levels.slice(0, f.who), { level, how }];
    const last = f.who >= people.length - 1;
    put({ levels, q: 0, hits: 0, who: last ? f.who : f.who + 1, step: last ? 'time' : 'level' });
  };
  const answer = (right: boolean) => {
    const hits = f.hits + (right ? 1 : 0);
    const level = levelAfter(f.q, hits);
    if (level >= 0) return setLevel(level, 'test');
    put({ q: f.q + 1, hits: f.q % 2 ? 0 : hits });
  };
  const send = async () => {
    setBusy(true);
    try {
      const rows: SignupForm[] = people.map((p, i) => ({
        ...p,
        parent: f.kid ? f.name.trim() : '',
        tel: f.tel.trim(),
        goal: f.goal,
        freq: f.freq,
        ...f.levels[i],
        slots: picked,
      }));
      await (await backend()).sendSignup(tutorUid, rows);
      put({ step: 'sent' });
    } catch {
      setErr('sendErr');
    } finally {
      setBusy(false);
    }
  };
  const back = () => {
    if (f.step === 'form') put({ step: 'intro' });
    else if (f.step === 'test') put({ step: 'level', q: 0, hits: 0 });
    else if (f.step === 'level') put(f.who ? { who: f.who - 1 } : { step: 'form' });
    else if (f.step === 'time') put({ step: 'level' });
  };
  const at = STEPS.indexOf(f.step === 'test' ? 'level' : f.step);
  const q = TEST[f.q];

  return (
    <Shell banner={false}>
      <div className="su-narrow">
        {at >= 0 && (
          <div className="su-bar" role="progressbar" aria-valuemin={0} aria-valuemax={3} aria-valuenow={at + 1}>
            {STEPS.map((x, i) => (
              <i key={x} className={i <= at ? 'on' : ''} />
            ))}
          </div>
        )}

        {f.step === 'intro' && (
          <>
            <img className="su-pic" src="./img/signup.svg" alt="" width={640} height={300} />
            <h1 className="display page-title">{s('title')}</h1>
            <p className="su-lead">{s('intro')}</p>
            <Panel className="stack">
              {(['s1', 's2', 's3'] as const).map((k, i) => (
                <span key={k}>
                  <b>
                    {i + 1}. {s(k)}
                  </b>{' '}
                  {s((k + 't') as SKey)}
                </span>
              ))}
              {page.tutorName && (
                <span className="muted">
                  {s('tutor')}: <b dir="auto">{page.tutorName}</b>
                </span>
              )}
            </Panel>
            <button className="btn block" onClick={() => put({ step: 'form' })}>
              {s('begin')}
            </button>
          </>
        )}

        {f.step === 'form' && (
          <>
            <h1 className="display page-title">{s('about')}</h1>
            <form
              className="panel stack su-form"
              noValidate
              onSubmit={(e) => {
                e.preventDefault();
                const bad = check();
                if (bad) return setErr(bad);
                put({ step: 'level', who: 0, q: 0, hits: 0, levels: [] });
              }}
            >
              <Choice title={s('whoLearns')} cols={2} options={[s('me'), s('child')]} value={f.kid ? 1 : 0} onPick={(i) => put({ kid: i === 1 })} />
              <label className="fld">
                <span>{s(f.kid ? 'parentName' : 'name')}</span>
                <input value={f.name} maxLength={100} autoComplete="name" dir="auto" onChange={(e) => put({ name: e.target.value })} />
              </label>
              <label className="fld">
                <span>{s('tel')}</span>
                <input type="tel" value={f.tel} maxLength={30} autoComplete="tel" placeholder="+7" dir="ltr" onChange={(e) => put({ tel: e.target.value })} />
              </label>
              {f.kid && (
                <div className="stack">
                  {f.kids.map((k, i) => {
                    const set = (x: Partial<typeof k>) => put({ kids: f.kids.map((y, j) => (j === i ? { ...y, ...x } : y)) });
                    return (
                      <div key={i} className={`su-kid ${f.kids.length > 1 ? 'many' : ''}`}>
                        <label className="fld">
                          <span>{s('kidName')}</span>
                          <input value={k.name} maxLength={100} dir="auto" autoComplete="off" onChange={(e) => set({ name: e.target.value })} />
                        </label>
                        <label className="fld">
                          <span>{s('age')}</span>
                          <input value={k.age} maxLength={2} inputMode="numeric" autoComplete="off" onChange={(e) => set({ age: e.target.value.replace(/\D/g, '') })} />
                        </label>
                        {f.kids.length > 1 && (
                          <button type="button" className="icon-btn" aria-label={s('kidDel')} title={s('kidDel')} onClick={() => put({ kids: f.kids.filter((_, j) => j !== i) })}>
                            <Icon name="close" />
                          </button>
                        )}
                      </div>
                    );
                  })}
                  {f.kids.length < 6 && (
                    <button type="button" className="btn ghost" onClick={() => put({ kids: [...f.kids, { name: '', age: '' }] })}>
                      {s('kidAdd')}
                    </button>
                  )}
                </div>
              )}
              <Choice title={s('goal')} options={[0, 1, 2, 3].map((i) => s(('goal' + i) as SKey))} value={f.goal} onPick={(goal) => put({ goal })} />
              <Choice title={s('freq')} cols={3} options={[s('f1'), s('f2'), s('f3')]} value={f.freq - 1} onPick={(i) => put({ freq: i + 1 })} />
              <label className="chk">
                <input type="checkbox" checked={f.agree} onChange={(e) => put({ agree: e.target.checked })} />
                <span>
                  {s('agree')}
                  {f.kid && s('agreeKid')}.{' '}
                  <a href="#/terms" target="_blank" rel="noopener">
                    {s('terms')}
                  </a>
                </span>
              </label>
              {err && <p className="form-err" role="alert">{s(err)}</p>}
              <Nav back={back}>
                <button className="btn">{s('next')}</button>
              </Nav>
            </form>
          </>
        )}

        {(f.step === 'level' || f.step === 'test') && f.kid && (
          <p className="su-who">
            <span className="badge">
              {s(f.step === 'test' ? 'answers' : 'forWhom')} <b dir="auto">{people[f.who]?.name}</b>
            </span>
          </p>
        )}
        {f.step === 'level' && (
          <>
            <h1 className="display page-title">{s(f.kid ? 'levelQKid' : 'levelQ')}</h1>
            <div className="su-opts">
              {(
                [
                  ['zero', () => setLevel(0, 'zero')],
                  ['known', () => setLevel(-1, 'tutor')],
                  ['doTest', () => put({ step: 'test', q: 0, hits: 0 })],
                ] as const
              ).map(([k, act]) => (
                <button key={k} type="button" onClick={act}>
                  <b>{s(k)}</b>
                  <small>{s((k + 'T') as SKey)}</small>
                </button>
              ))}
            </div>
            <Nav back={back} />
          </>
        )}
        {f.step === 'test' && (
          <>
            <Panel className="stack su-test">
              <small className="muted">
                {s('question')} {f.q + 1}
              </small>
              <h2>{s(q.kind)}</h2>
              <p className="su-q" dir="rtl" lang="ar">
                {q.q}
              </p>
              <div className="su-opts mid">
                {q.order.map((i) => (
                  <button key={f.q + '-' + i} type="button" className={q.kind === 'letter' ? '' : 'su-ar'} lang={q.kind === 'letter' ? undefined : 'ar'} dir={q.kind === 'letter' ? undefined : 'rtl'} onClick={() => answer(i === 0)}>
                    {q.kind === 'letter' ? LETTERS[lang][q.a[i]] : q.a[i]}
                  </button>
                ))}
                <button key={f.q + '-no'} type="button" className="su-no" onClick={() => answer(false)}>
                  {s('dunno')}
                </button>
              </div>
            </Panel>
            <p className="muted small">{s('calm')}</p>
            <button type="button" className="btn ghost wide" onClick={back}>
              {s('skipTest')}
            </button>
          </>
        )}

        {f.step === 'time' && (
          <>
            <h1 className="display page-title">{s('when')}</h1>
            <p className="su-lead">{need ? `${s(('need' + need) as SKey)} ${s('more')}` : s('noTime')}</p>
            {need > 0 && (
              <Panel className="su-box">
                <SlotGrid
                  rows={rowsOf(free).filter((t) => free.some((x) => x.slice(1) === t))}
                  state={(x) => (!free.includes(x) ? 'no' : f.slots.includes(x) ? 'on' : 'off')}
                  onPick={(x) => put({ slots: f.slots.includes(x) ? f.slots.filter((y) => y !== x) : [...f.slots, x] })}
                />
                <p className="muted small">{s('msk')}</p>
              </Panel>
            )}
            {err && <p className="form-err" role="alert">{s(err)}</p>}
            <Nav back={back}>
              <button className="btn" disabled={busy || days(picked) < need} onClick={() => void send()}>
                {s('send')}
              </button>
            </Nav>
          </>
        )}

        {f.step === 'sent' && (
          <>
            <h1 className="display page-title">{s('sent')}</h1>
            <p className="su-lead">
              {s('sentT')} <b dir="ltr">{f.tel}</b>.
            </p>
            <Panel className="stack">
              {people.map((p, i) => (
                <span key={i}>
                  <b dir="auto">
                    {p.name}
                    {p.age ? `, ${age(p.age)}` : ''}
                  </b>
                  <br />
                  {kind({ goal: f.goal, level: f.levels[i]?.level ?? -1 })}
                </span>
              ))}
              {picked.length > 0 && (
                <span>
                  <b>{s('goodTime')}</b>
                  <br />
                  {picked.map(slot).join(lang === 'ar' ? '، ' : ', ')}
                </span>
              )}
            </Panel>
            <div className="btn-row">
              <button className="btn" onClick={() => (sessionStorage.removeItem(KEY), go('/'))}>
                {s('toApp')}
              </button>
              <button className="btn ghost" onClick={() => put(EMPTY)}>
                {s('again')}
              </button>
            </div>
          </>
        )}
      </div>
    </Shell>
  );
}

function Nav({ back, children }: { back: () => void; children?: React.ReactNode }) {
  const { s } = useS();
  return (
    <div className="su-nav">
      <button type="button" className="btn ghost" onClick={back}>
        {s('back')}
      </button>
      {children}
    </div>
  );
}

function Choice({ title, options, value, onPick, cols = 1 }: { title: string; options: string[]; value: number; onPick: (i: number) => void; cols?: number }) {
  return (
    <fieldset className="su-ch">
      <legend>{title}</legend>
      <div className={`c${cols}`}>
        {options.map((o, i) => (
          <button key={i} type="button" className={value === i ? 'on' : ''} aria-pressed={value === i} onClick={() => onPick(i)}>
            {o}
          </button>
        ))}
      </div>
    </fieldset>
  );
}
