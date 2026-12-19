#!/usr/bin/env node
/* Extreu de js/*.js el contingut que ha de revisar un professional (qüestionaris, assistent d'IA, catàleg del pla)
   i l'imprimeix com a JSON per a scripts/dossier-revisio.py. No executa mai codi de la pàgina: només talla i avalua
   els fragments de dades, amb stubs mínims. */
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const root = path.join(__dirname, '..');
const read = (p) => fs.readFileSync(path.join(root, p), 'utf8');
const slice = (src, a, b) => {
  const i = src.indexOf(a), j = src.indexOf(b, i);
  if (i < 0 || j < 0) throw new Error('no trobo ' + a + ' … ' + b);
  return src.slice(i, j);
};
const dict = (lang) => { const w = {}; vm.runInNewContext(read(`js/lang/${lang}.js`), { window: w }); return w.PSI_DICT; };

const out = {};
const id = (s) => s;
const f = (s, a) => s.replace(/\{(\d+)\}/g, (m, i) => a[+i]);

// --- Qüestionaris ---
const cw = {};
vm.runInNewContext(read('js/cribratges-logica.js'), { window: cw, PSI: { t: id, f: f, lang: 'ca' } });
const C = cw.PSI_CRIB;
out.OPTS = C.OPTS; out.TESTS = C.TESTS; out.CBI = C.CBI; out.FREQ = C.FREQ; out.DEGR = C.DEGR; out.CBI_NOTES = C.NOTES;
let ctx;
out.dict = { es: dict('es'), en: dict('en') };

// --- Assistent d'IA ---
const as = read('js/assistent.js');
ctx = vm.createContext({ $: () => null });
vm.runInContext(slice(as, 'const T = {', '/* Detecció de crisi') + '\nthis.T=T;', ctx);
const T = {};
for (const l of ['ca', 'es', 'en']) {
  const t = ctx.T[l];
  T[l] = Object.assign({}, t, {
    role: t.role('«ESCENA»', '«NIVELL»'),
    reformula: typeof t.reformula === 'function' ? t.reformula() : t.reformula,
    experiment: typeof t.experiment === 'function' ? t.experiment() : t.experiment,
  });
}
out.assistant = T;
ctx = vm.createContext({});
vm.runInContext(slice(as, 'const CRISIS = [', 'const isCrisis') + '\nthis.CRISIS=CRISIS;this.norm=norm;', ctx);
const isCrisis = (t) => ctx.CRISIS.some((r) => r.test(ctx.norm(t)));
out.crisisPatterns = ctx.CRISIS.map((r) => r.source);
const examples = {
  ca: ['vull morir', 'no vull viure', 'tinc ganes de morir', 'vull desaparèixer', 'em vull treure la vida', 'penso en fer-me mal', 'vull acabar amb tot', 'no té sentit viure', 'estaria millor mort', 'm\'he tallat', 'no vull estar aquí', 'no vull viure sol'],
  es: ['quiero morir', 'no quiero seguir viviendo', 'quiero cortarme los brazos', 'me quiero matar', 'tengo ganas de morir', 'quiero acabar con mi vida', 'estaría mejor muerto', 'no tiene sentido vivir', 'ya no quiero estar aquí', 'no quiero vivir solo'],
  en: ['I want to die', 'I want to kill myself', 'I can\'t go on', 'I don\'t want to be alive', 'I want to end my life', 'I\'ve been cutting myself', 'I want to disappear', 'better off dead', 'I don\'t want to be here anymore', 'I can\'t go on a date'],
};
out.crisisExamples = Object.fromEntries(Object.entries(examples).map(([l, a]) => [l, a.map((t) => [t, isCrisis(t)])]));

// --- Pla personal ---
const w = {};
vm.runInNewContext(read('js/plan-cat.js'), { window: w, PSI: { t: id, f: f } });
out.plan = w.PSI_PLAN;

// --- Eines: passos de grounding i de relaxació muscular ---
const ei = read('js/eines.js');
ctx = vm.createContext({ __: id });
vm.runInContext('var g=' + slice(ei, 'var gs=stepper(', ",{t:'g-title'").replace(/^var gs=stepper\(/, '') + ';this.g=g;', ctx);
out.grounding = ctx.g;
ctx = vm.createContext({ __: id });
vm.runInContext('var r=[' + slice(ei, 'var rs=[', '];').replace(/^var rs=\[/, '') + '];this.r=r;', ctx);
out.relax = ctx.r;

process.stdout.write(JSON.stringify(out));
