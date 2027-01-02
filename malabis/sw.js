/* 02/01: تبدّل لـ /sw.js (واحد للموقع كامل) ← هادا ينحّي روحو */
self.addEventListener("install",function(){self.skipWaiting()});
self.addEventListener("activate",function(e){e.waitUntil(self.registration.unregister())});
