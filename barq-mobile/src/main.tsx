import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import '@fontsource/figtree/latin-400.css';
import '@fontsource/figtree/latin-500.css';
import '@fontsource/figtree/latin-600.css';
import '@fontsource/figtree/latin-700.css';
import '@fontsource/bricolage-grotesque/latin-700.css';
import '@fontsource/noto-sans/cyrillic-700.css';
import '@fontsource/noto-naskh-arabic/arabic-700.css';
import '@fontsource/aref-ruqaa/arabic-700.css';
import '@fontsource/cormorant-garamond/latin-600.css';
import '@fontsource/cormorant-garamond/cyrillic-600.css';
import '@fontsource/noto-sans/latin-400.css';
import '@fontsource/noto-sans/latin-600.css';
import '@fontsource/noto-sans/cyrillic-400.css';
import '@fontsource/noto-sans/cyrillic-600.css';
import '@fontsource/noto-naskh-arabic/arabic-400.css';
import '@fontsource/noto-naskh-arabic/arabic-600.css';
import '@fontsource/forum/latin-400.css';
import '@fontsource/forum/cyrillic-400.css';
import '@fontsource/rakkas/arabic-400.css';
import './styles.css';
import './gates.css';
import './looks.css';
import { App } from './App';
import { startSync } from './sync';

// Offline support. Skipped where service workers are not allowed (e.g. inside a preview frame).
if ('serviceWorker' in navigator && location.protocol === 'https:') {
  import('virtual:pwa-register').then(({ registerSW }) => registerSW({ immediate: true })).catch(() => {});
}

startSync();

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
