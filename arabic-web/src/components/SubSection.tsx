// Renders one section of a lesson. One small component per type; add a new type here and in types.ts.
import { useMemo, useState } from 'react';
import { useI18n } from '../i18n';
import type { L10n, Phrase, Section, TableCell } from '../types';
import { ArabicInput } from './ArabicInput';
import { Avatar, useSpeakerName } from './Cast';
import { HomeworkBox } from './Homework';
import { Prompt, Quiz } from './Quiz';
import { Ar, Auto, Meaning, Translit, phraseMeaning } from './script';
import { SpeakButton, speak } from './Speak';
import { VocabGames } from './VocabGames';

export function subLabel(s: Section, t: (k: string) => string, tx: (v: L10n | undefined) => string): string {
  if (s.label) return tx(s.label);
  const type = s.type === 'roleplayDialogue' ? 'dialogue' : s.type === 'practice' ? 'quiz' : s.type;
  return t('sub.' + type);
}

/** Heading of an open section: Arabic title big, interface-language title small under it (or just the type name). */
export function SubHeading({ s }: { s: Section }) {
  const { t, tx, lang } = useI18n();
  const typeName = s.label ? tx(s.label) : t('sub.' + (s.type === 'roleplayDialogue' ? 'dialogue' : s.type === 'practice' ? 'quiz' : s.type));
  const ar = s.title?.ar;
  const ui = s.title ? s.title[lang === 'ar' ? 'en' : lang] || s.title.en || '' : '';
  if (!ar && !ui) return <h2>{typeName}</h2>;
  return (
    <div className="sub-head">
      <div className="eyebrow-label">{typeName}</div>
      {ar ? <h2 className="ar-h"><Ar text={ar} className="big" /></h2> : <h2>{ui}</h2>}
      {ar && lang !== 'ar' && ui && ui !== typeName ? <div className="sub-title-ui">{ui}</div> : null}
    </div>
  );
}

function Note({ text, tag }: { text: string; tag: string }) {
  return (
    <div className="instruction-box">
      <span className="tag">{tag}</span> {text}
    </div>
  );
}

export function SubSection({ sub, live }: { sub: Section; live?: boolean }) {
  const { t, tx } = useI18n();
  const noteL10n = live ? sub.use?.live ?? (sub.type === 'warmup' ? sub.liveNote : undefined) : sub.use?.selfStudy;
  const note = tx(noteL10n);
  return (
    <>
      {note ? <Note text={note} tag={live ? t('class.live') : t('class.you')} /> : null}
      <Body sub={sub} />
    </>
  );
}

function PhraseBlock({ p, speakText, centered = true }: { p: Phrase; speakText?: string; centered?: boolean }) {
  return (
    <>
      <div className={centered ? 'ar-line c' : 'ar-line'}>
        <Ar text={p.ar} /> <SpeakButton text={speakText ?? p.say ?? p.ar} />
      </div>
      <Translit item={p} centered={centered} />
    </>
  );
}

function Body({ sub }: { sub: Section }) {
  const { t, tx, lang } = useI18n();

  switch (sub.type) {
    case 'warmup':
      return (
        <ul className="prompts">
          {sub.prompts.map((p, i) => (
            <li key={i}>{tx(p)}</li>
          ))}
        </ul>
      );

    case 'vocabulary':
      return (
        <>
          <VocabGames items={sub.items} />
          <div className="vocab">
            {sub.items.map((it, i) => (
              <div className="vcard" key={i}>
                <div className="vcard-ar">
                  <PhraseBlock p={it} />
                </div>
                <Meaning item={it} />
              </div>
            ))}
          </div>
        </>
      );

    case 'roleplayDialogue':
    case 'dialogue':
      return <Dialogue sub={sub} />;

    case 'grammar':
      return (
        <div className="language">
          {sub.points.map((p, i) => (
            <div className="point" key={i}>
              <h3 className="rule">{tx(p.heading)}</h3>
              <p>{tx(p.explanation)}</p>
              {p.table ? <Table rows={p.table} /> : null}
              {p.examples?.length ? (
                <ul className="examples">
                  {p.examples.map((e, k) => (
                    <li key={k}>
                      <PhraseBlock p={e} centered={false} />
                      <Meaning item={e} />
                    </li>
                  ))}
                </ul>
              ) : null}
            </div>
          ))}
        </div>
      );

    case 'quiz':
    case 'practice':
      return <Quiz items={sub.items} />;

    case 'reading':
      return (
        <div className="reading">
          <div className="reading-text">
            <Ar text={sub.text.ar} /> <SpeakButton text={sub.text.ar} />
          </div>
          <Translit text={lang === 'ru' ? sub.tl?.ru : sub.tl?.en} />
          <Translation v={sub.translation} />
          {sub.glossary?.length ? (
            <div className="glossary">
              <h4>{t('reading.glossary')}</h4>
              <ul>
                {sub.glossary.map((g, i) => (
                  <li key={i}>
                    <Ar text={g.ar} /> <SpeakButton text={g.ar} />
                    <Translit item={g} />
                    <span className="gl-mean">{phraseMeaning(g, lang)}</span>
                  </li>
                ))}
              </ul>
            </div>
          ) : null}
          {sub.questions?.length ? (
            <>
              <h4>{t('reading.questions')}</h4>
              <Quiz items={sub.questions} />
            </>
          ) : null}
        </div>
      );

    case 'listening':
      return (
        <div className="listening">
          {sub.items.map((it, i) => {
            const text = it.transcript?.ar;
            return (
              <div className="listen-card" key={i}>
                {it.title ? (
                  <h3>
                    <Prompt v={it.title} />
                  </h3>
                ) : null}
                {text ? (
                  <>
                    <button className="btn" onClick={() => speak(text)}>▶ {t('speak.listen')}</button>
                    <p className="note">{t('audio.soon')}</p>
                    <TranscriptBox text={text} />
                  </>
                ) : (
                  <p className="note">{t('audio.soon')}</p>
                )}
                {it.questions?.length ? <Quiz items={it.questions} /> : null}
              </div>
            );
          })}
        </div>
      );

    case 'video':
      return (
        <div className="video">
          <div className="video-box">▶ {t('video.placeholder')}</div>
          <p>{tx(sub.description)}</p>
        </div>
      );

    case 'speaking':
      return <Speaking sub={sub} />;

    case 'writing':
      return <Writing sub={sub} />;

    case 'matching':
      return <Match sub={sub} />;

    case 'homework':
      return <HomeworkBox task={tx(sub.task)} />;
  }
}

function Translation({ v }: { v?: L10n }) {
  const { tx, lang, t } = useI18n();
  const [open, setOpen] = useState(lang !== 'ar');
  if (!v) return null;
  if (!open) return <button className="meaning-tap" onClick={() => setOpen(true)}>{t('translation.show')}</button>;
  return <p className="meaning" dir={lang === 'ar' ? 'ltr' : undefined}>{tx(v)}</p>;
}

function TranscriptBox({ text }: { text: string }) {
  const { t } = useI18n();
  const [open, setOpen] = useState(false);
  return (
    <>
      <button className="btn ghost small" onClick={() => setOpen(!open)}>{open ? t('transcript.hide') : t('transcript.show')}</button>
      {open ? <p className="reading-text"><Ar text={text} /></p> : null}
    </>
  );
}

function Table({ rows }: { rows: TableCell[][] }) {
  const { tx } = useI18n();
  const cell = (c: TableCell) => (typeof c === 'string' ? <Auto text={c} /> : <>{tx(c)}</>);
  const [head, ...body] = rows;
  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>{head.map((c, i) => <th key={i}>{cell(c)}</th>)}</tr>
        </thead>
        <tbody>
          {body.map((r, i) => (
            <tr key={i}>{r.map((c, k) => <td key={k}>{cell(c)}</td>)}</tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

/** Dialogue with an optional role: your lines are hidden until tapped, so you can practise from memory. */
function Dialogue({ sub }: { sub: Extract<Section, { type: 'dialogue' | 'roleplayDialogue' }> }) {
  const { t, tx } = useI18n();
  const name = useSpeakerName();
  const roles = [...new Set(sub.lines.map((l) => l.speaker))];
  const [role, setRole] = useState<string | null>(null);
  const [shown, setShown] = useState<Set<number>>(new Set());
  return (
    <div className="dialogue">
      {sub.setting ? <p className="setting">{tx(sub.setting)}</p> : null}
      <div className="roles">
        <span>{t('dialogue.role')}:</span>
        <button className={role === null ? 'chip on' : 'chip'} onClick={() => setRole(null)}>{t('dialogue.all')}</button>
        {roles.map((r) => (
          <button key={r} className={role === r ? 'chip on' : 'chip'} onClick={() => { setRole(r); setShown(new Set()); }}>{name(r)}</button>
        ))}
      </div>
      {sub.lines.map((l, i) => {
        const mine = role === l.speaker;
        const hidden = mine && !shown.has(i);
        return (
          <div className={'line' + (mine ? ' mine' : '')} key={i}>
            <div className="who"><Avatar id={l.speaker} /><span>{name(l.speaker)}</span></div>
            <div className="bubble">
              {hidden ? (
                <button className="reveal" onClick={() => setShown(new Set(shown).add(i))}>{t('dialogue.tap')}</button>
              ) : (
                <>
                  <PhraseBlock p={l} />
                  <Meaning item={l} />
                </>
              )}
            </div>
          </div>
        );
      })}
    </div>
  );
}

function Speaking({ sub }: { sub: Extract<Section, { type: 'speaking' }> }) {
  const { t, tx } = useI18n();
  const name = useSpeakerName();
  const [shown, setShown] = useState<Set<number>>(new Set());
  return (
    <div className="speaking">
      <p className="task">{tx(sub.task)}</p>
      {sub.turns?.length ? <p className="note">{t('speaking.say')}</p> : null}
      {sub.turns?.map((turn, i) => (
        <div className="turn" key={i}>
          <div className="line">
            <div className="who"><Avatar id={turn.speaker} /><span>{name(turn.speaker)}</span></div>
            <div className="bubble"><PhraseBlock p={turn} /><Meaning item={turn} /></div>
          </div>
          {turn.modelAnswer ? (
            shown.has(i) ? (
              <div className="model"><span className="label">{t('speaking.model')}</span><div className="ar-line c"><Ar text={turn.modelAnswer} /> <SpeakButton text={turn.modelAnswer} /></div></div>
            ) : (
              <button className="btn ghost small" onClick={() => setShown(new Set(shown).add(i))}>{t('speaking.show')}</button>
            )
          ) : null}
        </div>
      ))}
    </div>
  );
}

function Writing({ sub }: { sub: Extract<Section, { type: 'writing' }> }) {
  const { t, tx } = useI18n();
  const [show, setShow] = useState(false);
  const [text, setText] = useState('');
  return (
    <div className="writing">
      <p className="task">{tx(sub.prompt)}</p>
      <ArabicInput value={text} onChange={setText} rows={4} placeholder={t('writing.placeholder')} />
      {sub.modelAnswer ? (
        <>
          <button className="btn ghost" onClick={() => setShow(!show)}>{show ? t('writing.hide') : t('writing.model')}</button>
          {show ? <blockquote className="ar-line"><Ar text={sub.modelAnswer} /></blockquote> : null}
        </>
      ) : null}
      {sub.selfCheckList?.length ? (
        <div className="checklist">
          <h4>{t('writing.checklist')}</h4>
          {sub.selfCheckList.map((c, i) => (
            <label key={i}>
              <input type="checkbox" /> {tx(c)}
            </label>
          ))}
        </div>
      ) : null}
    </div>
  );
}

/** Tap-to-match game. The right column is shuffled in a stable way. */
function Match({ sub }: { sub: Extract<Section, { type: 'matching' }> }) {
  const { t } = useI18n();
  const [sel, setSel] = useState<number | null>(null);
  const [done, setDone] = useState<Set<number>>(new Set());
  const [wrong, setWrong] = useState<number | null>(null);
  const order = useMemo(() => sub.pairs.map((_, i) => i).sort((a, b) => ((a * 7 + 3) % 11) - ((b * 7 + 3) % 11) || a - b), [sub.pairs]);
  const finished = done.size === sub.pairs.length;
  const pickRight = (i: number) => {
    if (sel === null || done.has(i)) return;
    if (i === sel) {
      setDone(new Set(done).add(i));
      setSel(null);
    } else {
      setWrong(i);
      setTimeout(() => setWrong(null), 500);
    }
  };
  return (
    <div className="match">
      <p className="instruction">{t('match.hint')}</p>
      <div className="cols">
        <div>
          {sub.pairs.map((p, i) => (
            <button key={i} disabled={done.has(i)} className={'tile' + (sel === i ? ' sel' : '') + (done.has(i) ? ' done' : '')} onClick={() => { setSel(i); if (/[؀-ۿ]/.test(p[0])) speak(p[0]); }}>
              <Auto text={p[0]} />
            </button>
          ))}
        </div>
        <div>
          {order.map((i) => (
            <button key={i} disabled={done.has(i)} className={'tile right' + (done.has(i) ? ' done' : '') + (wrong === i ? ' wrong' : '')} onClick={() => pickRight(i)}>
              <Auto text={sub.pairs[i][1]} />
            </button>
          ))}
        </div>
      </div>
      {finished ? <p className="win">★ {t('match.done')}</p> : null}
    </div>
  );
}
