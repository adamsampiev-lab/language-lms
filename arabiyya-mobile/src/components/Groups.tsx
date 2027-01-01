// Tutor's side of invitations and groups: the personal invitation link, and groups of own students
// (each group has its own link that also puts the student into the group).
import { useEffect, useRef, useState } from 'react';
import { backend, type Group, type Profile } from '../backend';
import { useA } from '../acc-strings';
import { Icon } from './ui';
import { Panel } from './shell';

export const inviteLink = (code: string) => `${location.origin}${location.pathname}#/invite/${code}`;
const open = (u: string) => window.open(u, '_blank', 'noopener');

export function ShareLink({ code, label }: { code: string; label: string }) {
  const a = useA();
  const [copied, setCopied] = useState(false);
  const link = inviteLink(code);
  const msg = `${a('inviteMsg')}\n${link}`;
  return (
    <div className="stack">
      <div className="invite-link">
        <span className="inv-row">
          <small className="muted">{a('invLink')}</small>
          <span className="inv-val" dir="ltr">{link.replace(/^https?:\/\//, '')}</span>
        </span>
        <span className="inv-row">
          <small className="muted">{a('invCode')}</small>
          <b className="inv-code" dir="ltr">{code}</b>
        </span>
      </div>
      <div className="share-row">
        <button className="btn" onClick={() => open(`https://t.me/share/url?url=${encodeURIComponent(link)}&text=${encodeURIComponent(a('inviteMsg'))}`)}>
          <Icon name="send" /> Telegram
        </button>
        <button className="btn ghost" onClick={() => open(`https://wa.me/?text=${encodeURIComponent(msg)}`)}>
          <Icon name="send" /> WhatsApp
        </button>
        <button
          className="btn ghost"
          aria-label={label}
          onClick={() => {
            navigator.clipboard?.writeText(msg);
            setCopied(true);
            setTimeout(() => setCopied(false), 1500);
          }}
        >
          <Icon name="copy" /> {copied ? a('copied') : a('copyLink')}
        </button>
      </div>
    </div>
  );
}

export function InviteBox() {
  const a = useA();
  const [code, setCode] = useState('');
  useEffect(() => {
    backend()
      .then((b) => b.myInvite())
      .then(setCode, () => {});
  }, []);
  return (
    <Panel className="stack reveal">
      <strong>
        <Icon name="person" /> {a('inviteStudent')}
      </strong>
      <span className="muted small">{a('inviteHint')}</span>
      {code ? <ShareLink code={code} label={a('inviteStudent')} /> : <div className="loading" />}
    </Panel>
  );
}

export function GroupsPanel({ students, onChanged }: { students: Profile[]; onChanged: () => void }) {
  const a = useA();
  const [groups, setGroups] = useState<Group[] | null>(null);
  const [name, setName] = useState('');
  const [openId, setOpenId] = useState('');
  const [sure, setSure] = useState('');
  const [msg, setMsg] = useState('');
  const [busy, setBusy] = useState(false);
  const field = useRef<HTMLInputElement>(null);
  const reload = () =>
    backend()
      .then((b) => b.listGroups())
      .then(setGroups, () => setGroups([]));
  useEffect(() => void reload(), []);
  const add = async () => {
    if (busy) return;
    if (!name.trim()) {
      setMsg('groupNeedName');
      return field.current?.focus();
    }
    setBusy(true);
    setMsg('');
    try {
      const id = await (await backend()).saveGroup({ name: name.trim() });
      setName('');
      setOpenId(id);
      await reload();
    } catch {
      setMsg('errUnknown');
    }
    setBusy(false);
  };
  const toggle = async (uid: string, gid: string, inside: boolean) => {
    await (await backend()).setInGroup(uid, gid, inside);
    onChanged();
  };
  return (
    <div className="stack">
      <Panel className="stack">
        <label className="fld">
          <span>{a('groupName')}</span>
          <div className="paste-row group-new">
            <input ref={field} value={name} maxLength={80} onChange={(e) => (setName(e.target.value), setMsg(''))} placeholder={a('groupEx')} onKeyDown={(e) => e.key === 'Enter' && add()} />
            <button className="btn" onClick={add} disabled={busy}>
              + {a('newGroup')}
            </button>
          </div>
        </label>
        {msg && <p className="form-err">{a(msg)}</p>}
      </Panel>
      {groups === null ? (
        <div className="loading" />
      ) : groups.length === 0 ? (
        <p className="muted">{a('noGroups')}</p>
      ) : (
        groups.map((g) => {
          const inside = students.filter((s) => s.groups.includes(g.id));
          const on = openId === g.id;
          return (
            <Panel key={g.id} className="stack group-card">
              <button className="group-head" onClick={() => setOpenId(on ? '' : g.id)} aria-expanded={on}>
                <Icon name="users" />
                <b>{g.name}</b>
                <span className="count-badge">{inside.length}</span>
                {g.live && <span className="live-dot-s" />}
                <span className="spacer" />
                <Icon name="arrow" />
              </button>
              {on && (
                <>
                  <small className="eyebrow">{a('members')}</small>
                  <div className="assign-list">
                    {students.map((s) => (
                      <label key={s.uid} className="chk assign-st">
                        <input type="checkbox" checked={s.groups.includes(g.id)} onChange={(e) => toggle(s.uid, g.id, e.target.checked)} />
                        <span>
                          {s.name} <small className="muted">{s.email}</small>
                        </span>
                      </label>
                    ))}
                  </div>
                  <small className="eyebrow">{a('groupInvite')}</small>
                  <ShareLink code={g.invite} label={a('groupInvite')} />
                  {sure === g.id ? (
                    <button className="btn small danger" onBlur={() => setSure('')} autoFocus onClick={async () => (await (await backend()).deleteGroup(g.id), setSure(''), reload())}>
                      {a('delGroup')} ✓
                    </button>
                  ) : (
                    <button className="btn small text" onClick={() => setSure(g.id)}>
                      {a('delGroup')}
                    </button>
                  )}
                </>
              )}
            </Panel>
          );
        })
      )}
    </div>
  );
}
