const V='cpale-v6',CORE=['./','index.html','manifest.json','icon-180.png','icon-192.png','data/catalog.json'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>clients.claim())));
// Receive silent pre-cache list from app and cache in background
self.addEventListener('message',e=>{
  if(e.data&&e.data.type==='PRECACHE_URLS'&&Array.isArray(e.data.urls)){
    e.waitUntil(caches.open(V).then(async c=>{
      for(const u of e.data.urls){
        try{
          const hit=await c.match(u);
          if(!hit){const r=await fetch(u);if(r.ok)await c.put(u,r.clone())}
        }catch(err){}
      }
    }));
  }
});
// Network first so new questions show up; falls back to the saved copy when offline.
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET'||new URL(e.request.url).origin!==location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();caches.open(V).then(x=>x.put(e.request,c));}return r}).catch(()=>caches.match(e.request)));
});
