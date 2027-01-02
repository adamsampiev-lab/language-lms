// A closed lesson (or the words of a closed unit): what to do to open it.
import { useAccount } from '../backend';
import { useAccess } from '../access';
import { useA } from '../acc-strings';
import { useLessonLabel } from '../content';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Panel, Shell } from './shell';
import { Icon } from './ui';

export function Locked({ unit, n }: { unit?: string; n?: number }) {
  const a = useA();
  const { user } = useAccount();
  const { before } = useAccess();
  const b = user && unit && n !== undefined ? before(unit, n) : null;
  return (
    <Shell>
      <Panel className="finish locked">
        <div className="finish-star">
          <Icon name="lock" />
        </div>
        <h2 className="display">{a('locked')}</h2>
        {!user ? <p className="muted">{a('lockedGuest')}</p> : b ? <First b={b} /> : <p className="muted">{a('lockedText')}</p>}
        <div className="btn-row center">
          {!user ? (
            <button
              className="btn"
              onClick={() => {
                sessionStorage.setItem('authMode', 'up');
                sessionStorage.setItem('afterAuth', location.hash.slice(1));
                go('/account');
              }}
            >
              {a('signUp')}
            </button>
          ) : (
            b && (
              <button className="btn" onClick={() => go(`/lesson/${b.unit}/${b.n}`)}>
                {a('lockedGo')} <Icon name="arrow" />
              </button>
            )
          )}
          <button className="btn ghost" onClick={() => go(unit ? `/unit/${unit}` : '/')}>
            {a(unit ? 'lockedUnit' : 'lockedHome')}
          </button>
        </div>
      </Panel>
    </Shell>
  );
}
function First({ b }: { b: { unit: string; n: number } }) {
  const a = useA();
  return <p className="muted">{a('lockedAfter').replace('{x}', useLessonLabel(b.unit, b.n))}</p>;
}
/** «После урока 2» on the card of a closed lesson. */
export function AfterNote({ unit, n }: { unit: string; n: number }) {
  const { before } = useAccess();
  const { t } = useI18n();
  const b = before(unit, n);
  return <span className="muted">{b ? <After b={b} /> : t('unitPaid')}</span>;
}
function After({ b }: { b: { unit: string; n: number } }) {
  const a = useA();
  return <>{a('afterLesson').replace('{x}', useLessonLabel(b.unit, b.n))}</>;
}
