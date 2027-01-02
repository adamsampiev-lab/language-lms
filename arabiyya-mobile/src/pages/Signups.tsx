// #/signups: the tutor's side of «Запись на обучение»: requests, proposed and ready groups, free windows.
import { useEffect, useMemo, useState } from 'react';
import { backend, useAccount, type Group, type Profile } from '../backend';
import { fmtDate } from '../acc-strings';
import { syncMembers, useClasses } from '../classes';
import { lessonNo } from '../custom';
import { loadIndex, useLoad } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { busySlots, dayOf, firstAt, freeSlots, pickSlots, propose, rowsOf, waPhone, type Proposal, type Signup, type SignupMarks, type SignupPage } from '../signup';
import { useS, type SKey } from '../signup-strings';
import { Qr } from '../components/Contact';
import { inviteLink } from '../components/Groups';
import { Panel, Shell } from '../components/shell';
import { SlotGrid } from '../components/SlotGrid';
import { Icon } from '../components/ui';

type Tab = 'tReq' | 'tGrp' | 'tWin';
const signupLink = (uid: string) => `${location.origin}${location.pathname}#/signup/${uid}`;

export function Signups() {
  const { s, lang, slot, kind } = useS();
  const { ready, user } = useAccount();
  const staff = !!user && user.role !== 'student';
  const uid = user?.uid ?? '';
  const [tab, setTab] = useState<Tab>(() => (sessionStorage.getItem('su.tab') as Tab) || 'tReq');
  const [raw, setRaw] = useState<Signup[] | null>(null);
  const [page, setPage] = useState<SignupPage | null | undefined>(undefined);
  const [groups, setGroups] = useState<Group[] | null>(null);
  const [students, setStudents] = useState<Profile[]>([]);
  const [err, setErr] = useState(false);
  const [busy, setBusy] = useState(false);
  const plans = useClasses();
  const sep = lang === 'ar' ? '، ' : ', ';

  const loadGroups = async () => {
    const b = await backend();
    setGroups((await b.listGroups()).filter((g) => g.tutorUid === uid));
    setStudents((await b.listUsers()).filter((u) => u.tutorUid === uid));
  };
  useEffect(() => {
    if (!staff) return;
    let off = () => {};
    let on = true;
    void backend().then((b) => {
      if (on) off = b.watchSignups(setRaw);
      b.getSignupPage(uid).then((p) => on && setPage(p), () => on && setErr(true));
    });
    loadGroups().catch(() => setErr(true));
    return () => ((on = false), off());
  }, [staff, uid]); // eslint-disable-line react-hooks/exhaustive-deps

  const mine = useMemo(() => (plans ?? []).filter((c) => c.tutorUid === uid), [plans, uid]);
  // a group deleted on the page «Ученики» sets its people free again
  const list = useMemo(() => raw?.map((x) => (x.gid && groups && !groups.some((g) => g.id === x.gid) ? { ...x, gid: '', gslots: [] } : x)) ?? null, [raw, groups]);
  const open = page?.open ?? [];
  const taken = useMemo(() => busySlots(open, mine, Date.now()), [open.join(), mine]); // eslint-disable-line react-hooks/exhaustive-deps
  const free = freeSlots({ open, busy: taken });
  const offers = useMemo(() => propose(list ?? [], free), [list, free.join()]); // eslint-disable-line react-hooks/exhaustive-deps

  const savePage = (x: Partial<Pick<SignupPage, 'on' | 'open'>>) => {
    const p = { tutorUid: uid, tutorName: user?.name ?? '', on: page?.on ?? true, open, ...x };
    const next: SignupPage = { ...p, busy: busySlots(p.open, mine, Date.now()) };
    const was = page ?? null;
    setPage(next);
    setErr(false);
    backend()
      .then((b) => b.saveSignupPage({ on: next.on, open: next.open, busy: next.busy }))
      .catch(() => (setPage(was), setErr(true)));
  };
  // students see which windows are taken: the list follows the calendar
  useEffect(() => {
    if (page && plans && page.busy.join() !== taken.join()) savePage({});
  }, [page, plans, taken.join()]); // eslint-disable-line react-hooks/exhaustive-deps

  const run = async (f: () => Promise<unknown>) => {
    setBusy(true);
    setErr(false);
    try {
      await f();
    } catch {
      setErr(true);
    } finally {
      setBusy(false);
    }
  };
  const mark = (ids: string[], m: SignupMarks) => void run(async () => (await backend()).markSignups(ids, m));

  /** The app's group, its weekly lessons in the calendar, and the mark in the requests. */
  const confirm = async (all: Proposal[]) => {
    const b = await backend();
    for (const o of all) {
      const name = `${kind(o.people[0])}${sep}${o.slots.map(slot).join(sep)}`.slice(0, 80);
      const start = o.people.find((p) => p.start)?.start ?? '';
      const gid = await b.saveGroup({ name });
      await b.markSignups(o.people.map((p) => p.id), { gid, gslots: o.slots, solo: false });
      for (const x of o.slots)
        await b.saveClass({
          tutorUid: uid,
          tutorName: user!.name,
          title: `${s('group')}: ${name}`,
          members: [],
          groupId: gid,
          start: firstAt(x, Date.now()),
          minutes: 60,
          weekly: true,
          every: 7,
          until: 0,
          skip: [],
          route: start ? `/lesson/${start}` : '',
          note: '',
          live: '',
        });
    }
    await loadGroups();
  };
  const undo = async (gid: string, people: Signup[]) => {
    const b = await backend();
    for (const c of mine.filter((x) => x.groupId === gid)) await b.deleteClass(c.id);
    await b.deleteGroup(gid);
    await b.markSignups(people.map((p) => p.id), { gid: '', gslots: [] });
    await loadGroups();
  };
  // whoever has joined by the link gets the group's lessons in own calendar
  useEffect(() => {
    if (groups && plans && raw) void syncMembers(mine, students, raw.map((x) => x.gid)).catch(() => {});
  }, [groups, students, mine, raw, plans]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!ready || (staff && (page === undefined || !list) && !err))
    return (
      <Shell>
        <div className="loading" />
      </Shell>
    );
  if (!staff)
    return (
      <Shell>
        <Panel className="stack">
          <p>{s('forStaff')}</p>
          <button className="btn" onClick={() => go('/account')}>
            {s('toApp')}
          </button>
        </Panel>
      </Shell>
    );

  const all = list ?? [];
  const ready3 = (groups ?? []).map((g) => ({ g, people: all.filter((x) => x.gid === g.id) })).filter((x) => x.people.length);
  const alone = all.filter((x) => !x.gid && !offers.some((o) => o.people.some((p) => p.id === x.id)));
  const message = (x: Signup) => {
    const g = groups?.find((y) => y.id === x.gid);
    const hi = `${s('msgHi')}${sep}${x.parent || x.name}!`;
    if (!g) return `${hi} ${s('msgAbout')}`;
    const at = Math.min(...mine.filter((c) => c.groupId === g.id).map((c) => c.start));
    return [
      hi,
      x.parent && `${s('msgFor')}: ${x.name}.`,
      `${s('msgReady')}: ${kind(x)}${sep}${x.gslots.map(slot).join(sep)}. ${s('msk')}`,
      Number.isFinite(at) && at > Date.now() && `${s('msgFirst')}: ${fmtDate(at, lang).replace(/\.$/, '')}.`,
      `${s('msgLink')}\n${inviteLink(g.invite)}`,
    ]
      .filter(Boolean)
      .join('\n');
  };
  const pick = (t: Tab) => (sessionStorage.setItem('su.tab', t), setTab(t));

  return (
    <Shell>
      <h1 className="display page-title">{s('head')}</h1>
      {err && <p className="form-err" role="alert">{s('err')}</p>}
      {open.length ? (
        <LinkBox url={signupLink(uid)} />
      ) : (
        tab !== 'tWin' && (
          <Panel className="stack su-first">
            <span>{s('winFirst')}</span>
            <button className="btn" onClick={() => pick('tWin')}>
              {s('toWin')}
            </button>
          </Panel>
        )
      )}
      <div className="pills su-tabs">
        {(['tReq', 'tGrp', 'tWin'] as const).map((t) => (
          <button key={t} className={tab === t ? 'on' : ''} aria-pressed={tab === t} onClick={() => pick(t)}>
            {s(t)}
          </button>
        ))}
      </div>

      {tab === 'tReq' && (
        <>
          <div className="su-nums">
            {(
              [
                ['nAll', all.length],
                ['nWait', all.filter((x) => !x.gid).length],
                ['nIn', all.filter((x) => x.gid).length],
                ['nPaid', all.filter((x) => x.paid).length],
              ] as const
            ).map(([k, n]) => (
              <Panel key={k}>
                <b>{n}</b>
                <span>{s(k)}</span>
              </Panel>
            ))}
          </div>
          <p className="muted su-note">{s(all.length ? 'tapName' : 'noReq')}</p>
          {all.length > 0 && (
            <div className="su-list">
              {all.map((x) => (
                <Request key={x.id} x={x} busy={busy} mark={(m) => mark([x.id], m)} message={message(x)} onDelete={() => void run(async () => (await backend()).deleteSignup(x.id))} />
              ))}
            </div>
          )}
        </>
      )}

      {tab === 'tGrp' && (
        <>
          {offers.length ? (
            <>
              <div className="su-row">
                <div>
                  <h2>
                    {s('offers')}: {offers.length}
                  </h2>
                  <p className="muted small">{s('offersT')}</p>
                </div>
                {offers.length > 1 && (
                  <button className="btn" disabled={busy} onClick={() => void run(() => confirm(offers))}>
                    {s('all')}
                  </button>
                )}
              </div>
              <div className="su-cards">
                {offers.map((o) => (
                  <Panel key={o.people.map((p) => p.id).join()} className="stack">
                    <GroupHead people={o.people} slots={o.slots} />
                    {o.people.map((p) => (
                      <div key={p.id} className="su-mem">
                        <Who x={p} />
                        <button className="btn text small danger" disabled={busy} onClick={() => mark([p.id], { solo: true })}>
                          {s('out')}
                        </button>
                      </div>
                    ))}
                    <StartPick level={o.people[0].level} value={o.people.find((p) => p.start)?.start ?? ''} onPick={(start) => mark(o.people.map((p) => p.id), { start })} />
                    <button className="btn block" disabled={busy} onClick={() => void run(() => confirm([o]))}>
                      {s('ok')}
                    </button>
                  </Panel>
                ))}
              </div>
            </>
          ) : (
            <Panel>{s('noOffers')}</Panel>
          )}
          {ready3.length > 0 && (
            <>
              <h2 className="su-h">
                {s('ready')}: {ready3.length}
              </h2>
              <div className="su-cards">
                {ready3.map(({ g, people }) => (
                  <Panel key={g.id} className="stack">
                    <GroupHead people={people} slots={people[0].gslots} />
                    {people.map((p) => (
                      <div key={p.id} className="su-mem">
                        <Who x={p} />
                        <a className="btn small" href={`https://wa.me/${waPhone(p.tel)}?text=${encodeURIComponent(message(p))}`} target="_blank" rel="noopener">
                          <Icon name="send" /> WhatsApp
                        </a>
                      </div>
                    ))}
                    <p className="muted small">
                      {s('tell')} {s('joined')}: {students.filter((u) => u.groups.includes(g.id)).length} {s('of')} {people.length}.
                    </p>
                    <p className="small">
                      <a href="#/calendar">{s('inCal')}</a>
                    </p>
                    <Sure label={s('cancel')} ask={s('cancelSure')} yes={s('cancel')} busy={busy} onYes={() => void run(() => undo(g.id, people))} />
                  </Panel>
                ))}
              </div>
            </>
          )}
          {alone.length > 0 && (
            <>
              <h2 className="su-h">
                {s('alone')}: {alone.length}
              </h2>
              <p className="muted small su-note">{s('aloneT')}</p>
              <div className="su-list">
                {alone.map((x) => {
                  const one = x.level >= 0 ? pickSlots([x], free) : null;
                  return (
                    <div key={x.id} className="su-alone">
                      <span>
                        <Who x={x} />
                        <small className="muted">
                          {[kind(x), x.slots.map(slot).join(sep)].filter(Boolean).join('. ')}
                        </small>
                      </span>
                      <span className="su-acts">
                        {x.level < 0 && (
                          <button className="btn small" onClick={() => pick('tReq')}>
                            {s('bLevel')}
                          </button>
                        )}
                        {x.solo && (
                          <button className="btn ghost small" disabled={busy} onClick={() => mark([x.id], { solo: false })}>
                            {s('putBack')}
                          </button>
                        )}
                        {one && (
                          <button className="btn ghost small" disabled={busy} onClick={() => void run(() => confirm([{ people: [x], slots: one.slots }]))}>
                            {s('one')}
                          </button>
                        )}
                      </span>
                    </div>
                  );
                })}
              </div>
            </>
          )}
        </>
      )}

      {tab === 'tWin' && <Windows on={page?.on ?? true} open={open} taken={taken} save={savePage} />}
    </Shell>
  );
}

function LinkBox({ url }: { url: string }) {
  const { s } = useS();
  const [qr, setQr] = useState(false);
  return (
    <Panel className="su-link">
      <div>
        <b>{s('link')}</b>
        <p className="muted small">{s('linkT')}</p>
      </div>
      <div className="su-acts">
        <Copy text={url} label={s('copyLink')} main />
        <button className="btn ghost" aria-expanded={qr} onClick={() => setQr(!qr)}>
          {s('qr')}
        </button>
      </div>
      {qr && <Qr url={url} />}
    </Panel>
  );
}

function Copy({ text, label, main }: { text: string; label: string; main?: boolean }) {
  const { s } = useS();
  const [ok, setOk] = useState(false);
  return (
    <button className={`btn ${main ? '' : 'ghost small'}`} onClick={() => void navigator.clipboard?.writeText(text).then(() => (setOk(true), setTimeout(() => setOk(false), 1500)))}>
      <Icon name={ok ? 'check' : 'copy'} /> {ok ? s('copied') : label}
    </button>
  );
}

function Who({ x }: { x: Signup }) {
  const { age } = useS();
  return (
    <b dir="auto" className="su-name">
      {x.name}
      {x.age ? `, ${age(x.age)}` : ''}
    </b>
  );
}

function GroupHead({ people, slots }: { people: Signup[]; slots: string[] }) {
  const { s, kind, slot, lang } = useS();
  return (
    <>
      <div className="su-row">
        <h3>{kind(people[0])}</h3>
        <span className="badge">{s(people.length === 1 ? 'bOne' : people[0].age ? 'kids' : 'adults')}</span>
      </div>
      <b className="su-time">{slots.map(slot).join(lang === 'ar' ? '، ' : ', ')}</b>
    </>
  );
}

/** A button that asks once more. */
function Sure({ label, ask, yes, busy, onYes }: { label: string; ask: string; yes: string; busy: boolean; onYes: () => void }) {
  const { s } = useS();
  const [on, setOn] = useState(false);
  if (!on)
    return (
      <button className="btn ghost small danger" onClick={() => setOn(true)}>
        {label}
      </button>
    );
  return (
    <div className="stack su-sure" role="alertdialog" aria-label={label}>
      <span>{ask}</span>
      <div className="su-acts">
        <button className="btn small danger" disabled={busy} onClick={() => (setOn(false), onYes())}>
          {yes}
        </button>
        <button className="btn ghost small" onClick={() => setOn(false)}>
          {s('no')}
        </button>
      </div>
    </div>
  );
}

/** The lesson to begin with: opens from the calendar when the group is confirmed. */
function StartPick({ level, value, onPick, disabled }: { level: number; value: string; onPick: (v: string) => void; disabled?: boolean }) {
  const { s, lang } = useS();
  const { t } = useI18n();
  const index = useLoad(loadIndex, []);
  if (level < 0 || !index) return null;
  const units = index.units.filter((u) => u.book === Math.max(1, level) && u.ready && !u.draft);
  const [unit, n] = value.split('/');
  const cur = units.find((u) => u.id === unit);
  return (
    <div className="stack su-start">
      <span>{s('startAt')}</span>
      {units.length ? (
        <>
          <div className="su-acts">
            <select value={cur ? unit : ''} disabled={disabled} aria-label={t('unit')} onChange={(e) => onPick(e.target.value && `${e.target.value}/${units.find((u) => u.id === e.target.value)!.lessons[0].n}`)}>
              <option value="">{s('startNone')}</option>
              {units.map((u) => (
                <option key={u.id} value={u.id}>
                  {t('unit')} {u.n} · {u.title[lang] || u.title.en}
                </option>
              ))}
            </select>
            {cur && (
              <select value={n} disabled={disabled} aria-label={t('lesson')} onChange={(e) => onPick(`${unit}/${e.target.value}`)}>
                {cur.lessons.map((l) => (
                  <option key={l.n} value={l.n}>
                    {t('lesson')} {lessonNo(l.n, cur.lessons)}
                  </option>
                ))}
              </select>
            )}
          </div>
          {cur && <small className="muted">{s('startHint')}</small>}
        </>
      ) : (
        <small className="muted">{s('startSoon')}</small>
      )}
    </div>
  );
}

function Request({ x, busy, mark, message, onDelete }: { x: Signup; busy: boolean; mark: (m: SignupMarks) => void; message: string; onDelete: () => void }) {
  const { s, lang, slot, kind, freq, level } = useS();
  const [open, setOpen] = useState(false);
  const badge: [SKey, string] = x.paid ? ['bPaid', 'ok'] : x.gid ? ['bIn', ''] : x.level < 0 ? ['bLevel', 'warn'] : ['bNew', 'gray'];
  return (
    <div className="su-req">
      <button className="su-sum" aria-expanded={open} onClick={() => setOpen(!open)}>
        <Who x={x} />
        <span className={`badge ${badge[1]}`}>{s(badge[0])}</span>
        <small className="muted">
          {kind(x)}, {freq(x.freq)}
        </small>
      </button>
      {open && (
        <div className="stack su-in">
          <span>
            {x.parent && (
              <>
                {s('parent')}: <b dir="auto">{x.parent}</b>
                <br />
              </>
            )}
            <a href={`tel:${x.tel.replace(/[^\d+]/g, '')}`} dir="ltr">
              {x.tel}
            </a>
            <br />
            {s('goalL')}: {s(('goal' + x.goal) as SKey)}
            <br />
            {s('timeL')}: {x.slots.length ? x.slots.map(slot).join(lang === 'ar' ? '، ' : ', ') : s('anyTime')}
            <br />
            <span className="muted">
              {s('sentAt')} {fmtDate(x.at, lang)}
            </span>
          </span>
          <div className="stack">
            <span>
              {s('setLevel')}: <span className="muted">{s(({ test: 'hTest', zero: 'hZero', tutor: 'hTutor' } as const)[x.how])}</span>
            </span>
            <div className="su-acts">
              {[0, 1, 2, 3, 4].map((n) => (
                <button key={n} className={`btn small ${x.level === n ? '' : 'ghost'}`} aria-pressed={x.level === n} disabled={busy || !!x.gid} onClick={() => mark({ level: n, start: '' })}>
                  {level(n)}
                </button>
              ))}
            </div>
          </div>
          {!x.gid && <StartPick level={x.level} value={x.start} disabled={busy} onPick={(start) => mark({ start })} />}
          <div className="su-acts">
            <a className="btn small" href={`https://wa.me/${waPhone(x.tel)}?text=${encodeURIComponent(message)}`} target="_blank" rel="noopener">
              <Icon name="send" /> {s('write')}
            </a>
            <Copy text={message} label={s('copyMsg')} />
            <button className="btn ghost small" disabled={busy} onClick={() => mark({ paid: !x.paid })}>
              {s(x.paid ? 'unPaid' : 'markPaid')}
            </button>
          </div>
          <Sure label={s('del')} ask={s('delSure')} yes={s('yesDel')} busy={busy} onYes={onDelete} />
        </div>
      )}
    </div>
  );
}

function Windows({ on, open, taken, save }: { on: boolean; open: string[]; taken: string[]; save: (x: { on?: boolean; open?: string[] }) => void }) {
  const { s } = useS();
  const [extra, setExtra] = useState<string[]>([]);
  const [time, setTime] = useState('');
  const rows = [...new Set([...rowsOf(open), ...extra])].sort();
  return (
    <div className="su-narrow">
      <h2 className="su-h">{s('winQ')}</h2>
      <p className="muted">{s('winT')}</p>
      <Panel className="su-box stack">
        <SlotGrid
          rows={rows}
          state={(x) => (taken.includes(x) ? 'busy' : open.includes(x) ? 'on' : 'off')}
          onPick={(x) => save({ open: (open.includes(x) ? open.filter((y) => y !== x) : [...open, x]).sort((a, b) => dayOf(a) - dayOf(b) || a.localeCompare(b)) })}
        />
        <p className="muted small">
          {s('winKey')} {s('msk')}
        </p>
        <div className="su-add">
          <label className="fld">
            <span>{s('addTime')}</span>
            <input type="time" value={time} onChange={(e) => setTime(e.target.value)} />
          </label>
          <button className="btn ghost" disabled={!time || rows.length >= 14} onClick={() => (setExtra([...extra, time.replace(':', '')]), setTime(''))}>
            {s('add')}
          </button>
        </div>
      </Panel>
      <label className="chk su-on">
        <input type="checkbox" checked={on} onChange={(e) => save({ on: e.target.checked })} />
        <span>
          <b>{s('onL')}</b>
          <br />
          <span className="muted">{s('onT')}</span>
        </span>
      </label>
    </div>
  );
}
