/* Mindfulness i autocompassió, eines noves de TCC (temps de preocupació i resolució de problemes) i guies d'autoajuda gratuïtes. */
const test = require('node:test');
const assert = require('node:assert/strict');
const { read } = require('./helpers');

const LANGS = ['', 'es/', 'en/'];
const ids = (h) => new Set([...h.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]));
const usedIds = (js) => [...new Set([...js.matchAll(/\$\('([\w-]+)'\)/g)].map((m) => m[1]))];

test('cada pràctica guiada té passos amb durada, i la durada anunciada quadra amb la suma', () => {
  for (const l of LANGS) {
    const p = `${l}mindfulness.html`, h = read(p);
    assert.ok(h.includes('js/veu.js') && h.includes('js/practiques.js'), `${p}: falten els scripts`);
    const blocks = h.split('class="tool practica"').slice(1);
    assert.ok(blocks.length >= 5, `${p}: calen almenys cinc pràctiques`);
    for (const b of blocks) {
      const secs = [...b.matchAll(/<li data-s="(\d+)"/g)].map((m) => +m[1]);
      assert.ok(secs.length >= 1, `${p}: una pràctica sense passos`);
      for (const c of ['pr-now', 'pr-btn', 'pr-stop', 'pr-end', 'pr-bell', 'veu-v']) assert.ok(b.includes(c), `${p}: falta .${c}`);
      const badge = b.match(/class="badge">([\d-]+) min</)[1];
      if (b.includes('data-fill')) assert.ok(b.includes('class="pr-min"'), `${p}: el temporitzador necessita la durada`);
      else assert.equal(secs.reduce((a, x) => a + x, 0), +badge * 60, `${p}: la pràctica de ${badge} min no suma ${badge} min`);
    }
    const src = h.slice(h.indexOf('id="fonts"'));
    assert.ok((src.match(/href="https?:\/\//g) || []).length >= 3, `${p}: calen almenys 3 fonts externes`);
    assert.ok(h.includes('href="tel:024"') && h.includes('calma.html'), `${p}: falta l'avís per a moments de crisi`);
  }
});

test('les eines de TCC noves tenen tots els elements que fa servir el JavaScript', () => {
  const need = usedIds(read('js/tcc.js'));
  for (const x of ['w-txt', 'w-list', 'rp-p', 'rp-list']) assert.ok(need.includes(x), `tcc.js no fa servir #${x}`);
  for (const l of LANGS) {
    const p = `${l}eines-tcc.html`, have = ids(read(p));
    for (const x of need) assert.ok(have.has(x), `${p}: falta #${x}`);
    assert.ok(have.has('preocupacio') && have.has('problemes'), `${p}: falten les àncores de les eines`);
  }
});

test('les dades noves surten a «Les meves dades» i es poden recordar', () => {
  const d = read('js/dades.js');
  for (const k of ['psi-worry', 'psi-problems']) assert.ok(d.includes(`k:'${k}'`), `dades.js: falta ${k}`);
  assert.ok(read('js/tcc.js').includes("WK='psi-worry'") && read('js/tcc.js').includes("RK='psi-problems'"), 'claus de desament');
  for (const l of LANGS) {
    const h = read(`${l}meves-dades.html`);
    for (const v of ['preocupacio', 'mindfulness']) {
      assert.ok(h.includes(`<option value="${v}">`), `${l}meves-dades.html: falta el recordatori ${v}`);
      assert.ok(d.includes(`${v}:[`), `dades.js: falta el missatge del recordatori ${v}`);
    }
  }
});

test('les pàgines noves estan enllaçades i la de guies gratuïtes enllaça fonts públiques', () => {
  for (const l of LANGS) {
    const e = read(`${l}eines.html`);
    assert.ok(e.includes('href="mindfulness.html"') && e.includes('href="recursos-autoajuda.html"'), `${l}eines.html: falten enllaços`);
    assert.ok(read(`${l}index.html`).includes('href="mindfulness.html"'), `${l}index.html: falta mindfulness`);
    assert.ok(read(`${l}trastorns/ansietat-generalitzada.html`).includes('eines-tcc.html#preocupacio'), `${l}: la fitxa d'ansietat no enllaça el temps de preocupació`);
    assert.ok(read(`${l}trastorns/depressio.html`).includes('mindfulness.html'), `${l}: la fitxa de depressió no enllaça el mindfulness`);
    const r = read(`${l}recursos-autoajuda.html`);
    for (const u of ['sspa.juntadeandalucia.es', 'cci.health.wa.gov.au', 'who.int', 'nhs.uk']) assert.ok(r.includes(u), `${l}recursos-autoajuda.html: falta ${u}`);
  }
});
