import { APP } from '../config';
import { useI18n } from '../i18n';

export function Footer() {
  const { t, tx } = useI18n();
  return (
    <footer className="footer">
      <span>
        {tx(APP.name)} · {t('footer.note')}
      </span>
    </footer>
  );
}
