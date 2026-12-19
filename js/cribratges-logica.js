/* Dades i càlcul dels qüestionaris (PHQ-9, GAD-7 i CBI), sense DOM.
   Els fan servir cribratges.js, dades.js (informe) i les proves automàtiques (tests/). */
(function(){
  var __=PSI.t;
  var OPTS=[__('Gens'),__('Alguns dies'),__('Més de la meitat dels dies'),__('Gairebé cada dia')];
  var TESTS={
    phq:{intro:__('Durant les últimes 2 setmanes, amb quina freqüència t\'han molestat els problemes següents?'),
      items:[__('Poc interès o plaer a fer les coses'),__('Sentir-me decaigut/da, deprimit/da o sense esperança'),__('Dificultat per adormir-me o per mantenir-me adormit/da, o dormir massa'),__('Sentir-me cansat/da o amb poca energia'),__('Poca gana o menjar en excés'),__('Sentir-me malament amb mi mateix/a, o que sóc un fracàs o he decebut la família'),__('Dificultat per concentrar-me, per exemple llegint o mirant la televisió'),__('Moure\'m o parlar tan a poc a poc que els altres ho han notat, o al contrari, estar tan inquiet/a que m\'he mogut molt més del normal'),__('Pensar que estaria millor mort/a o fer-me mal d\'alguna manera')],
      bands:[[4,__('Mínim'),__('Els símptomes són mínims. Si et preocupa com et sents, parla-ho amb algú de confiança o amb el teu metge.')],[9,__('Lleu'),__('Poden ser símptomes lleus. Cuida el son, l\'activitat física i el suport social, i valora consultar amb el teu metge si continuen.')],[14,__('Moderat'),__('Convé consultar amb el teu metge de família o un professional de la salut mental.')],[19,__('Moderadament greu'),__('Et recomanem demanar cita amb un professional de la salut mental aviat.')],[27,__('Greu'),__('Et recomanem molt contactar amb un professional de la salut mental ben aviat.')]]},
    gad:{intro:__('Durant les últimes 2 setmanes, amb quina freqüència t\'han molestat els problemes següents?'),
      items:[__('Sentir-me nerviós/a, ansiós/a o molt tens/a'),__('No poder deixar de preocupar-me o controlar la preocupació'),__('Preocupar-me massa per diferents coses'),__('Dificultat per relaxar-me'),__('Estar tan inquiet/a que és difícil estar assegut/da'),__('Irritar-me o enfadar-me amb facilitat'),__('Sentir por, com si pogués passar alguna cosa terrible')]
      ,bands:[[4,__('Mínim'),__('Els símptomes d\'ansietat són mínims.')],[9,__('Lleu'),__('Poden ser símptomes lleus. Les eines de respiració i grounding poden ajudar; si persisteixen, consulta.')],[14,__('Moderat'),__('Convé consultar amb el teu metge de família o un professional de la salut mental.')],[21,__('Greu'),__('Et recomanem demanar cita amb un professional de la salut mental aviat.')]]}
  };
  /* ---------- CBI (Copenhagen Burnout Inventory) ----------
     Ítems i puntuació: Kristensen, Borritz, Villadsen i Christensen (2005); domini públic.
     Castellà: ítems de la versió validada (Molinero Ruiz, Basart Gómez-Quintero i Moncada Lluis, 2013).
     Marques: 'd' = a l'anglès original s'usa l'escala de grau; 'r' = puntuació invertida. */
  var FREQ=[__('Mai'),__('Només alguna vegada'),__('Algunes vegades'),__('Moltes vegades'),__('Sempre')];
  var DEGR=[__('En un grau molt baix'),__('En un grau baix'),__('Una mica'),__('En un grau alt'),__('En un grau molt alt')];
  var CBI=[
    {id:'p',name:__('Burnout personal'),def:__('Estat d\'esgotament físic i psicològic prolongat.'),items:[
      [__('Amb quina freqüència et sents cansat/da?')],
      [__('Amb quina freqüència estàs físicament esgotat/da?')],
      [__('Amb quina freqüència estàs psicològicament esgotat/da?')],
      [__('Amb quina freqüència penses «no puc més»?')],
      [__('Amb quina freqüència et sents esgotat/da?')],
      [__('Amb quina freqüència et sents feble i propens/a a emmalaltir?')]]},
    {id:'w',name:__('Burnout relacionat amb la feina'),def:__('Estat d\'esgotament físic i psicològic prolongat que es percep relacionat amb la teva feina.'),items:[
      [__('La teva feina és emocionalment esgotadora?'),'d'],
      [__('Et sents cremat/da per la feina?'),'d'],
      [__('Et sents frustrat/da per la teva feina?'),'d'],
      [__('Et sents esgotat/da al final de la jornada laboral?')],
      [__('Al matí, t\'esgota pensar en un altre dia de feina?')],
      [__('Sents que cada hora de feina és esgotadora?')],
      [__('Tens prou energia per a la família i els amics durant el temps lliure?'),'r']]},
    {id:'c',name:__('Burnout relacionat amb el treball amb persones'),def:__('Estat d\'esgotament físic i psicològic prolongat que es percep relacionat amb la teva feina amb clients, usuaris, pacients, alumnes o altres persones.'),items:[
      [__('És dur treballar amb clients o usuaris?'),'d'],
      [__('És frustrant treballar amb clients o usuaris?'),'d'],
      [__('Treballar amb clients o usuaris consumeix la teva energia?'),'d'],
      [__('Sents que dónes més del que reps quan treballes amb clients o usuaris?'),'d'],
      [__('Estàs cansat/da de treballar amb clients o usuaris?')],
      [__('De vegades et preguntes quant de temps podràs continuar treballant amb clients o usuaris?')]]}
  ];
  var NOTES={
    ca:__('<strong>Versió en català: no validada.</strong> És una traducció feta per aquest web a partir de la versió castellana validada, sense revisió d\'un traductor ni validació psicomètrica. Fes-ne servir el resultat només com a orientació.'),
    es:__('<strong>Versió en castellà: validada a Espanya.</strong> Els ítems i les opcions de resposta són els de la versió validada per Molinero Ruiz, Basart Gómez-Quintero i Moncada Lluis (2013).'),
    en:__('<strong>Versió en anglès: text original dels autors, no validat per aquest web.</strong> Són els ítems publicats pels autors del CBI. La validació original es va fer amb mostres daneses, no a Espanya ni a Catalunya.')};
  function blank(v){return v==null||v===''||isNaN(v)}
  /* PHQ-9 i GAD-7: vals = una resposta (0-3) per ítem, o null si no s'ha respost. */
  function scoreQ(key,vals){
    var t=TESTS[key],sum=0,miss=0,risk=false;
    t.items.forEach(function(_,i){
      var v=vals[i];if(blank(v)){miss++;return}
      v=+v;sum+=v;if(key==='phq'&&i===8&&v>0)risk=true;
    });
    var bi=-1;if(!miss)t.bands.some(function(b,i){if(sum<=b[0]){bi=i;return true}return false});
    return {sum:sum,missing:miss,risk:risk,bandIndex:bi,band:bi>=0?t.bands[bi]:null};
  }
  /* CBI: vals = {p:[6], w:[7], c:[6] (opcional)}, respostes 0-4. Puntuació 0-100 = mitjana dels ítems (els autors). */
  function scoreCbi(vals){
    var miss=0,out=[];
    CBI.forEach(function(sec){
      var a=vals[sec.id];if(!a)return;
      var sum=0;
      sec.items.forEach(function(it,i){
        var v=a[i];if(blank(v)){miss++;return}
        var sc=(+v)*25;if(it[1]&&it[1].indexOf('r')>-1)sc=100-sc;sum+=sc;
      });
      var s=sum/sec.items.length;
      out.push({id:sec.id,name:sec.name,score:s,high:s>=50});
    });
    return {missing:miss,scales:out};
  }
  window.PSI_CRIB={OPTS:OPTS,TESTS:TESTS,FREQ:FREQ,DEGR:DEGR,CBI:CBI,NOTES:NOTES,scoreQ:scoreQ,scoreCbi:scoreCbi};
})();
