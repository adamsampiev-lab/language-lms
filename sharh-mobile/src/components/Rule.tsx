// «Правило»: the explanation of a grammar lesson, shown as its first page, and the button in an
// exercise that opens only the parts about that exercise (owner 2026-12-25).
import { useEffect, useRef } from 'react';
import { useI18n } from '../i18n';
import { useSynced } from '../livesync';
import type { RulePart } from '../types';
import { Ar, Icon, Mixed, Play } from './ui';

export function Rules({ parts }: { parts: RulePart[] }) {
  const { t, tx, tr } = useI18n();
  return (
    <div className="rules">
      {parts.map((r, i) => (
        <section key={i} className="rule">
          <h2>
            <Mixed text={tx(r.h)} />
          </h2>
          <p>
            <Mixed text={tx(r.p)} />
          </p>
          <div className="rule-form" dir="rtl">
            {r.f.map(([cap, w], k) => (
              <span key={k}>
                <Ar>{w}</Ar>
                <small dir="auto">{tx(cap)}</small>
              </span>
            ))}
          </div>
          <div className="rule-exs">
            {r.e.map((e) => (
              <div key={e.ar}>
                <Play text={e.say ?? e.ar} small quiet />
                <span className="rule-ex">
                  {tr(e.tr) && <span className="muted">{tr(e.tr)}</span>}
                  <Ar>{e.ar}</Ar>
                </span>
              </div>
            ))}
          </div>
          <p className="rule-warn">
            <b>{t('ruleWarn')}</b> <Mixed text={tx(r.w)} />
          </p>
        </section>
      ))}
    </div>
  );
}

/** The button in an exercise. In a live lesson the rule opens and closes on both screens. */
export function RuleButton({ parts }: { parts: RulePart[] }) {
  const { t } = useI18n();
  const [open, setOpen] = useSynced('rule', false, false);
  const dlg = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const d = dlg.current;
    if (open && d && !d.open) {
      d.showModal();
      d.scrollTop = 0;
    } else if (!open && d?.open) d.close();
  }, [open]);
  return (
    <>
      <button className="rule-btn" onClick={() => setOpen(true)}>
        <Icon name="openbook" /> {t('rule')}
      </button>
      <dialog
        ref={dlg}
        className="rule-dlg"
        aria-label={t('ruleFor')}
        onClose={() => open && setOpen(false)}
        onClick={(e) => e.target === dlg.current && setOpen(false)}
        onTouchStart={(e) => e.stopPropagation()}
        onTouchEnd={(e) => e.stopPropagation()}
      >
        <div className="rule-dlg-top">
          <b>{t('ruleFor')}</b>
          <button className="btn small" onClick={() => setOpen(false)}>
            {t('close')}
          </button>
        </div>
        <div className="rule-dlg-in">{open && <Rules parts={parts} />}</div>
      </dialog>
    </>
  );
}
