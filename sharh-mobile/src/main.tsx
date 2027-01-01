import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource/sofia-sans/latin-400.css';
import '@fontsource/sofia-sans/cyrillic-400.css';
import '@fontsource/sofia-sans/latin-600.css';
import '@fontsource/sofia-sans/cyrillic-600.css';
import '@fontsource/sofia-sans/latin-700.css';
import '@fontsource/sofia-sans/cyrillic-700.css';
import '@fontsource/sofia-sans/latin-800.css';
import '@fontsource/sofia-sans/cyrillic-800.css';
import '@fontsource/noto-naskh-arabic/arabic-700.css';
import '@fontsource/aref-ruqaa/arabic-700.css';
import '@fontsource/noto-naskh-arabic/arabic-400.css';
import '@fontsource/noto-naskh-arabic/arabic-600.css';
// Cyrillic inside the Arabic interface: there Sofia Sans takes its Bulgarian letter shapes
import '@fontsource/noto-sans/cyrillic-400.css';
import '@fontsource/noto-sans/cyrillic-700.css';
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
