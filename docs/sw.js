// Lets the phone install the app. Network first for the app's own files (so updates show at once),
// the saved copy only when offline. GitHub data calls are never stored.
const C = "bots-v23";
self.addEventListener("install", (e) => { self.skipWaiting(); e.waitUntil(caches.open(C).then((c) => c.addAll(["./", "index.html", "manifest.webmanifest", "icon-192.png"]))); });
self.addEventListener("activate", (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== C).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", (e) => {
  const u = new URL(e.request.url);
  if (u.origin !== location.origin || e.request.method !== "GET") return;
  // no-cache: always ask GitHub for the newest copy (GitHub Pages lets phones keep files for 10 minutes)
  e.respondWith(fetch(new Request(e.request.url, { cache: "no-cache", credentials: "same-origin" })).then((r) => { const k = r.clone(); caches.open(C).then((c) => c.put(e.request, k)); return r; })
    .catch(() => caches.match(e.request).then((m) => m || caches.match("index.html"))));
});
