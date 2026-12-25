// Replaces the service worker that older versions of the site installed.
// The browser fetches this file on the next visit; it deletes the old saved
// copy of the app, removes itself and reloads the open page once, so nobody
// stays on an old version. tool/build_web.sh copies it into the build.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    for (const name of await caches.keys()) {
      if (name.startsWith('flutter-')) await caches.delete(name);
    }
    await self.registration.unregister();
    for (const page of await self.clients.matchAll({ type: 'window' })) {
      if (page.visibilityState === 'visible') page.navigate(page.url);
    }
  })());
});
