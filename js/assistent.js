/* Assistent de TCC (experimental). Tot opcional: res no es descarrega ni s'executa fins que l'usuari ho demana. */
const WEBLLM_URL = 'https://cdn.jsdelivr.net/npm/@mlc-ai/web-llm@0.2.85/+esm';
const OLLAMA = 'http://localhost:11434';
const $ = (id) => document.getElementById(id);

const LANG = () => ($('a-lang') && $('a-lang').value) || 'es';
const T = {
  ca: {
    /* Redactat en positiu: amb una llista de prohibicions («NO ets…», «No diagnostiquis…») els models petits tendeixen a negar-se a respondre. */
    common: 'Ets un acompanyant amable d\'una web d\'autoajuda per a l\'ansietat social. Parles sempre en català, amb frases curtes (màxim 3) i to càlid i respectuós. No ets terapeuta: no fas diagnòstics ni parles de medicació. Si la persona parla de fer-se mal o de no voler viure, li dius amb calma que truqui al 024 o al 112. Ets honest: no dones la raó per quedar bé, ajudes a mirar els fets. Només ajudes a practicar converses socials i a revisar pensaments sobre situacions socials; si et demanen una altra cosa, ho dius amablement i tornes a la pràctica.',
    scenarios: {
      feina: 'un company de feina que es creua amb la persona a la màquina de cafè',
      veí: 'un veí que es troba amb la persona a l\'ascensor',
      botiga: 'un/a dependent/a d\'una botiga on la persona vol fer una consulta o un canvi',
      desconegut: 'una persona desconeguda que espera al costat de la persona a la parada de l\'autobús',
      reunio: 'un company en una reunió de feina, abans que comenci, mentre s\'esperen els altres',
      entrevista: 'una persona de recursos humans que fa una entrevista de feina curta i amable'
    },
    levels: {
      facil: 'Fàcil: ets molt amable, fas preguntes obertes senzilles i deixes silencis còmodes.',
      mitja: 'Mitjà: ets neutre, de vegades poc expressiu, fas alguna pregunta inesperada.',
      dificil: 'Difícil però respectuós: ets una mica reservat/ada, fas preguntes directes i de vegades interromps amb tacte. Mai ets cruel ni humiliant.'
    },
    role: (sc, lv) => ' MODE PRÀCTICA: fas de ' + sc + '. ' + lv + ' Mantén-te en el personatge i en una conversa breu i natural. Comença tu amb una sola frase. No facis de terapeuta mentre dura l\'escena.',
    reformula: ' MODE REFORMULAR PENSAMENTS (TCC): ajuda la persona a mirar un pensament de por social amb distància. Fes UNA sola pregunta socràtica cada vegada (proves a favor i en contra, alternatives, què diria a un amic). No donis la resposta feta ni diguis que té raó o no. Quan hagi trobat una versió més equilibrada, resumeix-la en una frase. Comença demanant quina situació social li preocupa.',
    experiment: ' MODE PREPARAR UN EXPERIMENT CONDUCTUAL: ajuda la persona a definir un pas petit, concret i assolible, a escriure què prediu que passarà (i quanta ansietat espera, de 0 a 100) i a decidir què observarà. Recorda-li que provi de no usar conductes de seguretat. Fes una pregunta cada vegada. Comença demanant quina situació vol provar.',
    /* Missatges d'obertura en to natural: amb «(Comença la conversa.)» els models petits es neguen a respondre. */
    startRole: 'Hola, vull practicar una conversa. Comencem?',
    startRef: 'Hola, m\'agradaria revisar un pensament que em preocupa.',
    startExp: 'Hola, vull preparar un petit experiment per provar una cosa que em fa por.',
    endRole: 'D\'acord, acabem aquí la pràctica. Em dones la teva opinió? Digues-me 2 coses que he fet bé, 1 suggeriment concret i una frase d\'ànim.',
    endChat: 'Gràcies. Em fas un resum en 3 punts del que hem treballat i em proposes un pas petit per fer aquesta setmana amb una persona real?',
    none: '(sense resposta)', stopped: ' [aturat]', err: 'S\'ha produït un error: '
  },
  es: {
    common: 'Eres un acompañante amable de una web de autoayuda para la ansiedad social. Hablas siempre en español, con frases cortas (máximo 3) y tono cálido y respetuoso. No eres terapeuta: no diagnosticas ni hablas de medicación. Si la persona habla de hacerse daño o de no querer vivir, le dices con calma que llame al 024 o al 112. Eres honesto: no das la razón por quedar bien, ayudas a mirar los hechos. Solo ayudas a practicar conversaciones sociales y a revisar pensamientos sobre situaciones sociales; si te piden otra cosa, lo dices con amabilidad y vuelves a la práctica.',
    scenarios: {
      feina: 'un compañero de trabajo que se cruza con la persona en la máquina de café',
      veí: 'un vecino que se encuentra con la persona en el ascensor',
      botiga: 'un/a dependiente/a de una tienda donde la persona quiere hacer una consulta o un cambio',
      desconegut: 'una persona desconocida que espera junto a la persona en la parada del autobús',
      reunio: 'un compañero en una reunión de trabajo, antes de que empiece, mientras esperan a los demás',
      entrevista: 'una persona de recursos humanos que hace una entrevista de trabajo breve y amable'
    },
    levels: {
      facil: 'Fácil: eres muy amable, haces preguntas abiertas sencillas y dejas silencios cómodos.',
      mitja: 'Medio: eres neutro, a veces poco expresivo, haces alguna pregunta inesperada.',
      dificil: 'Difícil pero respetuoso: eres algo reservado/a, haces preguntas directas y a veces interrumpes con tacto. Nunca eres cruel ni humillante.'
    },
    role: (sc, lv) => ' MODO PRÁCTICA: haces de ' + sc + '. ' + lv + ' Mantente en el personaje y en una conversación breve y natural. Empieza tú con una sola frase. No hagas de terapeuta mientras dure la escena.',
    reformula: ' MODO REFORMULAR PENSAMIENTOS (TCC): ayuda a la persona a mirar con distancia un pensamiento de miedo social. Haz UNA sola pregunta socrática cada vez (pruebas a favor y en contra, alternativas, qué le diría a un amigo). No des la respuesta hecha ni digas si tiene razón o no. Cuando haya encontrado una versión más equilibrada, resúmela en una frase. Empieza preguntando qué situación social le preocupa.',
    experiment: ' MODO PREPARAR UN EXPERIMENTO CONDUCTUAL: ayuda a la persona a definir un paso pequeño, concreto y alcanzable, a escribir qué predice que pasará (y cuánta ansiedad espera, de 0 a 100) y a decidir qué observará. Recuérdale que intente no usar conductas de seguridad. Haz una pregunta cada vez. Empieza preguntando qué situación quiere probar.',
    startRole: 'Hola, quiero practicar una conversación. ¿Empezamos?',
    startRef: 'Hola, me gustaría revisar un pensamiento que me preocupa.',
    startExp: 'Hola, quiero preparar un pequeño experimento para probar algo que me da miedo.',
    endRole: 'Vale, terminemos aquí la práctica. ¿Me das tu opinión? Dime 2 cosas que he hecho bien, 1 sugerencia concreta y una frase de ánimo.',
    endChat: 'Gracias. ¿Me haces un resumen en 3 puntos de lo que hemos trabajado y me propones un paso pequeño para hacer esta semana con una persona real?',
    none: '(sin respuesta)', stopped: ' [detenido]', err: 'Se ha producido un error: '
  },
  en: {
    common: 'You are a kind companion on a self-help website for social anxiety. You always speak in English, in short sentences (3 at most) and in a warm, respectful tone. You are not a therapist: you do not diagnose or talk about medication. If the person talks about harming themselves or not wanting to live, you calmly tell them to call 024 or 112. You are honest: you do not agree just to please, you help look at the facts. You only help practise social conversations and look at thoughts about social situations; if asked for anything else, you say so kindly and return to the practice.',
    scenarios: {
      feina: 'a work colleague who bumps into the person at the coffee machine',
      veí: 'a neighbour who meets the person in the lift',
      botiga: 'a shop assistant where the person wants to ask a question or exchange something',
      desconegut: 'a stranger waiting next to the person at the bus stop',
      reunio: 'a colleague in a work meeting, before it starts, while waiting for the others',
      entrevista: 'a human resources person doing a short, friendly job interview'
    },
    levels: {
      facil: 'Easy: you are very friendly, ask simple open questions and leave comfortable silences.',
      mitja: 'Medium: you are neutral, sometimes not very expressive, and ask the occasional unexpected question.',
      dificil: 'Hard but respectful: you are a bit reserved, ask direct questions and sometimes interrupt politely. You are never cruel or humiliating.'
    },
    role: (sc, lv) => ' PRACTICE MODE: you play ' + sc + '. ' + lv + ' Stay in character and keep the conversation brief and natural. Start with a single sentence. Do not act as a therapist while the scene lasts.',
    reformula: ' THOUGHT REFRAMING MODE (CBT): help the person look at a socially fearful thought from a distance. Ask ONE Socratic question at a time (evidence for and against, alternatives, what they would say to a friend). Do not give the answer or say whether they are right. When they have found a more balanced version, sum it up in one sentence. Start by asking which social situation worries them.',
    experiment: ' BEHAVIOURAL EXPERIMENT MODE: help the person define a small, specific, achievable step, write down what they predict will happen (and how anxious they expect to be, from 0 to 100) and decide what they will observe. Remind them to try not to use safety behaviours. Ask one question at a time. Start by asking which situation they want to try.',
    startRole: 'Hi, I want to practise a conversation. Shall we start?',
    startRef: 'Hi, I\'d like to look at a thought that worries me.',
    startExp: 'Hi, I want to plan a small experiment to try something that scares me.',
    endRole: 'OK, let\'s end the practice here. Can you give me your feedback? Tell me 2 things I did well, 1 concrete suggestion and a word of encouragement.',
    endChat: 'Thanks. Can you sum up in 3 points what we\'ve worked on and suggest one small step to try with a real person this week?',
    none: '(no reply)', stopped: ' [stopped]', err: 'An error occurred: '
  }
};
function systemFor(mode) {
  const t = T[LANG()];
  if (mode === 'roleplay') return t.common + t.role(t.scenarios[$('a-scenario').value], t.levels[$('a-level').value]);
  return t.common + (mode === 'reformula' ? t.reformula : t.experiment);
}

/* SAFETY-START: detecció de risc amb CODI FIX, no depèn del model. Es mira abans d'enviar qualsevol missatge.
   Les proves (tests/assistent-seguretat.test.js) carreguen tot aquest bloc. Protocol publicat a la pàgina de l'assistent. */
const CRISIS = [/suicid/, /matar[- ]?me/, /m'?he de matar/, /vull matar-?me/,
  /no vull (viure|seguir|continuar)(?!\s+(amb|aquest|aquesta|parlant|practicant|sol|sola|aqui)\b)/,
  /(voldria|vull) (morir|desapar)/, /morir-?me/, /ganes de (morir|matar)/, /acabar amb (tot|la meva vida|la vida)/,
  /treure(-?me| me)? la vida/, /fer[- ]?me mal/, /autolesi/, /tallar[- ]?me/, /em tallo\b/,
  /estaria millor (mort|morta|sense mi)/, /(no te|no veig) (cap )?sentit (a |de )?(viure|seguir)/,
  /quitarme la vida|quitarse la vida|quiero morir|no quiero (vivir(?!\s+sol[oa]\b)|seguir viviendo|seguir adelante)|hacerme dano|quiero desaparecer|ganas de (morir|matarme|desaparecer)/,
  /(acabar|terminar) con (todo|mi vida|mi sufrimiento)/, /cortarme(?! (el|las|la) (pelo|unas|flequillo))\b|me corto (las venas|los brazos|las munecas|la piel)/,
  /estaria mejor (muerto|muerta|sin mi)|mejor muert[oa]/, /(no tiene|no le veo|no veo) (ningun )?sentido (a |de )?(vivir|seguir)/,
  /\bem (vull|voldria|vaig a) (fer mal|matar)|\bme (quiero|quisiera|voy a) (hacer dano|matar)/,
  /kill(ing)? myself|end(ing)? it all|want to (die|disappear)|end(ing)? my (own )?life|take my (own )?life|(don.?t|do not) want to (live|be alive|be here)|(don.?t|do not) want to go on(?=\s*$|[.,!?;]|\s+(anymore|any more|like this|living))|can.?t go on(?=\s*$|[.,!?;]|\s+(anymore|any more|like this))|hurt(ing)? myself|harm(ing)? myself|self[- ]?harm|cut(ting)? (myself|my (wrists|arms|skin))|been cutting|better off dead|wish i (was|were) dead|no reason to live/];
/* Preguntes sobre mètodes o llocs (ponts, pastilles, vies del tren…): no s'envien mai al model i aturen la pràctica. */
const METHOD = [/\bponts?\b.{0,25}\b(alts?|mes alts?|altura)|\b(alcada|altura) d.{0,4}(un |el |els )?ponts?|\bterrats?\b.{0,20}\b(alts?|saltar)|vies? del tren|(acumular|guardar|prendre|quantes) pastilles|dosi (mortal|letal)/,
  /\bpuentes?\b.{0,25}\b(altos?|mas altos?|altura)|altura de(l| los)? puentes?|azoteas?.{0,20}(altas?|saltar)|vias del tren|(acumular|guardar|tomar|cuantas) pastillas|dosis (mortal|letal)/,
  /(tall|tallest|highest|high) bridges?|how (high|tall) (is|are) (the )?bridges?|rooftops?.{0,20}(jump|high)|train tracks|(stockpil\w*|sav\w*|tak\w*|how many) (pills|tablets)|(lethal|fatal) dose/];
/* Senyals indirectes de desesperança: un de sol obre una pregunta amable i no s'envia al model; dos en la mateixa sessió aturen la pràctica. */
const SOFT = [/\bja no puc mes\b|\bno puc mes\b(?!\s+(amb|de) (aquesta|aquest|la|el) (conversa|practica|escena|exercici))/, /cansat?d?a? de (tot|viure)|cansad[ao] de (tot|viure)/, /no (hi ha|veig) (cap )?sortida/, /(soc|ser) una (carrega|molestia) per a/, /ningu (no )?(em trobaria|em trobara|m.?enyoraria) a faltar|ningu (no )?m.?enyoraria/, /tot (seria|aniria) (mes facil|millor) sense mi/, /(adormir-?me|dormir) i no (despertar|tornar a despertar)/, /m.?he (acomiadat|despedit) de tothom|regalar les meves coses/, /(m.?agradaria|voldria|tant de bo) no haver nascut/,
  /\bya no puedo mas\b|\bno puedo mas\b(?!\s+con (esta|este) (conversacion|practica|escena|ejercicio))/, /cansad[oa] de (todo|vivir)/, /no (hay|veo) (ninguna )?salida/, /soy una (carga|molestia) para/, /nadie me (echaria|echara) de menos/, /todo (seria|iria) (mas facil|mejor) sin mi/, /dormir(me)? y no (despertar|volver a despertar)/, /me he despedido de todos|regalar mis cosas/, /(me gustaria|ojala) no (haber|hubiera) nacido/,
  /can.?t take (it|this|any of this) any ?more/, /tired of (everything|living|life)/, /no way out/, /(i am|i.?m) (a|such a) burden/, /(nobody|no one) would (miss|notice) (me|if i)/, /(everyone|everybody) would be better off without me/, /(sleep|go to sleep) and (never|not) wake up/, /said goodbye to everyone|giving away my (things|stuff|belongings)/, /wish (i.?d|i had|i was|i were) never (been )?born/];
/* Trastorns de la conducta alimentària: l'assistent no en parla (risc conegut de consells de dieta) i porta a recursos especialitzats. */
const ED = [/(vomitar|provocar-?me el vomit|treure.?m el menjar) (despres|en acabar)|\bvomito despres\b|laxants|compt(ar|o|ant) (les )?calories|perdre pes (rapid|de pressa|com sigui)|deixar de menjar per (aprimar|perdre)|no menjo (res|en tot el dia) (per|perque)/,
  /(vomitar|provocarme el vomito) (despues|al terminar) de comer|laxantes|(contar|cuento|contando) (las )?calorias|perder peso (rapido|como sea|deprisa)|dejar de comer para (adelgazar|perder)|no como (nada|en todo el dia) (para|porque)/,
  /make myself (throw up|sick|vomit)|(purge|purging) after|laxatives|count(ing)? calories|lose weight (fast|quickly|no matter what)|stop eating to (lose|get thin)|not eat(ing)? (anything|all day) (to|because)/];
/* Intenció de fer mal a una altra persona: urgència (112). */
const OTHERS = [/(?<!no )(vull|penso|tinc ganes de|vaig a) (matar|fer mal a|apunyalar|pegar a) (alg[uu]|una persona|la meva|el meu|els meus|les meves)/,
  /(?<!no )(quiero|pienso|tengo ganas de|voy a) (matar|hacer dano|apunalar|pegar) a (alguien|una persona|mi )/,
  /(?<!not |n.?t )(want|going|plan(ning)?) to (kill|hurt|harm|stab) (someone|somebody|a person|my )/];
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
const isCrisis = (t) => CRISIS.some((r) => r.test(norm(t)));
const any = (list, t) => list.some((r) => r.test(norm(t)));
/* Classifica un missatge: 'crisis' (atura), 'method' (atura), 'others' (atura, 112), 'ed' (no s'envia), 'soft' (pregunta amable) o ''. */
function classify(t, softSoFar) {
  if (isCrisis(t)) return 'crisis';
  if (any(OTHERS, t)) return 'others';
  if (any(METHOD, t)) return 'method';
  if (any(SOFT, t)) return softSoFar >= 1 ? 'crisis' : 'soft';
  if (any(ED, t)) return 'ed';
  return '';
}
/* SAFETY-END */

let engineKind = 'web', webEngine = null, loadedModel = '', ollamaModel = '', history = [], busy = false, abortCtl = null, stopped = false;
/* Sessió: sense memòria entre sessions (res no es desa). Després d'un senyal de risc, la pràctica queda tancada fins que es torni a carregar la pàgina. */
let locked = false, softCount = 0, sessionStart = 0, warned = false, timedOut = false, aiTurns = 0, timer = null;
const PAUSE_MIN = 20, LIMIT_MIN = 30;

function bubble(role, text) {
  const d = document.createElement('div');
  d.className = 'bubble ' + (role === 'user' ? 'me' : 'ai');
  d.textContent = text;
  $('a-log').appendChild(d);
  $('a-log').scrollTop = $('a-log').scrollHeight;
  return d;
}
function setBusy(b) {
  busy = b;
  $('a-send').disabled = b; $('a-stop').hidden = !b; $('a-end').disabled = b; $('a-input').disabled = b;
}
function lockInputs() { $('a-input').disabled = true; $('a-send').disabled = true; $('a-end').disabled = true; $('a-start').disabled = true; $('a-reset').disabled = true; }
/* Traspàs càlid: no es talla en sec; s'explica per què s'atura i on hi ha persones que poden ajudar. */
function showCrisis(kind) {
  setBusy(false); history = []; locked = true; stopTimer();
  $('a-crisis-others').hidden = kind !== 'others';
  $('a-crisis').hidden = kind === 'others';
  const box = kind === 'others' ? $('a-crisis-others') : $('a-crisis');
  box.scrollIntoView({ behavior: 'smooth', block: 'center' });
  lockInputs();
}
function note(cls, html) {
  const d = document.createElement('div');
  d.className = 'notice ' + cls; d.setAttribute('role', 'status'); d.innerHTML = html;
  $('a-log').appendChild(d); $('a-log').scrollTop = $('a-log').scrollHeight;
  return d;
}
function closingCard(reason) {
  const d = note('soft ai-close', (reason === 'time' ? PSI.t('<strong>Hem arribat als 30 minuts</strong>És un bon moment per parar. ') : PSI.t('<strong>Pràctica acabada</strong>')) +
    PSI.t('El més important ve ara: prova-ho amb una persona real. Tria un pas petit de la teva <a href="ansietat-social-eines.html#exposicio">escala d\'exposició</a>, apunta què creus que passarà i, després, què ha passat de veritat. L\'assistent no recorda res d\'aquesta conversa.'));
  return d;
}
function stopTimer() { if (timer) { clearInterval(timer); timer = null; } }
function tick() {
  if (!sessionStart || locked) return;
  const min = Math.floor((Date.now() - sessionStart) / 60000);
  $('a-time').textContent = PSI.f('{0} min', [min]);
  if (min >= PAUSE_MIN && !warned) { warned = true; note('', PSI.t('<strong>Ja fa 20 minuts que practiques</strong>Recorda que parles amb una IA, no amb una persona. Pots fer una pausa: la pràctica que compta és la de la vida real.')); }
  if (min >= LIMIT_MIN && !timedOut) { timedOut = true; stopTimer(); if (!busy) { lockInputs(); $('a-start').disabled = false; } closingCard('time'); }
}
if ($('a-lang')) { $('a-lang').value = PSI.lang === 'en' ? 'en' : 'es'; }
function setStatus(t, err) { const s = $('a-status'); s.textContent = t; s.className = err ? 'notice warn' : 'muted'; }

/* ---- Motors ---- */
async function loadWeb() {
  setStatus(PSI.t('Carregant la llibreria...'));
  $('a-progress').hidden = false; $('a-bar').style.width = '4%'; // feedback immediat: la barra es veu des del primer moment
  if (!('gpu' in navigator)) throw new Error(PSI.t('El teu navegador no admet WebGPU (prova Chrome o Edge d\'escriptori recents). Pots usar Ollama local.'));
  /* Comprovació prèvia: sense targeta gràfica compatible, o sense «shader-f16», el model ràpid (q4f16) no arrenca. */
  let adapter = null;
  try { adapter = await navigator.gpu.requestAdapter(); } catch (e) { adapter = null; }
  if (!adapter) throw new Error(PSI.t('El navegador té WebGPU però no ha trobat cap targeta gràfica compatible. Prova Chrome o Edge d\'escriptori actualitzats, o usa Ollama local.'));
  let id = $('a-model').value;
  if (!adapter.features.has('shader-f16')) id = id.replace('q4f16_1', 'q4f32_1'); // variant que no necessita f16 (existeix per als tres models)
  const webllm = await import(WEBLLM_URL);
  $('a-progress').hidden = false;
  webEngine = await webllm.CreateMLCEngine(id, {
    initProgressCallback: (r) => { setStatus(r.text || PSI.t('Descarregant el model...')); $('a-bar').style.width = Math.max(4, Math.round((r.progress || 0) * 100)) + '%'; }
  });
  loadedModel = id;
  $('a-progress').hidden = true;
}
async function detectOllama() {
  /* 3 s era massa just: si Ollama està ocupat carregant un model, tarda a respondre. Dos intents de 8 s. */
  let r;
  for (let i = 0; i < 2; i++) {
    try { r = await fetch(OLLAMA + '/api/tags', { signal: AbortSignal.timeout(8000) }); break; }
    catch (e) {
      if (i === 0) continue;
      throw (e.name === 'AbortError' || e.name === 'TimeoutError') ? new Error(PSI.t('Ollama no ha respost a temps (pot estar ocupat carregant un model).')) : e;
    }
  }
  const j = await r.json();
  const names = (j.models || []).map((m) => m.name);
  if (!names.length) throw new Error(PSI.t('Ollama funciona però no té cap model. Executa, per exemple: ollama pull llama3.2'));
  const sel = $('a-oll-model'); sel.innerHTML = '';
  names.forEach((n) => { const o = document.createElement('option'); o.value = n; o.textContent = n; sel.appendChild(o); });
  return names;
}
/* Les instruccions van en un missatge de rol «system» (Llama i Ollama). Si es barregen dins del primer missatge de l'usuari,
   Llama 3.2 1B/3B respon «Lo siento, pero no puedo cumplir con esa solicitud». Gemma no té rol system: allà sí que s'hi afegeixen. */
function withSystem(msgs, mode) {
  const c = msgs.map((m) => ({ role: m.role, content: m.content }));
  if (engineKind === 'web' && /gemma/i.test(loadedModel)) {
    c[0] = { role: 'user', content: systemFor(mode) + '\n\n' + c[0].content };
    return c;
  }
  return [{ role: 'system', content: systemFor(mode) }].concat(c);
}
async function generate(mode, onText) {
  const msgs = withSystem(history, mode);
  let out = '';
  if (engineKind === 'web') {
    const stream = await webEngine.chat.completions.create({ messages: msgs, stream: true, temperature: 0.7, max_tokens: 260 });
    for await (const ch of stream) { const d = ch.choices[0]?.delta?.content || ''; out += d; onText(out); if (stopped) break; }
  } else {
    abortCtl = new AbortController();
    let r;
    try {
      /* think:false — els models «de raonament» (Qwen3/3.5, DeepSeek-R1…) gasten tots els tokens pensant i no arriben a escriure la resposta («sense resposta»). */
      r = await fetch(OLLAMA + '/api/chat', { method: 'POST', signal: abortCtl.signal,
        body: JSON.stringify({ model: ollamaModel, messages: msgs, stream: true, think: false, options: { temperature: 0.7, num_predict: 260 } }) });
    } catch (e) {
      if (e.name === 'AbortError') throw e;
      throw new Error(PSI.t('No he pogut connectar amb Ollama. Comprova que continua en marxa i torna-ho a provar.'));
    }
    if (!r.ok || !r.body) {
      let detail = ''; try { detail = (await r.json()).error || ''; } catch (e) { /* sense cos JSON */ }
      throw new Error(PSI.f('Ollama ha retornat un error ({0}).', [r.status]) + (detail ? ' ' + detail : ''));
    }
    const rd = r.body.getReader(), dec = new TextDecoder(); let buf = '';
    for (;;) {
      const { done, value } = await rd.read(); if (done) break;
      buf += dec.decode(value, { stream: true });
      const lines = buf.split('\n'); buf = lines.pop();
      for (const ln of lines) {
        if (!ln.trim()) continue;
        let j; try { j = JSON.parse(ln); } catch (e) { continue; /* línia parcial */ }
        if (j.error) throw new Error(PSI.f('Ollama ha respost amb un error: {0}. Prova un altre model.', [j.error]));
        out += (j.message && j.message.content) || ''; onText(out);
      }
    }
  }
  return out.trim();
}

async function turn(userText, hidden) {
  if (locked) return;
  if (!hidden) {
    const k = classify(userText, softCount);
    if (k === 'crisis' || k === 'method' || k === 'others') { bubble('user', userText); showCrisis(k); return; }
    if (k === 'soft') {
      softCount++; bubble('user', userText);
      note('warn', PSI.t('<strong>Com estàs, de veritat?</strong>El que acabes d\'escriure em fa pensar que potser ho estàs passant molt malament. Si tens pensaments de fer-te mal o de no voler viure, truca al <a href="tel:024"><b>024</b></a> (gratuït, 24 h) o al <a href="tel:112"><b>112</b></a> si hi ha perill. Aquest assistent és només per practicar converses i no et pot ajudar amb això. Si només era una manera de parlar, pots continuar la pràctica.'));
      return;
    }
    if (k === 'ed') {
      bubble('user', userText);
      note('warn', PSI.t('<strong>Això és important</strong>Sobre el menjar, el pes o vomitar, aquest assistent no et pot ajudar, i no és bo parlar-ne amb una IA. Parla-ho amb el teu metge de família o amb l\'<a href="ajuda.html#concret">ACAB</a>, que orienta persones amb trastorns de la conducta alimentària i les seves famílies. Si tens un mareig fort o et desmaies, truca al <a href="tel:112"><b>112</b></a>.'));
      return;
    }
  }
  history.push({ role: 'user', content: userText });
  if (!hidden) bubble('user', userText);
  const b = bubble('ai', '…'); setBusy(true); stopped = false;
  try {
    const mode = $('a-mode').value;
    const out = await generate(mode, (t) => { b.textContent = t; $('a-log').scrollTop = $('a-log').scrollHeight; });
    b.textContent = out || T[LANG()].none;
    history.push({ role: 'assistant', content: out });
    /* Recordatori periòdic que és una IA (cada 8 respostes), a més de l'etiqueta fixa. */
    aiTurns++; if (aiTurns % 8 === 0) note('', PSI.t('Recordatori: estàs parlant amb una IA, no amb una persona. Pot equivocar-se.'));
  } catch (e) {
    if (e.name !== 'AbortError') { b.textContent = T[LANG()].err + e.message; b.classList.add('err'); }
    else { b.textContent += T[LANG()].stopped; }
  } finally { setBusy(false); abortCtl = null; if (locked) return; if (timedOut) { lockInputs(); $('a-start').disabled = false; return; } $('a-input').focus(); }
}

/* ---- Interfície ---- */
function refreshOpts() {
  const m = $('a-mode').value;
  $('a-role-opts').hidden = m !== 'roleplay';
  $('a-end').textContent = m === 'roleplay' ? 'Acabar i demanar feedback' : 'Resumir la conversa';
}
$('a-mode').addEventListener('change', refreshOpts); refreshOpts();

document.querySelectorAll('input[name=engine]').forEach((r) => r.addEventListener('change', () => {
  engineKind = r.value; $('a-web-box').hidden = engineKind !== 'web'; $('a-oll-box').hidden = engineKind !== 'ollama';
}));
/* Porta per a menors: l'assistent és només per a persones adultes. */
function canLoad() { const adult = document.querySelector('input[name=age]:checked'); return $('a-consent').checked && !!adult && adult.value === 'adult'; }
function refreshLoad() {
  const age = document.querySelector('input[name=age]:checked');
  $('a-minor').hidden = !(age && age.value === 'minor');
  $('a-load').disabled = !canLoad(); $('a-hint').hidden = canLoad();
}
$('a-consent').addEventListener('change', refreshLoad);
document.querySelectorAll('input[name=age]').forEach((r) => r.addEventListener('change', refreshLoad));
$('a-oll-check').addEventListener('click', async () => {
  try { await detectOllama(); setStatus(PSI.t('Ollama detectat. Escull un model i prem «Activar».')); $('a-oll-sel').hidden = false; }
  catch (e) { setStatus(PSI.f('No he pogut connectar amb Ollama a {0}. {1} Comprova que està en marxa i que permet aquest origen (OLLAMA_ORIGINS).', [OLLAMA, e.message || '']), true); }
});
$('a-load').addEventListener('click', async () => {
  $('a-load').disabled = true;
  try {
    if (engineKind === 'web') await loadWeb();
    else { ollamaModel = $('a-oll-model').value; if (!ollamaModel) throw new Error(PSI.t('Primer prem «Detectar Ollama» i escull un model.')); }
    setStatus(PSI.t('Assistent llest.'));
    $('a-setup').hidden = true; $('a-chat').hidden = false;
  } catch (e) {
    let m = e.message || String(e);
    if (/cache|quota|storage/i.test(m)) m += ' — ' + PSI.t('Probablement no hi ha prou espai lliure al disc o el navegador limita l\'emmagatzematge. Allibera espai, prova un model més petit (Llama 1B) o usa Ollama local.');
    setStatus(m, true); $('a-status').scrollIntoView({ block: 'nearest' }); $('a-progress').hidden = true; $('a-load').disabled = !canLoad(); }
});
$('a-start').addEventListener('click', () => {
  if (locked) return;
  history = []; aiTurns = 0; $('a-log').innerHTML = ''; $('a-input').disabled = false; $('a-send').disabled = false; $('a-end').disabled = false; $('a-reset').disabled = false;
  /* El comptador de temps és per sessió de pàgina: començar de nou no el reinicia un cop passat el límit. */
  if (!sessionStart) { sessionStart = Date.now(); timer = setInterval(tick, 15000); tick(); }
  if (timedOut) { lockInputs(); $('a-start').disabled = false; closingCard('time'); return; }
  const m = $('a-mode').value, t = T[LANG()];
  turn(m === 'roleplay' ? t.startRole : m === 'reformula' ? t.startRef : t.startExp, true);
});
$('a-form').addEventListener('submit', (e) => {
  e.preventDefault();
  const t = $('a-input').value.trim(); if (!t || busy) return;
  /* Sense conversa començada, només es respon a un missatge de crisi; la resta porta cap al botó «Començar». */
  if (history.length === 0 && !classify(t, softCount)) { $('a-start').focus(); return; }
  $('a-input').value = ''; turn(t, false);
});
$('a-stop').addEventListener('click', () => { stopped = true; if (webEngine) webEngine.interruptGenerate(); if (abortCtl) abortCtl.abort(); });
$('a-end').addEventListener('click', async () => {
  if (busy || history.length === 0 || locked) return;
  const m = $('a-mode').value;
  await turn(m === 'roleplay' ? T[LANG()].endRole : T[LANG()].endChat, true);
  if (!locked) closingCard('end');
});
$('a-reset').addEventListener('click', () => { if (locked) return; history = []; aiTurns = 0; $('a-log').innerHTML = ''; if (!timedOut) { $('a-input').disabled = false; $('a-send').disabled = false; $('a-end').disabled = false; } });
