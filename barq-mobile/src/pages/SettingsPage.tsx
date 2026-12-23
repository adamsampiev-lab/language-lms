// Interface language, vowel marks, translations, Arabic text size, reset.
import { useI18n } from '../i18n';
import { resetProgress, setSetting, useSettings } from '../store';
import { Ar } from '../components/ui';
import { Crumbs, Panel, PillToggle, Shell } from '../components/shell';
import type { Lang } from '../types';

const LANGS: { id: Lang; label: string }[] = [
  { id: 'ar', label: 'العربية' },
  { id: 'en', label: 'English' },
  { id: 'ru', label: 'Русский' },
];

export function SettingsPage() {
  const { t } = useI18n();
  const s = useSettings();
  return (
    <Shell>
      <Crumbs items={[[t('home'), '/'], [t('profile')]]} />
      <h1 className="display page-title">{t('profile')}</h1>
      <Panel className="settings">
      <section className="setting">
        <h4>{t('lang')}</h4>
        <div className="seg">
          {LANGS.map((l) => (
            <button key={l.id} className={s.lang === l.id ? 'on' : ''} onClick={() => setSetting('lang', l.id)}>
              {l.label}
            </button>
          ))}
        </div>
      </section>
      <section className="setting row">
        <h4>{t('harakat')}</h4>
        <Toggle on={s.harakat} set={(v) => setSetting('harakat', v)} />
      </section>
      <div className="preview">
        <Ar big>السَّلامُ عَلَيْكُمْ</Ar>
      </div>
      <section className="setting row">
        <h4>{t('translation')}</h4>
        <Toggle on={s.translation} set={(v) => setSetting('translation', v)} />
      </section>
      <section className="setting row">
        <h4>{t('appearance')}</h4>
        <PillToggle
          dense
          options={[
            ['light', '☀ ' + t('light')],
            ['dark', '☾ ' + t('dark')],
          ]}
          value={s.theme === 'dark' || (s.theme === 'system' && matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light'}
          onChange={(v) => setSetting('theme', v as 'light' | 'dark')}
        />
      </section>
      <section className="setting row">
        <h4>{t('font')}</h4>
        <PillToggle
            dense
            options={[
              ['plain', t('fontPlain')],
              ['art', <span key="a" className="font-art">{t('fontArt')}</span>],
            ]}
            value={s.font ?? 'plain'}
            onChange={(v) => setSetting('font', v as 'plain' | 'art')}
        />
      </section>
      <section className="setting">
        <h4>{t('textSize')}</h4>
        <div className="seg">
          {[0.9, 1, 1.2, 1.4].map((v) => (
            <button key={v} className={s.arSize === v ? 'on' : ''} onClick={() => setSetting('arSize', v)}>
              <span style={{ fontSize: `${v}rem` }} className="ar">
                أ
              </span>
            </button>
          ))}
        </div>
      </section>
      <section className="setting">
        <h4>{t('uiSize')}</h4>
        <div className="seg">
          {[0.9, 1, 1.1, 1.25].map((v) => (
            <button key={v} className={(s.uiSize ?? 1) === v ? 'on' : ''} onClick={() => setSetting('uiSize', v)}>
              <span style={{ fontSize: `${v * 14}px` }}>Aa</span>
            </button>
          ))}
        </div>
      </section>
      <section className="setting">
        <h4>{t('install')}</h4>
        <p className="muted">{t('installHint')}</p>
      </section>
      <section className="setting">
        <button className="btn ghost danger" onClick={() => confirm(t('resetConfirm')) && resetProgress()}>
          {t('resetProgress')}
        </button>
      </section>
      </Panel>
    </Shell>
  );
}

function Toggle({ on, set }: { on: boolean; set: (v: boolean) => void }) {
  return (
    <button className={`toggle ${on ? 'on' : ''}`} role="switch" aria-checked={on} onClick={() => set(!on)}>
      <span />
    </button>
  );
}
