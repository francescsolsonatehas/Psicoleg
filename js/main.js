(function(){
  var root=document.documentElement;
  function save(k,v){try{localStorage.setItem(k,v)}catch(e){}}
  document.getElementById('theme').addEventListener('click',function(){
    var next=root.getAttribute('data-theme')==='dark'?'light':'dark';
    root.setAttribute('data-theme',next);save('psi-theme',next);
  });
  var fs=parseFloat(getComputedStyle(root).getPropertyValue('--fs'))||1;
  function setFs(v){fs=Math.min(1.4,Math.max(.85,v));root.style.setProperty('--fs',fs);save('psi-fs',fs)}
  document.getElementById('fs-up').addEventListener('click',function(){setFs(fs+.1)});
  document.getElementById('fs-down').addEventListener('click',function(){setFs(fs-.1)});
  var btn=document.getElementById('menu-btn'),menu=document.getElementById('menu');
  /* Menú del mòbil: Esc o un toc fora el tanquen. Els enllaços van abans del botó a l'ordre de la pàgina, així que
     si s'obre amb el teclat el focus hi entra. Esc no s'atura: també compta per a la sortida ràpida (Esc dues vegades). */
  function setMenu(o){menu.classList.toggle('open',o);btn.setAttribute('aria-expanded',o)}
  btn.addEventListener('click',function(e){
    var o=!menu.classList.contains('open');setMenu(o);
    if(o&&e.detail===0){var a=menu.querySelector('a');if(a)a.focus()}
  });
  document.addEventListener('keydown',function(e){
    if(e.key!=='Escape'||!menu.classList.contains('open'))return;
    var inside=menu.contains(document.activeElement);setMenu(false);if(inside)btn.focus();
  });
  /* Un toc fora només tanca el menú (no obre el que hi ha a sota), excepte a la barra d'ajuda urgent i a la sortida
     ràpida, que han de funcionar sempre al primer toc. */
  document.addEventListener('click',function(e){
    if(!menu.classList.contains('open')||menu.contains(e.target)||btn.contains(e.target))return;
    setMenu(false);
    if(!(e.target.closest&&e.target.closest('.sos,.qe'))){e.preventDefault();e.stopPropagation()}
  },true);
  [].forEach.call(document.querySelectorAll('[data-print]'),function(b){b.addEventListener('click',function(){window.print()})});
})();
/* Aplicació instal·lable i fora de línia (només en https o en local) */
(function(){
  var me=document.currentScript;
  if(!me||!('serviceWorker' in navigator))return;
  if(location.protocol!=='https:'&&location.hostname!=='localhost'&&location.hostname!=='127.0.0.1')return;
  var sw=new URL('../sw.js',me.src).href;
  window.addEventListener('load',function(){navigator.serviceWorker.register(sw).catch(function(){})});
})();
