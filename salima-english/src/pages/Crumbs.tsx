import { Link } from 'react-router-dom';
import { useI18n } from '../i18n';

export interface Crumb {
  to?: string;
  label: string;
}

export function Crumbs({ items }: { items: Crumb[] }) {
  const { t } = useI18n();
  const all: Crumb[] = [{ to: '/', label: t('breadcrumb.home') }, ...items];
  return (
    <nav className="crumbs" aria-label="Breadcrumb">
      {all.map((c, i) => (
        <span key={i}>
          {c.to ? <Link to={c.to}>{c.label}</Link> : <span aria-current="page">{c.label}</span>}
          {i < all.length - 1 ? ' / ' : ''}
        </span>
      ))}
    </nav>
  );
}
