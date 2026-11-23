/* Sortida ràpida: botó (o Esc dues vegades) que amaga la pàgina i en surt a l'instant, substituint-la a l'historial. */
(function(){
  if(!document.body||!document.body.hasAttribute('data-quick-exit'))return;
  var lang=(document.documentElement.lang||'ca').slice(0,2);
  var T={ca:{btn:'Sortida ràpida',tip:'Surt d\'aquest web a l\'instant. També pots prémer Esc dues vegades.'},
         es:{btn:'Salida rápida',tip:'Sal de esta web al instante. También puedes pulsar Esc dos veces.'},
         en:{btn:'Quick exit',tip:'Leave this website instantly. You can also press Esc twice.'}}[lang]||{btn:'Quick exit',tip:''};
  function go(){
    document.documentElement.style.display='none';
    window.location.replace(window.PSI_QE_URL||'https://www.google.com/');
  }
  var b=document.createElement('button');
  b.type='button';b.className='qe no-print';b.title=T.tip;b.setAttribute('aria-label',T.btn+'. '+T.tip);
  b.innerHTML='<span aria-hidden="true">\u2715</span> '+T.btn;
  b.addEventListener('click',go);
  document.body.appendChild(b);
  /* A pantalles estretes la barra d'ajuda urgent pot ocupar fins a tres línies: el botó se situa just a sobre. */
  function place(){
    var sos=document.querySelector('.sos'),narrow=window.innerWidth<=600;
    b.style.top=narrow?'auto':'';
    b.style.bottom=narrow?((sos?sos.offsetHeight:56)+10)+'px':'';
  }
  place();window.addEventListener('resize',place);
  var last=0;
  document.addEventListener('keydown',function(e){
    if(e.key!=='Escape')return;
    var n=Date.now();if(n-last<1200)go();last=n;
  });
})();
