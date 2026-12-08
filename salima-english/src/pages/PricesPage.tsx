import { APP } from '../config';
import { useI18n } from '../i18n';
import { Crumbs } from './Crumbs';

export default function PricesPage() {
  const { t, lang } = useI18n();
  const fmt = (n: number) => new Intl.NumberFormat(lang === 'ru' ? 'ru-RU' : 'en-GB').format(n) + (lang === 'ru' ? ' ₽' : ' RUB');
  const p = APP.prices;
  return (
    <div className="page">
      <Crumbs items={[{ label: t('prices.title') }]} />
      <h1>{t('prices.title')}</h1>
      <p className="lead">{t('prices.intro')}</p>
      <div className="cards three">
        <div className="card plain price"><h3>{t('prices.one')}</h3><div className="amount">{fmt(p.oneOnOneHour)}</div><p>{t('prices.hour')}</p></div>
        <div className="card plain price"><h3>{t('prices.group')}</h3><div className="amount">{fmt(p.groupHour)}</div><p>{t('prices.hour')}</p></div>
        <div className="card plain price"><h3>{t('prices.self')}</h3><div className="amount">{fmt(p.selfStudySubscription)}</div><p>{t('prices.sub')}</p></div>
      </div>
      <p className="note">{t('prices.pay')}</p>
    </div>
  );
}
