import { APP } from '../config';
import { useI18n } from '../i18n';

export function Footer() {
  const { t } = useI18n();
  return (
    <footer className="footer">
      <span>
        {APP.name} · {t('footer.note')}
      </span>
    </footer>
  );
}
