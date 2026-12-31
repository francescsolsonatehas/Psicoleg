/* Utilitats compartides per les proves: carreguen el codi del web amb stubs mínims, sense navegador. */
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.join(__dirname, '..');
const read = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');
const id = (s) => s;
const fmt = (s, a) => s.replace(/\{(\d+)\}/g, (m, i) => a[+i]);

/** Diccionari de traduccions del JavaScript (js/lang/<lang>.js). */
function dict(lang) {
  const w = {};
  vm.runInNewContext(read(`js/lang/${lang}.js`), { window: w });
  return w.PSI_DICT;
}

/** Lògica dels qüestionaris (js/cribratges-logica.js), amb els textos en català. */
function cribratges() {
  const w = {};
  vm.runInNewContext(read('js/cribratges-logica.js'), { window: w, PSI: { t: id, f: fmt, lang: 'ca' } });
  return w.PSI_CRIB;
}

/** Detecció de crisi de l'assistent (js/assistent.js): retorna la funció isCrisis. */
function isCrisis() {
  const src = read('js/assistent.js');
  const a = src.indexOf('const CRISIS = [');
  const b = src.indexOf('\n', src.indexOf('const isCrisis'));
  if (a < 0 || b < 0) throw new Error("No trobo CRISIS / isCrisis a js/assistent.js");
  const ctx = vm.createContext({});
  vm.runInContext(src.slice(a, b) + '\nthis.isCrisis = isCrisis;', ctx);
  return ctx.isCrisis;
}

/** Bloc de seguretat de l'assistent (entre SAFETY-START i SAFETY-END): classify, isCrisis i les llistes. */
function safety() {
  const src = read('js/assistent.js');
  const a = src.indexOf('/* SAFETY-START');
  const b = src.indexOf('/* SAFETY-END */');
  if (a < 0 || b < 0) throw new Error("No trobo SAFETY-START / SAFETY-END a js/assistent.js");
  const ctx = vm.createContext({});
  vm.runInContext(src.slice(a, b) + '\nthis.classify = classify; this.isCrisis = isCrisis;', ctx);
  return { classify: ctx.classify, isCrisis: ctx.isCrisis };
}

/** Totes les pàgines HTML generades (ca, es, en). */
function pages() {
  const out = [];
  const walk = (dir) => {
    for (const f of fs.readdirSync(path.join(ROOT, dir), { withFileTypes: true })) {
      const rel = dir ? `${dir}/${f.name}` : f.name;
      if (f.isDirectory()) { if (!['.git', 'build', 'scripts', 'notes', 'tests', '.github', 'node_modules', 'js', 'css', 'fonts', 'img'].includes(f.name)) walk(rel); }
      else if (f.name.endsWith('.html')) out.push(rel);
    }
  };
  walk('');
  return out.sort();
}

module.exports = { ROOT, read, dict, cribratges, isCrisis, safety, pages };
