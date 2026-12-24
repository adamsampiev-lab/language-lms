// "Page not found" / "Lesson not found", and the safety net for any error on a screen:
// no screen is ever left blank.
import { Component, type ErrorInfo, type ReactNode } from 'react';
import { useI18n } from '../i18n';
import { go } from '../router';
import { Panel, Shell } from './shell';
import { Icon } from './ui';

export function NotFound({ what = 'page' }: { what?: 'page' | 'lesson' | 'unit' }) {
  const { t } = useI18n();
  return (
    <Shell>
      <Panel className="finish notfound">
        <div className="finish-star">
          <Icon name="search" />
        </div>
        <h2 className="display">{t(what === 'lesson' ? 'lessonNotFound' : what === 'unit' ? 'unitNotFound' : 'pageNotFound')}</h2>
        <p className="muted">{t('notFoundText')}</p>
        <div className="btn-row center">
          <button className="btn" onClick={() => go('/')}>
            {t('toHome')}
          </button>
        </div>
      </Panel>
    </Shell>
  );
}

function Oops({ retry }: { retry: () => void }) {
  const { t } = useI18n();
  return (
    <Shell>
      <Panel className="finish notfound">
        <h2 className="display">{t('errTitle')}</h2>
        <p className="muted">{t('errText')}</p>
        <div className="btn-row center">
          <button className="btn" onClick={() => (retry(), go('/'))}>
            {t('toHome')}
          </button>
          <button className="btn ghost" onClick={() => location.reload()}>
            {t('reload')}
          </button>
        </div>
      </Panel>
    </Shell>
  );
}

/** Catches a crash on one screen and shows a way back instead of a blank page. `reset` changes
 *  with the address, so the next screen starts clean. */
export class ErrorBoundary extends Component<{ children: ReactNode; reset: string }, { err: boolean; at: string }> {
  state = { err: false, at: '' };
  static getDerivedStateFromError() {
    return { err: true };
  }
  static getDerivedStateFromProps(p: { reset: string }, s: { err: boolean; at: string }) {
    return p.reset !== s.at ? { err: false, at: p.reset } : null;
  }
  componentDidCatch(e: Error, info: ErrorInfo) {
    console.error('Screen error', e, info.componentStack);
  }
  render() {
    return this.state.err ? <Oops retry={() => this.setState({ err: false })} /> : this.props.children;
  }
}
