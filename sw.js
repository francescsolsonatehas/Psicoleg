/* Generat per build/build.py: no l'editis a mà. Fa que les pàgines clau funcionin sense connexió.
   Pàgines: primer la xarxa i, si no n'hi ha, la còpia desada (o «Calma't ara»). Fitxers amb ?v=: de la memòria cau.
   Les pàgines de temes sensibles no es desen. */
var CACHE='psicoleg-41eace2d7e';
var PRECACHE=["index.html", "calma.html", "calma-facil.html", "ajuda.html", "professional.html", "es/index.html", "es/calma.html", "es/calma-facil.html", "es/ajuda.html", "es/professional.html", "en/index.html", "en/calma.html", "en/calma-facil.html", "en/ajuda.html", "en/professional.html", "css/style.css?v=20bbd797", "js/i18n.js?v=35ff69a5", "js/main.js?v=1bba6580", "js/lectura.js?v=c0c0585c", "js/sortida.js?v=351b6b8c", "js/veu.js?v=5314eb8a", "js/calma.js?v=f75f8a77", "js/lang/es.js?v=e2f80c4b", "js/lang/en.js?v=599252a2", "img/favicon.svg", "img/favicon-32.png", "fonts/inter-latin.woff2", "fonts/poppins-700-latin.woff2", "fonts/poppins-600-latin.woff2", "manifest.webmanifest"];
var NO_CACHE=["ajuda-facil.html", "ajuda.html", "en/ajuda-facil.html", "en/ajuda.html", "en/joves.html", "en/pla-seguretat-facil.html", "en/pla-seguretat.html", "en/situacio-violencia-masclista.html", "en/trastorns/autolesions-suicidi.html", "en/trastorns/estres-posttraumatic.html", "en/trastorns/tept-complex.html", "es/ajuda-facil.html", "es/ajuda.html", "es/joves.html", "es/pla-seguretat-facil.html", "es/pla-seguretat.html", "es/situacio-violencia-masclista.html", "es/trastorns/autolesions-suicidi.html", "es/trastorns/estres-posttraumatic.html", "es/trastorns/tept-complex.html", "joves.html", "pla-seguretat-facil.html", "pla-seguretat.html", "situacio-violencia-masclista.html", "trastorns/autolesions-suicidi.html", "trastorns/estres-posttraumatic.html", "trastorns/tept-complex.html"];
self.addEventListener('install',function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(PRECACHE)}).then(function(){return self.skipWaiting()}))});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k.indexOf('psicoleg-')===0&&k!==CACHE}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}))});
function rel(u){return u.slice(self.registration.scope.length)}
self.addEventListener('fetch',function(e){
  var r=e.request;if(r.method!=='GET')return;
  var u=new URL(r.url);if(u.origin!==location.origin||r.url.indexOf(self.registration.scope)!==0)return;
  var path=rel(u.origin+u.pathname);
  if(r.mode==='navigate'){
    var sensitive=NO_CACHE.indexOf(path)>=0;
    e.respondWith(fetch(r).then(function(res){
      if(res.ok&&!sensitive){var cp=res.clone();caches.open(CACHE).then(function(c){c.put(r,cp)})}
      return res;
    }).catch(function(){
      var lang=/^(es|en)\//.test(path)?path.slice(0,3):'';
      var idx=(path===''||/\/$/.test(path))?path+'index.html':null;
      var calma=lang+'calma.html';
      return caches.match(r,{ignoreSearch:true}).then(function(m){return m||(idx&&caches.match(idx))}).then(function(m){
        if(m)return m;
        if(path===calma)return new Response('Sense connexió / Sin conexión / Offline: 112 · 024',{headers:{'Content-Type':'text/plain; charset=utf-8'}});
        return Response.redirect(self.registration.scope+calma+'?offline=1',302);
      });
    }));
    return;
  }
  e.respondWith(caches.match(r).then(function(m){
    return m||fetch(r).then(function(res){
      if(res.ok&&u.search.indexOf('v=')>=0){var cp=res.clone();caches.open(CACHE).then(function(c){c.put(r,cp)})}
      return res;
    });
  }));
});
