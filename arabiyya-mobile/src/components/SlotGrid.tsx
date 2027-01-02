// The week by hours: the student marks suitable time, the tutor marks free windows.
import { hm } from '../signup';
import { useS } from '../signup-strings';
import { Icon } from './ui';

/** state: on / off = can be pressed; no = not offered; busy = taken by a lesson. */
export function SlotGrid({ rows, state, onPick }: { rows: string[]; state: (slot: string) => 'on' | 'off' | 'no' | 'busy'; onPick: (slot: string) => void }) {
  const { s, day, shortDay } = useS();
  const week = [0, 1, 2, 3, 4, 5, 6];
  return (
    <div className="su-grid">
      <span />
      {week.map((d) => (
        <b key={d}>{shortDay(d)}</b>
      ))}
      {rows.map((t) => [
        <span key={t} dir="ltr">
          {hm(t)}
        </span>,
        ...week.map((d) => {
          const st = state(d + t);
          const dead = st === 'no' || st === 'busy';
          return (
            <button
              key={d + t}
              type="button"
              className={st}
              disabled={dead}
              aria-pressed={dead ? undefined : st === 'on'}
              aria-label={`${day(d)} ${hm(t)}${dead ? ', ' + s('busy') : ''}`}
              onClick={() => onPick(d + t)}
            >
              {st === 'on' && <Icon name="check" />}
            </button>
          );
        }),
      ])}
    </div>
  );
}
