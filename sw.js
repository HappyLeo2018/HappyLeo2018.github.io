/* 最小 Service Worker：仅为满足“可安装”条件，不缓存内容，保证每次打开都是最新版 */
self.addEventListener('install', function(){ self.skipWaiting(); });
self.addEventListener('activate', function(e){ e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', function(){ /* 走网络，不拦截 */ });
