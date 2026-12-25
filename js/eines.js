(function(){
  var __=PSI.t,_f=PSI.f;
  function $(id){return document.getElementById(id)}
  function load(k){try{return JSON.parse(localStorage.getItem(k))||[]}catch(e){return[]}}
  function store(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
  function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
  function fmt(t){return new Date(t).toLocaleString(PSI.locale,{day:'2-digit',month:'short',hour:'2-digit',minute:'2-digit'})}
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var V=window.PSI_VEU||{say:function(){},buzz:function(){},stop:function(){}}; /* guia per veu: js/veu.js */

  /* Respiració */
  var bTimer=null,running=false;
  var circle=$('b-circle'),bText=$('b-text'),bLive=$('b-live'),bBtn=$('b-btn');
  function breathe(){
    var p=$('b-mode').value.split(',').map(Number);
    var phases=[['inhale',__('Inspira'),p[0]],['hold',__('Aguanta'),p[1]],['exhale',__('Expira'),p[2]],['hold',__('Aguanta'),p[3]]].filter(function(x){return x[2]>0});
    var i=0;
    function next(){
      if(!running)return;
      var ph=phases[i%phases.length];i++;
      circle.style.transitionDuration=(reduce?0:ph[2])+'s';
      circle.className='breath-circle '+ph[0];
      bText.textContent=ph[1];bLive.textContent=ph[1]+' ('+ph[2]+' s)';
      V.say(ph[1]);V.buzz(ph[0]==='inhale'?[220]:ph[0]==='exhale'?[70,110,70]:[40]);
      bTimer=setTimeout(next,ph[2]*1000);
    }
    next();
  }
  bBtn.addEventListener('click',function(){
    running=!running;
    if(running){bBtn.textContent=__('Aturar');breathe()}
    else{clearTimeout(bTimer);V.stop();bBtn.textContent=__('Començar');circle.className='breath-circle';bText.textContent=__('Molt bé');bLive.textContent=__('Has acabat. Com et sents?')}
  });

  /* Pas a pas genèric */
  function stepper(steps,o){
    var i=0,said=false;
    function show(){
      var s=steps[i];$(o.t).textContent=s[0];$(o.x).textContent=s[1];
      if(said)V.say(s[0]+'. '+s[1]);said=true;
      $(o.b).style.width=((i+1)/steps.length*100)+'%';
    }
    return {show:show,next:function(){if(i<steps.length-1){i++;show()}},prev:function(){if(i>0){i--;show()}},
            reset:function(){i=0},at:function(){return i},len:steps.length};
  }
  var gs=stepper([
    [__('5 coses que veus'),__('Mira al teu voltant i anomena cinc coses que veus. Fixa\'t en colors i formes.')],
    [__('4 coses que pots tocar'),__('Nota la roba, el terra, una taula... Descriu com són al tacte.')],
    [__('3 coses que sents (sons)'),__('Escolta amb atenció. Hi ha sons llunyans? I de propers?')],
    [__('2 coses que olores'),__('Respira i busca dues olors, o recorda-ne alguna que t\'agradi.')],
    [__('1 cosa que pots tastar'),__('Fixa\'t en el gust que tens a la boca o pensa en un gust agradable.')],
    [__('Respira i torna al present'),__('Fes tres respiracions lentes. Ho has fet molt bé.')]
  ],{t:'g-title',x:'g-text',b:'g-bar'});
  gs.show();
  $('g-next').addEventListener('click',gs.next);$('g-prev').addEventListener('click',gs.prev);

  var rs=[__('Mans i avantbraços'),__('Braços i bíceps'),__('Front i cara'),__('Mandíbula i coll'),__('Espatlles'),__('Pit i esquena'),__('Abdomen'),__('Cuixes'),__('Panxells i peus')];
  var rTimer=null,ri=0,rRun=false;
  var rb=$('r-btn');
  function setR(t,x,pct,speak){$('r-title').textContent=t;$('r-text').textContent=x;$('r-bar').style.width=pct+'%';if(speak)V.say(t+'. '+x)}
  function rStep(){
    if(!rRun)return;
    if(ri>=rs.length){setR(__('Fet'),__('Nota la calma al cos. Respira tranquil·lament.'),100,true);rRun=false;rb.textContent=__('Tornar a començar');ri=0;return}
    var pct=(ri+1)/rs.length*100;
    setR(rs[ri],__('Tensa durant 5 segons...'),pct,true);
    rTimer=setTimeout(function(){
      if(!rRun)return;
      setR(rs[ri],__('Deixa anar durant 10 segons. Nota la diferència.'),pct,true);
      rTimer=setTimeout(function(){ri++;rStep()},10000);
    },5000);
  }
  rb.addEventListener('click',function(){
    rRun=!rRun;
    if(rRun){rb.textContent=__('Aturar');rStep()}
    else{clearTimeout(rTimer);V.stop();rb.textContent=__('Continuar');setR(__('En pausa'),__('Prem continuar quan vulguis.'),(ri/rs.length)*100)}
  });

  /* Registre d'ànim */
  var KEY='psi-mood',val=0,emojis=['','😞','🙁','😐','🙂','😄'];
  var moodBtns=[].slice.call(document.querySelectorAll('.mood-row button'));
  moodBtns.forEach(function(b){b.addEventListener('click',function(){
    val=+b.dataset.v;moodBtns.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
  })});
  function renderMood(){
    var d=load(KEY),sp=$('m-spark'),lg=$('m-log');
    sp.innerHTML=d.slice(-30).map(function(m){return '<span style="height:'+(m.v*20)+'%" title="'+m.v+'/5"></span>'}).join('');
    lg.innerHTML=d.slice().reverse().slice(0,15).map(function(m){
      return '<li><span class="when">'+fmt(m.t)+'</span><span>'+emojis[m.v]+' '+esc(m.n||'')+'</span></li>'}).join('')||__('<li class="muted">Encara no hi ha registres.</li>');
  }
  $('m-save').addEventListener('click',function(){
    if(!val){alert(__('Escull primer com et sents.'));return}
    var d=load(KEY);d.push({t:Date.now(),v:val,n:$('m-note').value.slice(0,200)});store(KEY,d);
    $('m-note').value='';val=0;moodBtns.forEach(function(x){x.setAttribute('aria-pressed','false')});renderMood();
  });
  $('m-clear').addEventListener('click',function(){if(confirm(__('Vols esborrar tots els registres d\'ànim?'))){store(KEY,[]);renderMood()}});
  $('m-export').addEventListener('click',function(){
    var d=load(KEY),csv='data,valor,nota\n'+d.map(function(m){return new Date(m.t).toISOString()+','+m.v+',"'+(m.n||'').replace(/"/g,'""')+'"'}).join('\n');
    var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='registre-anim.csv';a.click();
  });
  renderMood();

  /* Diari de pensaments */
  var TK='psi-thoughts',fields=['sit','th','em','for','ag','alt'],labels=[__('Situació'),__('Pensament'),__('Emoció'),__('A favor'),__('En contra'),__('Alternatiu')];
  function renderT(){
    var d=load(TK);
    $('t-log').innerHTML=d.slice().reverse().slice(0,10).map(function(x){
      return '<li><span class="when">'+fmt(x.t)+'</span><span>'+fields.map(function(f,i){return x[f]?'<b>'+labels[i]+':</b> '+esc(x[f]):''}).filter(Boolean).join('<br>')+'</span></li>'}).join('')||__('<li class="muted">Encara no hi ha entrades.</li>');
  }
  $('t-save').addEventListener('click',function(){
    var e={t:Date.now()},any=false;
    fields.forEach(function(f){var v=$('t-'+f).value.trim().slice(0,1000);e[f]=v;if(v)any=true});
    if(!any)return;
    var d=load(TK);d.push(e);store(TK,d);fields.forEach(function(f){$('t-'+f).value=''});renderT();
  });
  $('t-clear').addEventListener('click',function(){if(confirm(__('Vols esborrar totes les entrades del diari?'))){store(TK,[]);renderT()}});
  renderT();
})();
