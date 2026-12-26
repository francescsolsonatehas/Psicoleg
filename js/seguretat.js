/* Pla de seguretat: es desa automàticament a localStorage («psi-safety», una llista amb el pla més recent). */
(function(){
  var __=PSI.t,K='psi-safety';
  function $(id){return document.getElementById(id)}
  var TXT=['warn','cope','places','safe','why'];
  var STEPS=[
    ['warn',__('Els meus senyals d\'alerta')],
    ['cope',__('Coses que puc fer jo sol/a per calmar-me')],
    ['places',__('Persones i llocs que em distreuen')],
    ['people',__('Persones a qui puc demanar ajuda')],
    ['pros',__('Professionals i serveis')],
    ['safe',__('Fer més segur el meu entorn')],
    ['why',__('El que és important per a mi')]
  ];
  /* Els títols del pla surten de les preguntes de la pàgina (la versió fàcil de llegir en té de més senzilles). */
  STEPS.forEach(function(s){
    var el=$('ps-'+s[0]);if(!el)return;
    var q=document.querySelector('label[for="ps-'+s[0]+'"]')||(el.closest('fieldset')&&el.closest('fieldset').querySelector('legend'));
    if(!q)return;
    var c=q.cloneNode(true);[].forEach.call(c.querySelectorAll('[aria-hidden="true"]'),function(x){x.remove()});
    var t=c.textContent.replace(/\s+/g,' ').trim();if(t)s[1]=t;
  });
  var FIXED=[['112',__('Emergències')],['024',__('Línia de prevenció del suïcidi (gratuïta, 24 h)')],['061',__('Salut Respon (orientació sanitària, 24 h)')]];
  function esc(s){var d=document.createElement('div');d.textContent=s==null?'':String(s);return d.innerHTML}
  function lines(s){return String(s||'').split('\n').map(function(x){return x.trim()}).filter(Boolean)}
  function tel(p){return String(p||'').replace(/[^\d+]/g,'')}
  function load(){
    try{var v=JSON.parse(localStorage.getItem(K));if(Array.isArray(v)&&v.length){
      return v.filter(function(x){return x&&typeof x==='object'}).sort(function(a,b){return (a.t||0)-(b.t||0)}).pop()||null}}catch(e){}
    return null;
  }
  function rowsOf(id){
    return [].slice.call($(id).querySelectorAll('.ps-row')).map(function(r){var i=r.querySelectorAll('input');return {n:i[0].value.trim(),p:i[1].value.trim()}})
      .filter(function(x){return x.n||x.p});
  }
  function setRows(id,list){
    [].slice.call($(id).querySelectorAll('.ps-row')).forEach(function(r,j){var i=r.querySelectorAll('input'),x=list[j]||{};i[0].value=x.n||'';i[1].value=x.p||''});
  }
  function collect(){
    var p={t:Date.now()};TXT.forEach(function(f){p[f]=$('ps-'+f).value.trim()});
    p.people=rowsOf('ps-people');p.pros=rowsOf('ps-pros');return p;
  }
  function isEmpty(p){return !p||(!TXT.some(function(f){return p[f]})&&!(p.people||[]).length&&!(p.pros||[]).length)}
  function fill(p){TXT.forEach(function(f){$('ps-'+f).value=p[f]||''});setRows('ps-people',p.people||[]);setRows('ps-pros',p.pros||[])}
  function when(t){return new Date(t).toLocaleString(PSI.locale,{day:'2-digit',month:'2-digit',year:'numeric',hour:'2-digit',minute:'2-digit'})}

  function save(){
    var p=collect();
    try{
      if(isEmpty(p))localStorage.removeItem(K);else localStorage.setItem(K,JSON.stringify([p]));
      $('ps-status').textContent=isEmpty(p)?'':__('Desat en aquest dispositiu a les ')+new Date(p.t).toLocaleTimeString(PSI.locale,{hour:'2-digit',minute:'2-digit'})+'.';
    }catch(e){$('ps-status').textContent=__('No s\'ha pogut desar: el navegador no permet guardar dades.')}
    return p;
  }
  var timer=null;
  $('ps-form').addEventListener('input',function(){clearTimeout(timer);timer=setTimeout(save,500)});

  function people(list){return (list||[]).map(function(x){var t=tel(x.p);return '<li>'+esc(x.n)+(x.p?(x.n?' · ':'')+(t?'<a href="tel:'+t+'">'+esc(x.p)+'</a>':esc(x.p)):'')+'</li>'}).join('')}
  function render(p){
    var out='';
    STEPS.forEach(function(s,i){
      var items;
      if(s[0]==='people')items=people(p.people);
      else if(s[0]==='pros')items=people(p.pros)+FIXED.map(function(f){return '<li><a href="tel:'+f[0]+'">'+f[0]+'</a> '+esc(f[1])+'</li>'}).join('');
      else items=lines(p[s[0]]).map(function(x){return '<li>'+esc(x)+'</li>'}).join('');
      if(items)out+='<h3>'+(i+1)+'. '+esc(s[1])+'</h3><ul>'+items+'</ul>';
    });
    $('ps-out').innerHTML=out;
    $('ps-date').textContent=__('Actualitzat el ')+when(p.t)+'.';
  }
  function showView(p){render(p);$('ps-view').hidden=false;$('ps-editor').hidden=true}
  function showEditor(){$('ps-view').hidden=true;$('ps-editor').hidden=false}

  $('ps-done').addEventListener('click',function(){
    clearTimeout(timer);var p=save();
    if(isEmpty(p)){$('ps-status').textContent=__('El pla encara és buit. Escriu-hi alguna cosa.');return}
    showView(p);$('ps-view').scrollIntoView({block:'start'});$('ps-view-h').setAttribute('tabindex','-1');$('ps-view-h').focus();
  });
  $('ps-edit').addEventListener('click',function(){showEditor();$('ps-form-h').scrollIntoView({block:'start'});$('ps-warn').focus()});
  $('ps-print').addEventListener('click',function(){window.print()});
  $('ps-txt').addEventListener('click',function(){
    var p=load();if(!p)return;
    var o=__('EL MEU PLA DE SEGURETAT')+'\n'+__('Actualitzat el ')+when(p.t)+'\n';
    STEPS.forEach(function(s,i){
      var l;
      if(s[0]==='people'||s[0]==='pros'){l=(p[s[0]]||[]).map(function(x){return [x.n,x.p].filter(Boolean).join(' · ')});if(s[0]==='pros')l=l.concat(FIXED.map(function(f){return f[0]+' '+f[1]}))}
      else l=lines(p[s[0]]);
      if(l.length)o+='\n'+(i+1)+'. '+s[1].toUpperCase()+'\n'+l.map(function(x){return '  - '+x}).join('\n')+'\n';
    });
    o+='\n'+__('Si estàs en perill: 112. Línia de prevenció del suïcidi: 024 (24 h).')+'\n';
    var b=new Blob([o],{type:'text/plain;charset=utf-8'}),a=document.createElement('a');
    a.href=URL.createObjectURL(b);a.download=__('pla-de-seguretat')+'.txt';document.body.appendChild(a);a.click();
    setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500);
  });
  $('ps-wipe').addEventListener('click',function(){
    if(!confirm(__('Vols esborrar el pla de seguretat d\'aquest dispositiu? No es pot desfer.')))return;
    try{localStorage.removeItem(K)}catch(e){}
    fill({});$('ps-status').textContent=__('Pla esborrat.');
  });

  var p=load();
  if(p){fill(p);showView(p)}
})();
