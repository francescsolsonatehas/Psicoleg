/* Calma't ara: respiració guiada (inspira 4 s, expira 6 s) i grounding 5-4-3-2-1, en una sola pàgina. */
(function(){
  var __=PSI.t;
  function $(id){return document.getElementById(id)}
  if(!navigator.onLine||/[?&]offline=1/.test(location.search))$('c-offline').hidden=false; /* hi arribes des del mode sense connexió */
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var circle=$('c-circle'),txt=$('c-text'),live=$('c-live'),btn=$('c-btn'),run=false,timer=null;
  var PH=[['inhale',__('Inspira'),4],['exhale',__('Expira'),6]];
  /* Guia per veu i vibració: js/veu.js */
  var V=window.PSI_VEU||{say:function(){},buzz:function(){},stop:function(){}};
  function cue(p){V.say(p[1]);V.buzz(p[0]==='inhale'?[220]:[70,110,70])}
  function quiet(){V.stop()}
  function step(i){
    if(!run)return;
    var p=PH[i%2];
    circle.style.transitionDuration=(reduce?0:p[2])+'s';
    circle.className='breath-circle '+p[0];
    txt.textContent=p[1];live.textContent=p[1]+' ('+p[2]+' s)';cue(p);
    timer=setTimeout(function(){step(i+1)},p[2]*1000);
  }
  function toggle(){
    run=!run;
    if(run){btn.textContent=__('Aturar');step(0);var b=circle.getBoundingClientRect();if(b.top<0||b.bottom>innerHeight-90)circle.scrollIntoView({block:'center',behavior:reduce?'auto':'smooth'})}
    else{clearTimeout(timer);quiet();btn.textContent=__('Començar');circle.className='breath-circle';txt.textContent=__('Molt bé');live.textContent=__('Has acabat. Com et sents?')}
  }
  btn.addEventListener('click',toggle);
  circle.style.cursor='pointer';circle.addEventListener('click',toggle); /* tocar el cercle també comença o atura */
  /* Els mateixos passos que el grounding de la pàgina Eines */
  var G=[
    [__('5 coses que veus'),__('Mira al teu voltant i anomena cinc coses que veus. Fixa\'t en colors i formes.')],
    [__('4 coses que pots tocar'),__('Nota la roba, el terra, una taula... Descriu com són al tacte.')],
    [__('3 coses que sents (sons)'),__('Escolta amb atenció. Hi ha sons llunyans? I de propers?')],
    [__('2 coses que olores'),__('Respira i busca dues olors, o recorda-ne alguna que t\'agradi.')],
    [__('1 cosa que pots tastar'),__('Fixa\'t en el gust que tens a la boca o pensa en un gust agradable.')],
    [__('Respira i torna al present'),__('Fes tres respiracions lentes. Ho has fet molt bé.')]
  ],gi=0,said=false;
  function show(){
    $('c-g-title').textContent=G[gi][0];$('c-g-text').textContent=G[gi][1];
    $('c-g-bar').style.width=((gi+1)/G.length*100)+'%';
    $('c-g-prev').disabled=gi===0;$('c-g-next').disabled=gi===G.length-1;
    if(said)V.say(G[gi][0]+'. '+G[gi][1]);said=true;
  }
  $('c-g-next').addEventListener('click',function(){if(gi<G.length-1){gi++;show()}});
  $('c-g-prev').addEventListener('click',function(){if(gi>0){gi--;show()}});
  show();
})();
