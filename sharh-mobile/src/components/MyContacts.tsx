// A tutor's contacts (Telegram, WhatsApp, e-mail): a block of the tutor area.
import { useEffect, useState } from 'react';
import { backend, cleanCard, tutorCard, type Profile, type TutorCard } from '../backend';
import { useA } from '../acc-strings';

function ContactFields({ card, onChange }: { card: TutorCard; onChange: (c: TutorCard) => void }) {
  const a = useA();
  const f = (k: keyof TutorCard) => (e: React.ChangeEvent<HTMLInputElement>) => onChange({ ...card, [k]: e.target.value });
  return (
    <div className="contact-fields">
      <small className="muted">{a('myContactsHint')}</small>
      <label className="fld">
        <span>{a('tgUser')}</span>
        <input value={card.telegram} onChange={f('telegram')} placeholder="@username" dir="ltr" autoComplete="off" />
      </label>
      <label className="fld">
        <span>{a('waPhone')}</span>
        <input value={card.whatsapp} onChange={f('whatsapp')} placeholder="+90 555 111 22 33" dir="ltr" inputMode="tel" autoComplete="tel" />
      </label>
      <label className="fld">
        <span>{a('contactEmail')}</span>
        <input type="email" value={card.email} onChange={f('email')} dir="ltr" inputMode="email" />
      </label>
    </div>
  );
}

/** A tutor's own contacts, as students see them when sending homework. */
export function MyContacts({ p }: { p: Profile }) {
  const a = useA();
  const [card, setCard] = useState<TutorCard | null>(null);
  const [state, setState] = useState<'' | 'saved' | 'err'>('');
  useEffect(() => {
    tutorCard(p.uid, true).then((c) => setCard(c ?? { name: p.name, telegram: '', whatsapp: '', email: '' }));
  }, [p.uid, p.name]);
  if (!card) return null;
  const save = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const c = cleanCard({ ...card, name: card.name || p.name });
      await (await backend()).setTutorCard(c);
      setCard(c);
      tutorCard(p.uid, true);
      setState('saved');
    } catch {
      setState('err');
    }
  };
  return (
      <form className="auth-form my-contacts" onSubmit={save}>
        <ContactFields
          card={card}
          onChange={(c) => {
            setCard(c);
            setState('');
          }}
        />
        {state === 'saved' && <p className="form-ok">{a('saved')}</p>}
        {state === 'err' && <p className="form-err">{a('errUnknown')}</p>}
        <button className="btn">{a('save')}</button>
      </form>
  );
}
