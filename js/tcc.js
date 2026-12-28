(function(){
  var __=PSI.t,_f=PSI.f;
  function $(id){return document.getElementById(id)}
  function load(k){try{return JSON.parse(localStorage.getItem(k))||[]}catch(e){return[]}}
  function store(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
  function esc(s){var d=document.createElement('div');d.textContent=s==null?'':s;return d.innerHTML}
  function fmt(t){return new Date(t).toLocaleDateString(PSI.locale,{day:'2-digit',month:'short'})}
  function clamp(v,a,b){v=parseInt(v,10);return isNaN(v)?a:Math.max(a,Math.min(b,v))}
  function avg(a){return a.length?a.reduce(function(x,y){return x+y},0)/a.length:0}
  function bindOut(inp,out){var i=$(inp),o=$(out);if(!i||!o)return;i.addEventListener('input',function(){o.textContent=i.value})}
  bindOut('ba-pl','ba-opl');bindOut('ba-mas','ba-omas');bindOut('pa-int','pa-oint');

  /* ---------- 1. Activació conductual ---------- */
  var BK='psi-ba',CATS={cura:__('Cura personal'),social:__('Social'),moviment:__('Moviment'),domini:__('Tasques i responsabilitats'),plaer:__('Plaer i oci')};
  function renderB(){
    var d=load(BK);
    $('ba-list').innerHTML=d.slice().reverse().map(function(x){
      var head='<b>'+esc(x.t)+'</b> <span class="badge" title="'+esc(__('Categoria'))+'">'+esc(CATS[x.c]||'')+'</span>';
      if(x.done){
        return '<li><span class="when">'+fmt(x.id)+'</span><span class="grow">'+head+__('<br>Plaer: previst ')+x.pl+__(' → real ')+x.apl+__(' · Domini: previst ')+x.ma+__(' → real ')+x.ama+
          '</span><button class="mini" data-act="del" data-id="'+x.id+__('" aria-label="Eliminar">✕</button></li>');
      }
      return '<li><span class="when">'+fmt(x.id)+'</span><span class="grow">'+head+__('<br>Previst: plaer ')+x.pl+__(' · domini ')+x.ma+
        '<div class="inline-form" data-id="'+x.id+__('"><div class="field"><label>Plaer real (0-10)</label><input type="text" class="b-apl" inputmode="numeric" maxlength="2"></div>')+
        __('<div class="field"><label>Sensació de domini real (0-10)</label><input type="text" class="b-ama" inputmode="numeric" maxlength="2"></div>')+
        '<button class="btn btn-primary btn-sm" data-act="fin" data-id="'+x.id+__('">L\'he fet</button> <button class="mini" data-act="del" data-id="')+x.id+'">'+__('Eliminar')+'</button></div></span></li>';
    }).join('')||__('<li class="muted">Encara no has planificat cap activitat.</li>');
    var done=d.filter(function(x){return x.done});
    $('ba-sum').textContent=done.length?
      _f(done.length>1?'Has completat {0} activitats.':'Has completat {0} activitat.',[done.length])+' '+_f('Plaer mitjà: previst {0} · real {1}.',[avg(done.map(function(x){return x.pl})).toFixed(1),avg(done.map(function(x){return x.apl})).toFixed(1)])+
      ' '+__('Si el real supera el previst, és una prova que les ganes de fer coses arriben sovint després d\'actuar, no abans.'):'';
  }
  $('ba-add').addEventListener('click',function(){
    var t=$('ba-act').value.trim();if(!t){alert(__('Escriu l\'activitat que vols fer.'));return}
    var d=load(BK);d.push({id:Date.now(),t:t.slice(0,140),c:$('ba-cat').value,pl:+$('ba-pl').value,ma:+$('ba-mas').value,done:false});
    store(BK,d);$('ba-act').value='';renderB();
  });
  $('ba-list').addEventListener('click',function(e){
    var b=e.target.closest('button');if(!b)return;
    var id=+b.dataset.id,d=load(BK);
    if(b.dataset.act==='del'){d=d.filter(function(x){return x.id!==id})}
    else{var f=b.closest('.inline-form');
      d.forEach(function(x){if(x.id===id){x.done=true;x.apl=clamp(f.querySelector('.b-apl').value,0,10);x.ama=clamp(f.querySelector('.b-ama').value,0,10)}})}
    store(BK,d);renderB();
  });
  $('ba-clear').addEventListener('click',function(){if(confirm(__('Vols esborrar totes les activitats?'))){store(BK,[]);renderB()}});
  renderB();

  /* ---------- 2. Diari de son ---------- */
  var SK='psi-sleep',FLAGS=[__('cafeïna tard'),'alcohol',__('pantalla al llit'),__('migdiada llarga'),__('exercici avui')];
  function mins(hm){if(!hm)return null;var p=hm.split(':');return (+p[0])*60+(+p[1])}
  function calc(bed,wake,lat,awk){
    var b=mins(bed),w=mins(wake);if(b==null||w==null||b===w)return null;
    var inbed=w-b;if(inbed<0)inbed+=1440;
    var sleep=Math.max(0,inbed-lat-awk);
    return {inbed:inbed,sleep:sleep,eff:inbed?Math.round(sleep/inbed*100):0};
  }
  function hh(m){return Math.floor(m/60)+' h '+('0'+(m%60)).slice(-2)+' min'}
  function renderS(){
    var d=load(SK).sort(function(a,b){return a.t-b.t});
    $('sl-list').innerHTML=d.slice().reverse().slice(0,14).map(function(x){
      return '<li><span class="when">'+fmt(x.t)+'</span><span class="grow"><b>'+hh(x.sleep)+__(' dormit</b> · eficiència ')+x.eff+__('% · qualitat ')+x.q+'/5<br>'+
        __('Llit ')+esc(x.bed)+__(' → llevar ')+esc(x.wake)+__(' · fins adormir-me ')+x.lat+__(' min · desperta ')+x.awk+' min'+
        ((x.fl&&x.fl.length)?'<br><span class="muted">'+x.fl.map(function(i){return FLAGS[i]}).join(', ')+'</span>':'')+(x.n?'<br>'+esc(x.n):'')+
        '</span><button class="mini" data-id="'+x.id+__('" aria-label="Eliminar">✕</button></li>')}).join('')||__('<li class="muted">Encara no hi ha registres.</li>');
    var last=d.slice(-7);
    var sp=$('sl-spark');sp.innerHTML='';
    last.forEach(function(x){var s=document.createElement('span');s.style.height=Math.min(100,Math.round(x.sleep/600*100))+'%';s.title=fmt(x.t)+': '+hh(x.sleep);sp.appendChild(s)});
    $('sl-sum').textContent=last.length?_f(last.length>1?'Mitjana dels últims {0} dies: {1} dormit · eficiència {2}%.':'Mitjana del dia registrat: {1} dormit · eficiència {2}%.',[last.length,hh(Math.round(avg(last.map(function(x){return x.sleep})))),Math.round(avg(last.map(function(x){return x.eff})))]):'';
  }
  (function(){var n=new Date();try{$('sl-date').value=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2)}catch(e){}})();
  $('sl-save').addEventListener('click',function(){
    var lat=clamp($('sl-lat').value,0,600),awk=clamp($('sl-awk').value,0,600),r=calc($('sl-bed').value,$('sl-wake').value,lat,awk);
    if(!r){alert(__('Indica l\'hora d\'anar al llit i l\'hora de llevar-te.'));return}
    var t=$('sl-date').value?new Date($('sl-date').value+'T12:00').getTime():Date.now();
    var fl=[].slice.call(document.querySelectorAll('input[name=slflag]:checked')).map(function(c){return +c.value});
    var d=load(SK);d.push({id:Date.now(),t:t,bed:$('sl-bed').value,wake:$('sl-wake').value,lat:lat,awk:awk,sleep:r.sleep,eff:r.eff,q:+$('sl-q').value,fl:fl,n:$('sl-note').value.trim().slice(0,200)});
    store(SK,d);$('sl-note').value='';[].forEach.call(document.querySelectorAll('input[name=slflag]'),function(c){c.checked=false});renderS();
  });
  $('sl-list').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var id=+b.dataset.id;store(SK,load(SK).filter(function(x){return x.id!==id}));renderS()});
  $('sl-clear').addEventListener('click',function(){if(confirm(__('Vols esborrar el diari de son?'))){store(SK,[]);renderS()}});
  renderS();

  /* ---------- 3. Registre de pànic ---------- */
  var PK='psi-panic',SYM=[__('Palpitacions'),__('Ofec o pressió al pit'),__('Sudoració'),__('Tremolors'),__('Marejos'),__('Formigueig'),__('Nàusees'),__('Sensació d\'irrealitat'),__('Por de perdre el control'),__('Por de morir')];
  function renderP(){
    var d=load(PK);
    $('pa-list').innerHTML=d.slice().reverse().slice(0,15).map(function(x){
      return '<li><span class="when">'+new Date(x.t).toLocaleString(PSI.locale,{day:'2-digit',month:'short',hour:'2-digit',minute:'2-digit'})+__('</span><span class="grow"><b>Intensitat ')+x.i+'/100</b> · '+x.m+' min'+
        ((x.s&&x.s.length)?'<br><span class="muted">'+x.s.map(function(i){return SYM[i]}).join(', ')+'</span>':'')+
        (x.c?__('<br><b>Situació:</b> ')+esc(x.c):'')+(x.f?__('<br><b>Temia que:</b> ')+esc(x.f):'')+(x.w?__('<br><b>Què vaig fer:</b> ')+esc(x.w):'')+
        '</span><button class="mini" data-id="'+x.id+__('" aria-label="Eliminar">✕</button></li>')}).join('')||__('<li class="muted">Encara no hi ha registres.</li>');
    var m=Date.now()-30*864e5,rec=d.filter(function(x){return x.t>=m});
    $('pa-sum').textContent=rec.length?_f(rec.length>1?'Últims 30 dies: {0} atacs · durada mitjana {1} min · intensitat mitjana {2}/100.':'Últims 30 dies: {0} atac · durada mitjana {1} min · intensitat mitjana {2}/100.',[rec.length,Math.round(avg(rec.map(function(x){return x.m}))),Math.round(avg(rec.map(function(x){return x.i})))]):'';
  }
  $('pa-save').addEventListener('click',function(){
    var x={id:Date.now(),t:Date.now(),i:+$('pa-int').value,m:clamp($('pa-min').value,0,240),
      s:[].slice.call(document.querySelectorAll('input[name=pasym]:checked')).map(function(c){return +c.value}),
      c:$('pa-ctx').value.trim().slice(0,200),f:$('pa-fear').value.trim().slice(0,200),w:$('pa-did').value.trim().slice(0,200)};
    var d=load(PK);d.push(x);store(PK,d);
    ['pa-ctx','pa-fear','pa-did','pa-min'].forEach(function(i){$(i).value=''});
    [].forEach.call(document.querySelectorAll('input[name=pasym]'),function(c){c.checked=false});renderP();
  });
  $('pa-list').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var id=+b.dataset.id;store(PK,load(PK).filter(function(x){return x.id!==id}));renderP()});
  $('pa-clear').addEventListener('click',function(){if(confirm(__('Vols esborrar el registre de pànic?'))){store(PK,[]);renderP()}});
  renderP();
  /* ---------- 4. Temps de preocupació ---------- */
  var WK='psi-worry',WS={act:__('Hi puc fer alguna cosa'),let:__('No depèn de mi: la deixo anar'),gone:__('Ja no em preocupa')};
  function renderW(){
    var d=load(WK);
    $('w-list').innerHTML=d.slice().reverse().map(function(x){
      var st=x.s?'<br><span class="badge">'+esc(WS[x.s]||'')+'</span>'+(x.s==='act'?' <a href="#problemes">'+esc(__('Fer-ne un pla'))+' →</a>':''):
        '<div class="btn-row" style="margin-top:8px"><button class="mini" data-act="act" data-id="'+x.t+'">'+esc(WS.act)+'</button><button class="mini" data-act="let" data-id="'+x.t+'">'+esc(WS.let)+'</button><button class="mini" data-act="gone" data-id="'+x.t+'">'+esc(WS.gone)+'</button></div>';
      return '<li><span class="when">'+fmt(x.t)+'</span><span class="grow">'+esc(x.w)+st+'</span><button class="mini" data-act="del" data-id="'+x.t+'" aria-label="'+esc(__('Eliminar'))+'">✕</button></li>';
    }).join('')||'<li class="muted">'+esc(__('No tens cap preocupació apuntada.'))+'</li>';
    var rev=d.filter(function(x){return x.s}),gone=d.filter(function(x){return x.s==='gone'});
    $('w-sum').textContent=rev.length?_f('Preocupacions revisades: {0} de {1}. Ja no et preocupaven quan les has revisat: {2}.',[rev.length,d.length,gone.length]):'';
  }
  $('w-add').addEventListener('click',function(){
    var w=$('w-txt').value.trim();if(!w){alert(__('Escriu la preocupació en poques paraules.'));return}
    var d=load(WK);d.push({t:Date.now(),w:w.slice(0,160),s:''});store(WK,d);$('w-txt').value='';renderW();
  });
  $('w-txt').addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();$('w-add').click()}});
  $('w-list').addEventListener('click',function(e){
    var b=e.target.closest('button');if(!b)return;
    var id=+b.dataset.id,a=b.dataset.act,d=load(WK);
    if(a==='del')d=d.filter(function(x){return x.t!==id});
    else d.forEach(function(x){if(x.t===id)x.s=a});
    store(WK,d);renderW();
  });
  $('w-clear').addEventListener('click',function(){if(confirm(__('Vols esborrar la llista de preocupacions?'))){store(WK,[]);renderW()}});
  renderW();

  /* ---------- 5. Resolució de problemes ---------- */
  var RK='psi-problems';
  function lines(v){return String(v||'').split('\n').map(function(y){return y.trim()}).filter(Boolean)}
  function renderR(){
    var d=load(RK);
    $('rp-list').innerHTML=d.slice().reverse().map(function(x){
      var rows=[[__('Problema'),x.p],[__('Solucions pensades'),(x.i||[]).join('; ')],[__('Solució triada'),x.k],[__('Pla'),x.pl],[__('Quan'),x.w]].filter(function(r){return r[1]})
        .map(function(r){return '<b>'+esc(r[0])+':</b> '+esc(r[1])}).join('<br>');
      var tail=x.d?'<br><b>'+esc(__('Com ha anat'))+':</b> '+esc(x.r||''):
        '<div class="inline-form" data-id="'+x.t+'"><div class="field"><label for="rp-r'+x.t+'">'+esc(__('Com ha anat?'))+'</label><textarea id="rp-r'+x.t+'" class="rp-r" maxlength="400"></textarea></div>'+
        '<button class="btn btn-primary btn-sm" data-act="fin" data-id="'+x.t+'">'+esc(__('Desar la revisió'))+'</button></div>';
      return '<li><span class="when">'+fmt(x.t)+'</span><span class="grow">'+rows+tail+'</span><button class="mini" data-act="del" data-id="'+x.t+'" aria-label="'+esc(__('Eliminar'))+'">✕</button></li>';
    }).join('')||'<li class="muted">'+esc(__('Encara no has desat cap pla.'))+'</li>';
  }
  $('rp-save').addEventListener('click',function(){
    var p=$('rp-p').value.trim();if(!p){alert(__('Escriu primer quin és el problema.'));return}
    var d=load(RK);
    d.push({t:Date.now(),p:p.slice(0,300),i:lines($('rp-ideas').value).slice(0,30).map(function(y){return y.slice(0,200)}),k:$('rp-pick').value.trim().slice(0,200),
      pl:$('rp-plan').value.trim().slice(0,600),w:$('rp-when').value.trim().slice(0,80),d:false});
    store(RK,d);['rp-p','rp-ideas','rp-pick','rp-plan','rp-when'].forEach(function(i){$(i).value=''});renderR();
  });
  $('rp-list').addEventListener('click',function(e){
    var b=e.target.closest('button');if(!b)return;
    var id=+b.dataset.id,d=load(RK);
    if(b.dataset.act==='del')d=d.filter(function(x){return x.t!==id});
    else{var f=b.closest('.inline-form');d.forEach(function(x){if(x.t===id){x.d=true;x.r=f.querySelector('.rp-r').value.trim().slice(0,400)}})}
    store(RK,d);renderR();
  });
  $('rp-clear').addEventListener('click',function(){if(confirm(__('Vols esborrar tots els plans?'))){store(RK,[]);renderR()}});
  renderR();
})();
