import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { VitePWA } from 'vite-plugin-pwa';
import { APP } from './src/config';

// Static build that runs from any folder (relative base + hash routes), installable as a PWA.
export default defineConfig({
  base: './',
  define: { __BUILD__: JSON.stringify(Date.now().toString(36)), 'import.meta.env.VITE_DEMO': JSON.stringify(process.env.VITE_DEMO ?? '') },
  plugins: [
    react(),
    // every browser the app runs in reads .woff2: the older .woff copies only add weight
    {
      name: 'woff2-only',
      enforce: 'pre',
      transform: (code, id) => (/@fontsource.*\.css/.test(id) ? { code: code.replace(/,\s*url\([^)]*\.woff\) format\(['"]woff['"]\)/g, ''), map: null } : null),
    },
    VitePWA({
      registerType: 'autoUpdate',
      manifest: {
        name: APP.nameRu,
        short_name: APP.nameRu,
        lang: 'ru',
        description: 'Арабский язык: уроки, слова, грамматика',
        start_url: './',
        display: 'standalone',
        orientation: 'portrait',
        background_color: '#DDDEDA',
        theme_color: '#DDDEDA',
        icons: [
          { src: 'icons/icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'icons/icon-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'icons/icon-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      workbox: {
        // App shell only; content, pictures, page scans and audio are cached the first time they are opened.
        globPatterns: ['**/*.{js,css,html,woff2,svg}', 'icons/*.png'],
        globIgnores: ['**/node_modules/**/*', 'img/**'],
        runtimeCaching: [
          { urlPattern: /\/content\/.*\.json$/, handler: 'StaleWhileRevalidate', options: { cacheName: 'content' } },
          { urlPattern: /\/(img|pages)\/.*\.(webp|svg)(\?.*)?$/, handler: 'CacheFirst', options: { cacheName: 'images' } },
          {
            urlPattern: /\/(audio|video)\/.*\.(mp3|m4a|mp4)$/,
            handler: 'CacheFirst',
            options: { cacheName: 'media-v2', rangeRequests: true },
          },
        ],
      },
    }),
  ],
  // React and Firebase change rarely: in files of their own they stay in the phone's cache after an update
  build: {
    target: 'es2020',
    rolldownOptions: { output: { codeSplitting: { groups: [{ name: 'react', test: /node_modules\/(react|react-dom|scheduler)\// }] } } },
  },
});
