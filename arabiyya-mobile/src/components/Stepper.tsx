// Step scale (owner 2026-12-23): where the person is in a process and what comes next.
// Done = circle filled with gold (the number stays) and a solid gold line; current = gold ring that pulses;
// ahead = grey circle, dashed line; wait = a clock (e.g. the admin has to approve).
import { Fragment } from 'react';
import { useA } from '../acc-strings';

/** onPick: the steps already passed become buttons that go back to them. */
export function Stepper({ names, cur, wait = -1, hint, onPick }: { names: string[]; cur: number; wait?: number; hint?: string; onPick?: (i: number) => void }) {
  const a = useA();
  const n = names.length;
  return (
    <div className="stepper-box">
      <div className={`stepper ${n > 4 ? 'many' : ''}`} role="list" aria-label={`${a('step')} ${Math.min(cur, n - 1) + 1} / ${n}`}>
        {names.map((name, i) => {
          const st = i === wait ? 'wait' : i < cur ? 'done' : i === cur ? 'cur' : 'todo';
          const Box = onPick && st === 'done' ? 'button' : 'span';
          return (
            <Fragment key={i}>
              <div className={`stp ${st}`} role="listitem" aria-current={st === 'cur' ? 'step' : undefined}>
                <Box className="stp-b" {...(Box === 'button' ? { type: 'button' as const, onClick: () => onPick!(i) } : {})}>
                <span className="stp-dot">
                  {st === 'wait' ? (
                    <svg viewBox="0 0 16 16" aria-hidden="true">
                      <circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" strokeWidth="1.8" />
                      <path d="M8 4.8V8l2.2 1.5" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" />
                    </svg>
                  ) : (
                    i + 1
                  )}
                </span>
                <span className="stp-lab">{name}</span>
                </Box>
              </div>
              {i < n - 1 && <span className={`stp-ln ${i < cur ? 'ok' : ''}`} />}
            </Fragment>
          );
        })}
      </div>
      {hint && (
        <p className="stp-now">
          {a('step')} {Math.min(cur, n - 1) + 1} {a('stepOf')} {n}: <b>{hint}</b>
        </p>
      )}
    </div>
  );
}
