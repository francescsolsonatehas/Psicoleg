(function(){
  var __=PSI.t,_f=PSI.f;
  function $(id){return document.getElementById(id)}
  var C=window.PSI_CRIB,OPTS=C.OPTS,TESTS=C.TESTS,FREQ=C.FREQ,DEGR=C.DEGR,CBI=C.CBI,NOTES=C.NOTES;
  var cur='phq',form=$('s-form'),res=$('s-result');
  function setTabs(){['phq','gad','cbi'].forEach(function(k){$('tab-'+k).setAttribute('aria-pressed',cur===k)})}
  function renderQ(){
    var t=TESTS[cur];$('s-cbi-box').hidden=true;$('s-intro').textContent=t.intro;res.className='result';res.innerHTML='';
    form.innerHTML=t.items.map(function(q,i){
      return '<fieldset class="q"><legend>'+(i+1)+'. '+q+'</legend><div class="opts">'+
        OPTS.map(function(o,v){return '<label><input type="radio" name="q'+i+'" value="'+v+'"> '+o+'</label>'}).join('')+'</div></fieldset>'}).join('');
    setTabs();
  }

  var cbiAns={};
  function cbiSections(){var wc=$('s-cbi-cl').checked;return CBI.filter(function(x){return x.id!=='c'||wc})}
  function drawCbi(){
    var h='';
    cbiSections().forEach(function(sec){
      h+='<h2 class="cbi-h" style="margin:26px 0 6px">'+sec.name+'</h2><p class="muted">'+sec.def+'</p>';
      sec.items.forEach(function(it,i){
        var deg=PSI.lang==='en'&&it[1]&&it[1].indexOf('d')>-1,labels=deg?DEGR:FREQ,nm='c'+sec.id+i;
        h+='<fieldset class="q"><legend>'+(i+1)+'. '+it[0]+'</legend><div class="opts">'+
          labels.map(function(o,v){return '<label><input type="radio" name="'+nm+'" value="'+v+'"'+(cbiAns[nm]===String(v)?' checked':'')+'> '+o+'</label>'}).join('')+'</div></fieldset>';
      });
    });
    form.innerHTML=h;res.className='result';res.innerHTML='';
  }
  function renderCbi(){
    cbiAns={};$('s-cbi-box').hidden=false;
    $('s-cbi-note').innerHTML=(NOTES[PSI.lang]||NOTES.ca)+' '+__('Només la versió en castellà està validada a Espanya. La catalana és una traducció d\'aquest web sense validar, i l\'anglesa és el text original dels autors, validat amb mostres daneses.');
    $('s-intro').textContent=__('Respon pensant en com et sents habitualment. Les dues primeres parts són per a tothom; la tercera només si treballes amb persones.');
    drawCbi();setTabs();
  }
  form.addEventListener('change',function(e){if(cur==='cbi'&&e.target&&e.target.name)cbiAns[e.target.name]=e.target.value});
  $('s-cbi-cl').addEventListener('change',function(){if(cur==='cbi')drawCbi()});
  function calcCbi(){
    var vals={};
    cbiSections().forEach(function(sec){
      vals[sec.id]=sec.items.map(function(_,i){var c=form.querySelector('input[name="c'+sec.id+i+'"]:checked');return c?c.value:null});
    });
    var r=C.scoreCbi(vals),miss=r.missing,out=r.scales.map(function(s){return {sec:{name:s.name},score:s.score,id:s.id}});
    if(miss){res.className='result show';res.innerHTML='<div class="notice">'+_f('Falten {0} pregunta(es) per respondre.',[miss])+'</div>';return}
    var h='<div class="card"><h2>'+__('Resultat del CBI')+'</h2>'+out.map(function(o){
      var r=Math.round(o.score);
      return '<div class="cbi-res" style="margin:18px 0"><div><strong>'+o.sec.name+'</strong>: '+_f('{0} de 100',[r])+'</div><div class="progress" role="img" aria-label="'+_f('{0} de 100',[r])+'"><i style="width:'+o.score+'%"></i></div><p class="muted" style="margin:0">'+(o.score>=50?__('50 o més: un grau alt d\'esgotament segons el criteri dels autors.'):__('Per sota de 50.'))+'</p></div>';
    }).join('')+'<p>'+__('Com més alta és la puntuació (de 0 a 100), més esgotament. Als estudis dels autors, un grau alt d\'esgotament es va definir com 50 punts o més. És un criteri de recerca, no un punt de tall clínic ni un diagnòstic.')+'</p><p class="muted">'+__('Aquest resultat és orientatiu i no és un diagnòstic.')+'</p></div>';
    h+=__('<div class="notice soft"><strong>Si t\'ho estàs passant molt malament</strong>Pots parlar-ne amb el teu metge o amb un psicòleg. Si penses a fer-te mal, truca ara al <a href="tel:024"><b>024</b></a> (gratuït, 24 h) o al <a href="tel:112"><b>112</b></a>.</div>');
    h+=__('<div class="btn-row"><a class="btn btn-primary" href="trastorns/burnout.html">Llegir la fitxa de burnout</a><a class="btn btn-outline" href="professional.html">Parlar amb un professional</a><a class="btn btn-outline" href="ajuda.html">Trobar ajuda</a></div>');
    h+=saveBtn();
    res.className='result show';res.innerHTML=h;
    pending={k:'cbi',s:out.reduce(function(o,x){o[x.id]=Math.round(x.score);return o},{})};
    res.scrollIntoView({behavior:'smooth',block:'start'});
  }

  /* ---------- Historial (opcional): només la puntuació, mai les respostes, i només en aquest navegador ---------- */
  var HK='psi-screen',pending=null,NAMES={phq:'PHQ-9',gad:'GAD-7',cbi:'CBI'};
  function load(){try{var v=JSON.parse(localStorage.getItem(HK));return Array.isArray(v)?v:[]}catch(e){return[]}}
  function store(v){try{localStorage.setItem(HK,JSON.stringify(v))}catch(e){}}
  function esc(s){var d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML}
  function dt(t){return new Date(t).toLocaleDateString(PSI.locale,{day:'2-digit',month:'2-digit',year:'numeric'})}
  function saveBtn(){return '<div class="btn-row" style="margin-top:10px"><button type="button" class="btn btn-outline btn-sm" id="s-save">'+esc(__('Desar el resultat al meu navegador'))+'</button></div><p class="muted" style="font-size:.88rem">'+esc(__('Opcional. Es guarda només la puntuació, no les respostes, i només en aquest navegador. Ho pots esborrar quan vulguis.'))+'</p>'}
  function label(x){
    if(x.k==='cbi')return CBI.filter(function(sc){return x.s&&x.s[sc.id]!=null}).map(function(sc){return sc.name+': '+x.s[sc.id]}).join(' · ');
    var b=TESTS[x.k]&&TESTS[x.k].bands[x.b];return _f('Puntuació: {0}',[x.s])+(b?' · '+b[1]:'');
  }
  function renderHist(){
    var box=$('s-hist');if(!box)return;
    var d=load().filter(function(x){return x.k===cur}).sort(function(a,b){return a.t-b.t});
    if(!d.length){box.hidden=true;box.innerHTML='';return}
    var max=cur==='phq'?27:cur==='gad'?21:100;
    var bars=d.slice(-12).map(function(x){var v=cur==='cbi'?Math.max.apply(null,Object.keys(x.s||{}).map(function(k){return x.s[k]})):x.s;return '<span style="height:'+Math.max(4,Math.round(v/max*100))+'%" title="'+esc(dt(x.t)+': '+label(x))+'"></span>'}).join('');
    box.innerHTML='<h2>'+esc(_f('El teu historial: {0}',[NAMES[cur]]))+'</h2><p class="muted">'+esc(__('Guardat només en aquest navegador. Et pot servir per veure com evoluciona i per ensenyar-ho al teu metge o psicòleg.'))+'</p>'+
      '<div class="spark" aria-hidden="true">'+bars+'</div><ul class="log">'+d.slice().reverse().map(function(x){return '<li><span class="when">'+esc(dt(x.t))+'</span><span class="grow">'+esc(label(x))+'</span><button class="mini" type="button" data-del="'+x.t+'" aria-label="'+esc(__('Eliminar'))+'">✕</button></li>'}).join('')+'</ul>'+
      '<div class="btn-row"><button type="button" class="btn btn-outline btn-sm" id="s-hist-clear">'+esc(_f('Esborrar l\'historial de {0}',[NAMES[cur]]))+'</button><a class="btn btn-outline btn-sm" href="meves-dades.html">'+esc(__('Imprimir o descarregar per al metge'))+'</a></div>';
    box.hidden=false;
  }
  res.addEventListener('click',function(e){
    if(!e.target||e.target.id!=='s-save'||!pending)return;
    var d=load();pending.t=Date.now();d.push(pending);store(d);pending=null;
    e.target.disabled=true;e.target.textContent=__('Desat');renderHist();
  });
  document.addEventListener('click',function(e){
    var t=e.target;if(!t)return;
    if(t.id==='s-hist-clear'){if(confirm(_f('Vols esborrar l\'historial de {0}?',[NAMES[cur]]))){store(load().filter(function(x){return x.k!==cur}));renderHist()}}
    if(t.getAttribute&&t.getAttribute('data-del')){var id=+t.getAttribute('data-del');store(load().filter(function(x){return x.t!==id}));renderHist()}
  });
  function render(){pending=null;if(cur==='cbi')renderCbi();else renderQ();renderHist()}
  $('tab-phq').addEventListener('click',function(){cur='phq';render()});
  $('tab-gad').addEventListener('click',function(){cur='gad';render()});
  $('tab-cbi').addEventListener('click',function(){cur='cbi';render()});
  $('s-reset').addEventListener('click',render);
  $('s-calc').addEventListener('click',function(e){
    e.preventDefault();
    if(cur==='cbi'){calcCbi();return}
    var t=TESTS[cur],vals=t.items.map(function(_,i){var c=form.querySelector('input[name="q'+i+'"]:checked');return c?c.value:null});
    var r=C.scoreQ(cur,vals),sum=r.sum,miss=r.missing,risk=r.risk;
    /* L'avís de l'ítem 9 surt sempre que s'hi respongui més que «Gens», encara que faltin respostes o la puntuació total sigui baixa. */
    var riskBox=risk?__('<div class="notice warn" role="alert"><strong>Gràcies per ser sincer/a</strong>Has indicat que has tingut pensaments de fer-te mal o de no voler viure. No estàs sol/a, i això es pot tractar. Truca ara al <a href="tel:024"><b>024</b></a> (gratuït, 24 h) o al <a href="tel:112"><b>112</b></a> si hi ha perill immediat, i parla-ho amb una persona de confiança o amb el teu metge. També et pot ajudar preparar el teu <a href="pla-seguretat.html">pla de seguretat</a>: què fer i a qui trucar si tornes a estar malament.</div>'):'';
    if(miss){res.className='result show';res.innerHTML=riskBox+'<div class="notice">'+_f('Falten {0} pregunta(es) per respondre.',[miss])+'</div>';if(risk)res.scrollIntoView({behavior:'smooth',block:'start'});return}
    var band=r.band;
    /* PHQ-9: a l'atenció primària espanyola, el millor punt de tall per detectar una depressió major va ser 8 (Gómez-Gómez et al., 2023). */
    var pc=(cur==='phq'&&sum>=8&&sum<=9)?'<p>'+__('Un estudi amb 2.579 pacients d\'atenció primària a Espanya va trobar que 8 punts era el millor punt de tall per detectar una depressió. Per això, amb 8 o 9 punts et recomanem parlar-ne amb el teu metge de família.')+'</p>':'';
    var h='<div class="card"><h2>'+_f('Puntuació: {0}',[sum])+' · '+band[1]+'</h2><p>'+band[2]+'</p>'+pc+'<p class="muted">'+__('Aquest resultat és orientatiu i no és un diagnòstic. Ningú no veurà les teves respostes ni en farà cap seguiment.')+'</p></div>';
    h=riskBox+h;
    h+=__('<div class="btn-row"><a class="btn btn-primary" href="ajuda.html">Trobar ajuda</a><a class="btn btn-outline" href="professional.html">Parlar amb un professional</a><a class="btn btn-outline" href="eines.html">Eines d\'autoajuda</a></div>');
    h+=saveBtn();
    res.className='result show';res.innerHTML=h;
    pending={k:cur,s:sum,b:r.bandIndex};
    res.scrollIntoView({behavior:'smooth',block:'start'});
  });
  render();
})();
