// Renders one sub-section of a class. One small component per type; add a new type here and in types.ts.
import { useMemo, useState } from 'react';
import { useI18n } from '../i18n';
import type { L10n, Sub } from '../types';
import { Quiz } from './Quiz';
import { HomeworkBox } from './Homework';
import { SpeakButton, speak } from './Speak';

export function subTitle(sub: Sub, t: (k: string) => string, tx: (v: L10n | undefined) => string): string {
  return sub.title ? tx(sub.title) : t('sub.' + sub.type);
}

export function SubSection({ sub }: { sub: Sub }) {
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
        <div className="vocab">
          {sub.items.map((it, i) => (
            <div className="vcard" key={i}>
              {it.pic ? <div className="pic" aria-hidden="true">{it.pic}</div> : null}
              <div className="word">
                {it.word} <SpeakButton text={it.word} />
              </div>
              {lang === 'ru' && it.ru ? <div className="tr">{it.ru}</div> : null}
              {it.example ? <div className="ex">{it.example}</div> : null}
            </div>
          ))}
        </div>
      );

    case 'chant':
      return (
        <div className="chant">
          <button className="btn ghost" onClick={() => speak(sub.lines.join('. '))}>▶ {t('speak.listen')}</button>
          {sub.lines.map((l, i) => (
            <p key={i}>{l}</p>
          ))}
          <p className="note">{sub.note ? tx(sub.note) : t('speak.note')}</p>
        </div>
      );

    case 'dialogue':
      return <Dialogue sub={sub} />;

    case 'language':
      return (
        <div className="language">
          {sub.points.map((p, i) => (
            <div className="point" key={i}>
              <p className="rule">{tx(p.rule)}</p>
              <ul>
                {p.examples.map((e, k) => (
                  <li key={k}>
                    <span>{e.en}</span> <SpeakButton text={e.en} />
                    {lang === 'ru' && e.ru ? <em> — {e.ru}</em> : null}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      );

    case 'quiz':
      return (
        <>
          {sub.instruction ? <p className="instruction">{tx(sub.instruction)}</p> : null}
          <Quiz items={sub.items} />
        </>
      );

    case 'reading':
      return (
        <div className="reading">
          {sub.paragraphs.map((p, i) => (
            <div key={i}>
              <p>
                {p} <SpeakButton text={p} />
              </p>
              {lang === 'ru' && sub.ru?.[i] ? <p className="tr">{sub.ru[i]}</p> : null}
            </div>
          ))}
          {sub.glossary?.length ? (
            <div className="glossary">
              <h4>{t('reading.glossary')}</h4>
              <ul>
                {sub.glossary.map((g, i) => (
                  <li key={i}>
                    <strong>{g.word}</strong>
                    {lang === 'ru' && g.ru ? ` — ${g.ru}` : ''}
                  </li>
                ))}
              </ul>
            </div>
          ) : null}
          {sub.questions?.length ? <Quiz items={sub.questions} /> : null}
        </div>
      );

    case 'listening':
      return (
        <div className="listening">
          {sub.instruction ? <p className="instruction">{tx(sub.instruction)}</p> : null}
          <button className="btn" onClick={() => speak(sub.script.join('. '))}>▶ {t('speak.listen')}</button>
          <p className="note">{t('speak.note')}</p>
          <Quiz items={sub.questions} />
        </div>
      );

    case 'video':
      return (
        <div className="video">
          <div className="video-box">▶ {t('video.placeholder')}</div>
          <p>{tx(sub.description)}</p>
          {sub.questions?.length ? <Quiz items={sub.questions} /> : null}
        </div>
      );

    case 'speaking':
      return (
        <div className="speaking">
          <p className="task">{tx(sub.task)}</p>
          {sub.steps?.length ? (
            <ol>
              {sub.steps.map((s, i) => (
                <li key={i}>{tx(s)}</li>
              ))}
            </ol>
          ) : null}
        </div>
      );

    case 'writing':
      return <Writing sub={sub} />;

    case 'phonics':
      return (
        <div className="phonics">
          <div className="letter">{sub.letter}</div>
          <p className="sound">
            {t('phonics.sound')}: <strong>{tx(sub.sound)}</strong>
          </p>
          <div className="vocab">
            {sub.words.map((w, i) => (
              <div className="vcard" key={i}>
                {w.pic ? <div className="pic" aria-hidden="true">{w.pic}</div> : null}
                <div className="word">
                  {w.word} <SpeakButton text={w.word} />
                </div>
              </div>
            ))}
          </div>
          {sub.tip ? <p className="note">{tx(sub.tip)}</p> : null}
        </div>
      );

    case 'match':
      return <Match sub={sub} />;

    case 'values':
      return (
        <div className="values">
          <p>{tx(sub.text)}</p>
          <p className="think">
            <strong>{t('values.think')}:</strong> {tx(sub.question)}
          </p>
        </div>
      );

    case 'homework':
      return <HomeworkBox task={tx(sub.task)} />;
  }
}

/** Dialogue with an optional role: your lines are hidden until tapped, so you can practise from memory. */
function Dialogue({ sub }: { sub: Extract<Sub, { type: 'dialogue' }> }) {
  const { t, tx, lang } = useI18n();
  const roles = [...new Set(sub.lines.map((l) => l.who))];
  const [role, setRole] = useState<string | null>(null);
  const [shown, setShown] = useState<Set<number>>(new Set());
  return (
    <div className="dialogue">
      {sub.setting ? <p className="setting">{tx(sub.setting)}</p> : null}
      <div className="roles">
        <span>{t('dialogue.role')}:</span>
        <button className={role === null ? 'chip on' : 'chip'} onClick={() => setRole(null)}>{t('dialogue.none')}</button>
        {roles.map((r) => (
          <button key={r} className={role === r ? 'chip on' : 'chip'} onClick={() => { setRole(r); setShown(new Set()); }}>{r}</button>
        ))}
      </div>
      {sub.lines.map((l, i) => {
        const hidden = role === l.who && !shown.has(i);
        return (
          <div className={'line' + (role === l.who ? ' mine' : '')} key={i}>
            <span className="who">{l.who}</span>
            {hidden ? (
              <button className="reveal" onClick={() => setShown(new Set(shown).add(i))}>{t('dialogue.tap')}</button>
            ) : (
              <span className="text">
                {l.text} <SpeakButton text={l.text} />
                {lang === 'ru' && l.ru ? <em className="tr"> {l.ru}</em> : null}
              </span>
            )}
          </div>
        );
      })}
    </div>
  );
}

function Writing({ sub }: { sub: Extract<Sub, { type: 'writing' }> }) {
  const { t, tx } = useI18n();
  const [show, setShow] = useState(false);
  return (
    <div className="writing">
      <p className="task">{tx(sub.prompt)}</p>
      <textarea rows={5} aria-label={tx(sub.prompt)} />
      {sub.model ? (
        <>
          <button className="btn ghost" onClick={() => setShow(!show)}>{show ? t('writing.hide') : t('writing.model')}</button>
          {show ? <blockquote>{sub.model}</blockquote> : null}
        </>
      ) : null}
      {sub.checklist?.length ? (
        <div className="checklist">
          <h4>{t('writing.checklist')}</h4>
          {sub.checklist.map((c, i) => (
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
function Match({ sub }: { sub: Extract<Sub, { type: 'match' }> }) {
  const { t, tx } = useI18n();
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
      <p className="instruction">{sub.instruction ? tx(sub.instruction) : t('match.hint')}</p>
      <div className="cols">
        <div>
          {sub.pairs.map((p, i) => (
            <button key={i} disabled={done.has(i)} className={'tile' + (sel === i ? ' sel' : '') + (done.has(i) ? ' done' : '')} onClick={() => { setSel(i); speak(p.left); }}>
              {p.left}
            </button>
          ))}
        </div>
        <div>
          {order.map((i) => (
            <button key={i} disabled={done.has(i)} className={'tile right' + (done.has(i) ? ' done' : '') + (wrong === i ? ' wrong' : '')} onClick={() => pickRight(i)}>
              {sub.pairs[i].right}
            </button>
          ))}
        </div>
      </div>
      {finished ? <p className="win">★ {t('match.done')}</p> : null}
    </div>
  );
}
