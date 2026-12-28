/* Pràctiques guiades de mindfulness.html. Cada pràctica és una llista <li data-s="segons"> a l'HTML: així es tradueix com la resta
   de la pàgina i es pot llegir sense JavaScript. Opcions: guia per veu (js/veu.js) i campana (preferència a «psi-pract-opts»).
   El temps es compta amb el rellotge, no amb el nombre de tics, perquè el navegador alenteix els temporitzadors en segon pla. */
(function(){
  var __=PSI.t,_f=PSI.f,V=window.PSI_VEU;
  var OK='psi-pract-opts',opt={};
  try{opt=JSON.parse(localStorage.getItem(OK))||{}}catch(e){}
  var bells=[].slice.call(document.querySelectorAll('input.pr-bell'));
  function syncBell(){bells.forEach(function(c){c.checked=opt.bell!==false})}
  bells.forEach(function(c){c.addEventListener('change',function(){opt.bell=c.checked;try{localStorage.setItem(OK,JSON.stringify(opt))}catch(e){}syncBell()})});
  syncBell();

  var AC=null;
  function bell(){
    if(opt.bell===false)return;
    try{
      var C=window.AudioContext||window.webkitAudioContext;if(!C)return;
      AC=AC||new C();if(AC.state==='suspended')AC.resume();
      var t=AC.currentTime;
      [[528,.22],[1056,.06],[1584,.03]].forEach(function(p){
        var o=AC.createOscillator(),g=AC.createGain();o.type='sine';o.frequency.value=p[0];
        g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(p[1],t+.02);g.gain.exponentialRampToValueAtTime(.0001,t+3.5);
        o.connect(g);g.connect(AC.destination);o.start(t);o.stop(t+3.6);
      });
    }catch(e){}
  }

  /* Pantalla encesa mentre dura la pràctica, si el navegador ho permet. */
  var lock=null;
  function wake(on){
    try{
      if(on&&!lock&&navigator.wakeLock)navigator.wakeLock.request('screen').then(function(l){lock=l;l.addEventListener('release',function(){lock=null})},function(){});
      else if(!on&&lock){lock.release();lock=null}
    }catch(e){}
  }
  function mmss(s){s=Math.max(0,Math.ceil(s));return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}

  var cur=null;
  document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible'&&cur&&cur.st.run)wake(true)});

  [].forEach.call(document.querySelectorAll('.practica'),function(el){
    function q(c){return el.querySelector(c)}
    var lis=[].slice.call(el.querySelectorAll('.pr-steps li'));
    var now=q('.pr-now'),left=q('.pr-left'),bar=q('.pr-bar'),btn=q('.pr-btn'),stop=q('.pr-stop'),end=q('.pr-end'),min=q('.pr-min');
    var idle=now.textContent,st={run:false,i:null},P={st:st},steps=[],total=0,tm=null,sayT=null;
    function build(){
      steps=lis.map(function(li){return {t:li.textContent.replace(/\s+/g,' ').trim(),s:+li.getAttribute('data-s')||0,fill:li.hasAttribute('data-fill')}});
      var fixed=steps.reduce(function(a,x){return a+(x.fill?0:x.s)},0);
      steps.forEach(function(x){if(x.fill)x.s=Math.max(30,(min?+min.value:5)*60-fixed)});
      total=steps.reduce(function(a,x){return a+x.s},0);
    }
    function say(t,delay){clearTimeout(sayT);if(!V)return;if(delay)sayT=setTimeout(function(){V.say(t)},delay);else V.say(t)}
    function show(delay){var x=steps[st.i];now.textContent=x.t;say(x.t,delay)}
    function tick(){
      var t=Date.now();
      while(st.i<steps.length&&t>=st.stepEnd){st.i++;if(st.i<steps.length){st.stepEnd+=steps[st.i].s*1000;show()}}
      if(st.i>=steps.length){finish();return}
      var rem=(st.endAt-t)/1000;
      left.textContent=_f('Queden {0}',[mmss(rem)]);
      bar.style.width=Math.min(100,(1-rem/total)*100)+'%';
    }
    function idleUI(){
      clearInterval(tm);clearTimeout(sayT);st.run=false;st.i=null;wake(false);
      stop.hidden=true;if(min)min.disabled=false;if(cur===P)cur=null;
    }
    function finish(){
      idleUI();bell();if(V)V.buzz([200,100,200]);
      now.textContent=end.textContent;say(end.textContent);
      left.textContent='';bar.style.width='100%';btn.textContent=__('Tornar a començar');
    }
    P.reset=function(){
      idleUI();if(V)V.stop();
      now.textContent=idle;left.textContent='';bar.style.width='0';btn.textContent=__('Començar');
    };
    btn.addEventListener('click',function(){
      var t=Date.now();
      if(st.run){
        clearInterval(tm);clearTimeout(sayT);st.run=false;st.pStep=st.stepEnd-t;st.pEnd=st.endAt-t;wake(false);if(V)V.stop();
        btn.textContent=__('Continuar');left.textContent=__('En pausa');return;
      }
      if(cur&&cur!==P)cur.reset();
      cur=P;
      if(st.i==null){build();st.i=0;st.stepEnd=t+steps[0].s*1000;st.endAt=t+total*1000;bell();show(1500)}
      else{st.stepEnd=t+st.pStep;st.endAt=t+st.pEnd}
      st.run=true;btn.textContent=__('Pausa');stop.hidden=false;if(min)min.disabled=true;
      clearInterval(tm);tm=setInterval(tick,500);wake(true);tick();
    });
    stop.addEventListener('click',P.reset);
  });
  addEventListener('pagehide',function(){if(cur)cur.reset()});
})();
