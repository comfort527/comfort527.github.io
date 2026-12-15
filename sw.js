// 工作系統（入口頁）離線快取
// 只處理入口頁自己的檔案：/、/index.html、/manifest.webmanifest、/assets/。
// 各工具（/road-table-editor/ 等）與雲端連線一律不經過這裡，維持各工具原本的行為與快取。
const VERSION = 'portal-v3';
const CORE = ['/', '/manifest.webmanifest', '/assets/hero.jpg', '/assets/hero-m.jpg', '/assets/app-192.png',
  '/assets/icon-road.png', '/assets/icon-duty.png', '/assets/icon-survey.png', '/assets/icon-guard.png', '/assets/icon-overseas.png'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => Promise.all(CORE.map(u => c.add(new Request(u, { cache: 'reload' })).catch(() => {})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('portal-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
const isShell = p => p === '/' || p === '/index.html';
const isAsset = p => p === '/manifest.webmanifest' || p.startsWith('/assets/');
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  const p = url.pathname;
  if (isShell(p)) {
    // 入口頁：網路優先（有網路就是最新版），6 秒沒回應或離線才用快取
    e.respondWith((async () => {
      const c = await caches.open(VERSION);
      try {
        const res = await Promise.race([fetch(req, { cache: 'no-store' }), new Promise((_, no) => setTimeout(() => no(new Error('timeout')), 6000))]);
        if (res.ok) c.put('/', res.clone());
        return res;
      } catch (err) {
        return (await c.match('/')) || new Response('<meta charset="utf-8"><p style="font:18px sans-serif;padding:24px">目前沒有網路，請連上網路後再打開一次。</p>', { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' } });
      }
    })());
  } else if (isAsset(p)) {
    // 圖片、manifest：快取優先，背景更新
    e.respondWith((async () => {
      const c = await caches.open(VERSION), hit = await c.match(req, { ignoreSearch: true });
      const net = fetch(req).then(res => { if (res.ok) c.put(req, res.clone()); return res; }).catch(() => null);
      return hit || (await net) || new Response('', { status: 504 });
    })());
  }
  // 其他路徑（四個工具）：不攔截
});
