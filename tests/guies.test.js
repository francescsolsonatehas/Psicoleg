/* Guies de preguntes freqüents, pla de seguretat i opcions de «Calma't ara». */
const test = require('node:test');
const assert = require('node:assert/strict');
const { read } = require('./helpers');

const LANGS = ['', 'es/', 'en/'];
const GUIDES = ['psicoleg-o-psiquiatre', 'quan-anar-al-psicoleg', 'terapia-en-linia', 'que-es-la-tcc', 'hipnosi'];
const ld = (h) => JSON.parse(h.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1])['@graph'];

test('cada guia existeix en tres llengües, amb fonts, ajuda urgent i crida a un professional', () => {
  for (const l of LANGS) for (const g of GUIDES) {
    const p = `${l}${g}.html`, h = read(p);
    const src = h.slice(h.indexOf('id="fonts"'));
    assert.ok((src.match(/href="https?:\/\//g) || []).length >= 3, `${p}: calen almenys 3 fonts externes`);
    assert.ok(h.includes('href="tel:112"') && h.includes('href="tel:024"'), `${p}: falta l'ajuda urgent`);
    assert.ok(h.indexOf('class="card cta-pro"') < h.indexOf('ajuda.html#perill'), `${p}: la crida ha d'anar abans de l'avís urgent`);
    const pg = ld(h).find((x) => x['@id'] && x['@id'].endsWith('#webpage'));
    assert.equal(pg['@type'], 'MedicalWebPage', `${p}: tipus de pàgina`);
    assert.equal(pg.breadcrumb.itemListElement.length, 3, `${p}: ruta Inici › Professional › guia`);
  }
});

test('«Parlar amb un professional» enllaça totes les guies', () => {
  for (const l of LANGS) {
    const h = read(`${l}professional.html`);
    for (const g of GUIDES) assert.ok(h.includes(`href="${g}.html"`), `${l}professional.html: no enllaça ${g}`);
  }
});

test('el pla de seguretat és privat: sortida ràpida, no es desa a la memòria cau i és a la còpia de seguretat', () => {
  const sw = read('sw.js');
  const noCache = JSON.parse(sw.match(/var NO_CACHE=(\[.*?\]);/)[1]);
  for (const l of LANGS) {
    const p = `${l}pla-seguretat.html`, h = read(p);
    assert.ok(h.includes('js/sortida.js'), `${p}: falta la sortida ràpida`);
    assert.ok(noCache.includes(p), `${p}: no pot anar a la memòria cau del service worker`);
    assert.ok(h.includes('href="tel:112"') && h.includes('href="tel:024"'), `${p}: falta l'ajuda urgent`);
    assert.ok(!h.includes('cta-pro'), `${p}: en una pàgina de crisi no hi ha crides comercials`);
    for (const id of ['ps-warn', 'ps-cope', 'ps-places', 'ps-people', 'ps-pros', 'ps-safe', 'ps-why']) assert.ok(h.includes(`id="${id}"`), `${p}: falta #${id}`);
  }
  assert.ok(read('js/dades.js').includes("k:'psi-safety'"), 'el pla ha de sortir a «Les meves dades»');
  assert.ok(read('js/seguretat.js').includes("K='psi-safety'"), 'clau de desament');
});

test('«Calma\'t ara» ofereix guia per veu i vibració, i el pla de seguretat hi és enllaçat', () => {
  for (const l of LANGS) {
    const h = read(`${l}calma.html`);
    assert.ok(h.includes('id="c-voice"') && h.includes('id="c-vib"'), `${l}calma.html: falten les opcions`);
    assert.ok(h.includes('href="pla-seguretat.html"'), `${l}calma.html: falta l'enllaç al pla`);
  }
  const js = read('js/veu.js');
  assert.ok(/pagehide/.test(js) && /synth\.cancel\(\)/.test(js), 'la veu s\'ha d\'aturar en sortir o aturar');
  assert.ok(/V\.stop\(\)/.test(read('js/calma.js')), 'calma.js ha d\'aturar la veu en aturar');
  for (const l of LANGS) {
    const h = read(`${l}calma.html`);
    assert.ok(h.indexOf('js/veu.js') > 0 && h.indexOf('js/veu.js') < h.indexOf('js/calma.js'), `${l}calma.html: veu.js ha d'anar abans de calma.js`);
  }
});
