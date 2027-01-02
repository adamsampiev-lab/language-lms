import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource/golos-text/latin-400.css';
import '@fontsource/golos-text/cyrillic-400.css';
import '@fontsource/golos-text/latin-500.css';
import '@fontsource/golos-text/cyrillic-500.css';
import '@fontsource/golos-text/latin-600.css';
import '@fontsource/golos-text/cyrillic-600.css';
import '@fontsource/golos-text/latin-700.css';
import '@fontsource/golos-text/cyrillic-700.css';
import '@fontsource/playfair-display/latin-600.css';
import '@fontsource/playfair-display/cyrillic-600.css';
import '@fontsource/cormorant-garamond/cyrillic-700-italic.css';
import '@fontsource/aref-ruqaa/arabic-700.css';
import '@fontsource/scheherazade-new/arabic-700.css';
import '@fontsource/noto-naskh-arabic/arabic-400.css';
import '@fontsource/noto-naskh-arabic/arabic-600.css';
import '@fontsource/noto-naskh-arabic/arabic-700.css';
import './styles.css';
import './look.css';
import { App } from './App';
import { startSync } from './sync';
import { startScrollSync } from './livescroll';

// Offline support. Skipped where service workers are not allowed (e.g. inside a preview frame).
if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {
  import('virtual:pwa-register').then(({ registerSW }) => registerSW({ immediate: true })).catch(() => {});
}

startSync();
startScrollSync();

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
