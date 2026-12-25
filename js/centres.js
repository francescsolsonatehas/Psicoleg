/* Centres a prop teu: cerca per municipi o per ubicació (calculada només al dispositiu) a js/data/centres.js. */
(function(){
  var __=PSI.t,D=window.PSI_CENTRES;
  function $(id){return document.getElementById(id)}
  if(!D||!D.c)return;
  var C=D.c.map(function(r){return {k:r[0],n:r[1],a:r[2],m:r[3],t:r[4],lat:r[5],lon:r[6]}});
  var norm=function(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()};
  var towns={};C.forEach(function(c){if(!c.m)return;var k=norm(c.m);(towns[k]=towns[k]||{name:c.m,pts:[]}).pts.push(c)});
  var names=Object.keys(towns).map(function(k){return towns[k].name}).sort(function(a,b){return a.localeCompare(b,'ca')});
  $('tc-list').innerHTML=names.map(function(n){return '<option value="'+esc(n)+'">'}).join('');
  function esc(s){var d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML}
  function km(a,b){var R=6371,r=Math.PI/180,x=(b.lon-a.lon)*r*Math.cos((a.lat+b.lat)/2*r),y=(b.lat-a.lat)*r;return Math.sqrt(x*x+y*y)*R}
  function fmt(d){return d<1?__('a menys d\'1 km'):PSI.f('a {0} km',[d<10?d.toFixed(1).replace('.',PSI.lang==='en'?'.':','):Math.round(d)])}
  var GROUPS=[
    ['cap',5,__('Centres d\'atenció primària (CAP) més propers'),__('Hi tens el metge de família. Pregunta quin és el teu CAP si no ho saps.')],
    ['ac',3,__('Atenció continuada (urgències que no són greus)'),__('Per a problemes urgents però no greus fora de l\'horari del CAP. Si dubtes, truca abans al 061.')],
    ['csma',3,__('Centres de salut mental d\'adults (CSMA)'),__('S\'hi va amb derivació del CAP. Llista incompleta: pregunta al CAP quin et correspon.')],
    ['csmij',3,__('Centres de salut mental infantil i juvenil (CSMIJ)'),__('S\'hi va amb derivació del pediatre o del CAP. Llista incompleta: pregunta quin et correspon.')]
  ];
  function item(c,town){
    var tel=String(c.t||'').replace(/[^\d+]/g,'');
    return '<li class="tc-item"><div><strong>'+esc(c.n)+'</strong><br><span class="muted">'+esc(c.a)+(c.m?' · '+esc(c.m):'')+(town&&norm(c.m)===town?'':' · '+fmt(c.d))+'</span></div>'
      +'<div class="tc-acts">'+(tel?'<a class="btn btn-outline btn-sm" href="tel:'+tel+'"><span aria-hidden="true">📞 </span>'+esc(c.t)+'<span class="sr-only"> ('+esc(c.n)+')</span></a>':'')
      +'<a class="btn btn-outline btn-sm" href="https://www.openstreetmap.org/?mlat='+c.lat+'&amp;mlon='+c.lon+'#map=17/'+c.lat+'/'+c.lon+'" rel="noopener" target="_blank">'+__('Mapa')+'<span class="sr-only">: '+esc(c.n)+' '+__('(s\'obre en una pestanya nova)')+'</span></a></div></li>';
  }
  /* town: municipi cercat (normalitzat) o res si es fa servir la ubicació. Al municipi es mostren tots els seus CAP. */
  function show(p,label,town){
    var out='<h2 id="tc-res" tabindex="-1">'+esc(PSI.f('Resultats a prop de {0}',[label]))+'</h2><p class="muted">'+__('Distàncies aproximades, en línia recta.')+'</p>';
    GROUPS.forEach(function(g){
      var all=C.filter(function(c){return c.k===g[0]}).map(function(c){c.d=km(p,c);return c}).sort(function(a,b){return a.d-b.d}),list=all.slice(0,g[1]);
      if(town&&g[0]==='cap'){
        var inT=all.filter(function(c){return norm(c.m)===town});
        list=inT.length>=3?inT.slice(0,12):inT.concat(all.filter(function(c){return norm(c.m)!==town}).slice(0,g[1]-inT.length));
      }
      out+='<h3>'+esc(g[2])+'</h3><p class="muted tc-note">'+esc(g[3])+'</p>';
      if(g[0].indexOf('csm')===0&&list[0]&&list[0].d>20)out+='<p class="tc-note"><strong>'+__('El més proper de la llista és lluny: segurament n\'hi ha un de més a prop que no hi surt. Pregunta al teu CAP quin et correspon.')+'</strong></p>';
      out+=list.length?'<ul class="tc-list">'+list.map(function(c){return item(c,town)}).join('')+'</ul>':'<p class="muted">'+__('No n\'hi ha cap a les dades.')+'</p>';
    });
    $('tc-out').innerHTML=out;$('tc-msg').textContent='';
    var h=$('tc-res');h.focus({preventScroll:true});h.scrollIntoView({block:'start'});
  }
  function med(a){a=a.slice().sort(function(x,y){return x-y});var m=a.length>>1;return a.length%2?a[m]:(a[m-1]+a[m])/2}
  function centroid(t){return {lat:med(t.pts.map(function(c){return c.lat})),lon:med(t.pts.map(function(c){return c.lon}))}}
  $('tc-form').addEventListener('submit',function(ev){
    ev.preventDefault();
    var q=norm($('tc-q').value);if(!q){$('tc-msg').textContent=__('Escriu el nom del teu municipi.');return}
    var t=towns[q];
    if(!t){var ks=Object.keys(towns).filter(function(k){return k.indexOf(q)===0||k.indexOf(' '+q)>=0});if(ks.length===1)t=towns[ks[0]]}
    if(!t){$('tc-out').innerHTML='';$('tc-msg').textContent=__('No trobem aquest municipi a les dades. Prova amb el municipi més proper que tingui CAP, o fes servir la teva ubicació.');return}
    $('tc-q').value=t.name;show(centroid(t),t.name,norm(t.name));
  });
  if('geolocation' in navigator){
    var g=$('tc-geo');g.hidden=false;
    g.addEventListener('click',function(){
      $('tc-msg').textContent=__('Buscant la teva ubicació...');
      navigator.geolocation.getCurrentPosition(function(pos){show({lat:pos.coords.latitude,lon:pos.coords.longitude},__('la teva ubicació'))},
        function(){$('tc-msg').textContent=__('No hem pogut obtenir la ubicació. Escriu el teu municipi.')},{maximumAge:600000,timeout:15000});
    });
  }
})();
