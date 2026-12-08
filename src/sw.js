/* PyZero service worker: makes the course work offline after the first visit.
   The site itself is fetched network-first (so updates appear right away) and cached as a fallback.
   The Python runtime, editor library and fonts come from CDNs and are cached on first use. */
const VERSION = "__VERSION__";
const CACHE = "pyzero-" + VERSION;
const CORE = ["./", "./index.html", "./worker.js", "./manifest.webmanifest", "./icon-192.png", "./icon-512.png", "./favicon.svg"];
const CDN = ["cdn.jsdelivr.net", "cdnjs.cloudflare.com", "fonts.googleapis.com", "fonts.gstatic.com"];

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE).then((c) => c.addAll(CORE)).catch(() => {}).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith("pyzero-") && k !== CACHE && !k.startsWith("pyzero-cdn")).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);

  if (CDN.includes(url.hostname)) {
    // Versioned CDN files never change: cache first, network on a miss.
    event.respondWith(
      caches.open("pyzero-cdn").then((c) =>
        c.match(req).then((hit) => hit || fetch(req).then((res) => {
          if (res.ok || res.type === "opaque") c.put(req, res.clone());
          return res;
        }))
      )
    );
    return;
  }

  if (url.origin === self.location.origin) {
    // Our own files: network first so a new upload shows immediately, cache when offline.
    event.respondWith(
      fetch(req).then((res) => {
        if (res.ok) caches.open(CACHE).then((c) => c.put(req, res.clone()));
        return res;
      }).catch(() => caches.match(req).then((hit) => hit || caches.match("./index.html")))
    );
  }
});
