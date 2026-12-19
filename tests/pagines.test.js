/* Estructura de seguretat de les pàgines generades (en català, castellà i anglès). */
const test = require('node:test');
const assert = require('node:assert/strict');
const { read, pages } = require('./helpers');

const ALL = pages();
const SHEETS = ALL.filter((p) => /(^|\/)trastorns\/[^/]+\.html$/.test(p));

test('totes les pàgines tenen la barra d\'ajuda urgent (112 i 024) i noindex', () => {
  assert.ok(ALL.length > 100, `només ${ALL.length} pàgines`);
  for (const p of ALL) {
    const h = read(p);
    assert.ok(h.includes('class="sos"') && h.includes('href="tel:112"') && h.includes('href="tel:024"'), `${p}: falta la barra d'ajuda`);
    assert.ok(/<meta name="robots" content="[^"]*noindex/.test(h), `${p}: falta noindex`);
  }
});

test('cada fitxa té índex, fonts amb enllaç, avís d\'ajuda urgent i botó d\'imprimir', () => {
  assert.equal(SHEETS.length, 66, '22 fitxes × 3 idiomes');
  for (const p of SHEETS) {
    const h = read(p);
    assert.ok(h.includes('class="toc"'), `${p}: sense índex`);
    const src = h.slice(h.indexOf('id="fonts"'));
    assert.ok(h.includes('id="fonts"') && (src.match(/<li><a href="https:\/\//g) || []).length >= 2, `${p}: menys de 2 fonts`);
    assert.ok(h.includes('ajuda.html#perill'), `${p}: sense enllaç d'ajuda urgent`);
    assert.ok(h.includes('data-print'), `${p}: sense botó d'imprimir`);
    for (const a of h.matchAll(/href="#([\w-]+)"/g)) assert.ok(h.includes(`id="${a[1]}"`), `${p}: àncora #${a[1]} sense destí`);
  }
});

test('la sortida ràpida només surt a les pàgines sensibles', () => {
  const src = read('build/build.py');
  const set = new Set(src.match(/QUICK_EXIT = \{([^}]*)\}/)[1].match(/"([^"]+)"/g).map((s) => s.slice(1, -1)));
  assert.ok(set.size >= 5);
  for (const p of ALL) {
    const base = p.replace(/^(es|en)\//, '');
    assert.equal(read(p).includes('data-quick-exit'), set.has(base), `${p}`);
  }
});

test('«Calma\'t ara» existeix en els tres idiomes i porta telèfons', () => {
  for (const p of ['calma.html', 'es/calma.html', 'en/calma.html']) {
    const h = read(p);
    for (const t of ['tel:112', 'tel:024', 'tel:717003717', 'tel:061']) assert.ok(h.includes(t), `${p}: falta ${t}`);
    assert.ok(h.includes('id="c-circle"') && h.includes('id="c-g-next"'), `${p}: falta la respiració o el grounding`);
  }
});
