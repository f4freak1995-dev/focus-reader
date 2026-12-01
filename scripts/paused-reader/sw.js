// A previously installed worker must be able to update at the same URL during a rollback.
// Let existing reading tabs finish; future navigations fetch the maintenance page.
self.addEventListener('install', event => event.waitUntil(self.skipWaiting()));
self.addEventListener('activate', event => event.waitUntil((async () => {
  await self.clients.claim();
  await self.registration.unregister();
})()));
