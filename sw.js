/* 🌐 sw واحد للموقع كامل (scope /)، 02/01.
   🗄️ 02/01 صبحي «الكتالوج يتخبّى في التيليفون»: الصفحة + التصاور يجيو من التيليفون فالحين، والجديد يتجاب في الخلفية.
   الصفحة والستوك (vb.json/v.json): الأنترنت أولا (الأسعار لازم صحاح)، ما جاوبش ← النسخة المخبية.
   الفيديوهات ما نمسوهمش (التيليفون يخبّيهم وحدو: cache-control عام على R2). */
var V = "kz-3", PAGE = V + "-page", IMG = V + "-img";
self.addEventListener("install", function () { self.skipWaiting() });
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (K) {
    return Promise.all(K.filter(function (k) { return k.indexOf(V) !== 0 }).map(function (k) { return caches.delete(k) }))
  }).then(function () { return self.clients.claim() }))
});
function net(req, c, ms) {          // الأنترنت أولا، فات الوقت ولا طاح ← المخبية
  return caches.open(c).then(function (C) {
    return new Promise(function (ok) {
      var fini = 0, t = setTimeout(function () { C.match(req, { ignoreVary: true }).then(function (r) { if (r && !fini) { fini = 1; ok(r) } }) }, ms);
      fetch(req).then(function (r) {
        if (r && r.ok) C.put(req, r.clone());
        if (!fini) { fini = 1; clearTimeout(t); ok(r) }
      }).catch(function () {
        C.match(req, { ignoreVary: true }).then(function (r) { if (!fini) { fini = 1; clearTimeout(t); ok(r || Response.error()) } })
      })
    })
  })
}
function swr(req, c) {              // المخبية فالحين + نجدّدو في الخلفية
  return caches.open(c).then(function (C) {
    return C.match(req).then(function (r) {
      var f = fetch(req).then(function (n) { if (n && n.ok) C.put(req, n.clone()); return n }).catch(function () { return r });
      return r || f
    })
  })
}
function first(req, c) {            // اسم فيه hash ← ما يتبدّلش
  return caches.open(c).then(function (C) {
    return C.match(req).then(function (r) {
      return r || fetch(req).then(function (n) { if (n && n.ok) { C.put(req, n.clone()); trim(C) } return n })
    })
  })
}
var TR = 0;
function trim(C) { if (++TR % 40) return; C.keys().then(function (K) { for (var i = 0; i < K.length - 800; i++) C.delete(K[i]) }) }
self.addEventListener("fetch", function (e) {
  var q = e.request;
  if (q.method !== "GET") return;
  var u = new URL(q.url);
  if (u.hostname === "v.oulmigros.com" || q.headers.has("range")) return;
  if (u.origin === location.origin) {
    // 🔀 02/01 صبحي «الانتقال بيناتهم يكون خفيف»: الصفحات (الأبواب، الأحذية، الملابس) من التيليفون فالحين + تتجدّد في الخلفية
    if (/\/$|\.html$/.test(u.pathname)) return e.respondWith(swr(new Request(u.origin + u.pathname), PAGE));
    if (/\/d\.json$/.test(u.pathname)) return e.respondWith(swr(q, PAGE));
    if (/\/i\/[^/]+\.webp$/.test(u.pathname) && u.search) return e.respondWith(first(q, IMG));
    return;
  }
  if (/pythonanywhere\.com$/.test(u.hostname)) {
    if (/\/(vb|v)\.json$/.test(u.pathname)) return e.respondWith(net(q, PAGE, 4000));
    if (/\/(vb|v)\/img\//.test(u.pathname)) return e.respondWith(swr(q, IMG));
  }
});
