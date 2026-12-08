import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { VitePWA } from 'vite-plugin-pwa';

// Static, host-anywhere build (relative base + hash routing), installable as a PWA.
export default defineConfig({
  base: './',
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      manifest: {
        name: 'Salima English',
        short_name: 'Salima',
        description: 'English for kids and adults: live classes and self-study.',
        start_url: './',
        display: 'standalone',
        background_color: '#FBF7EF',
        theme_color: '#0F4C5C',
        icons: [
          { src: 'icons/icon-192.png', sizes: '192x192', type: 'image/png' },
          { src: 'icons/icon-512.png', sizes: '512x512', type: 'image/png' },
          { src: 'icons/icon-maskable-512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      workbox: {
        globPatterns: ['**/*.{js,css,html,svg,png,woff2}'],
        // Lesson content is plain JSON: show the cached copy instantly, refresh in the background.
        runtimeCaching: [
          {
            // Voice recordings: cache after first play; range requests are needed by Safari.
            urlPattern: /\/audio\/.*\.mp3$/,
            handler: 'CacheFirst',
            options: { cacheName: 'voice-audio', rangeRequests: true },
          },
          {
            urlPattern: /\/audio\/manifest\.json$/,
            handler: 'StaleWhileRevalidate',
            options: { cacheName: 'voice-manifest' },
          },
          {
            urlPattern: /\/content\/.*\.json$/,
            handler: 'StaleWhileRevalidate',
            options: { cacheName: 'lesson-content' },
          },
        ],
      },
    }),
  ],
  build: {
    target: 'es2020',
  },
});
