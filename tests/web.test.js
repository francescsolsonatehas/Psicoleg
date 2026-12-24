/* Captació, cercadors i fora de línia: pàgina «Parlar amb un professional», dades estructurades,
   versions dels fitxers, service worker i coherència amb INDEXABLE (build/data.py). */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { ROOT, read, pages } = require('./helpers');

const ALL = pages();
const SHEETS = ALL.filter((p) => /(^|\/)trastorns\/[^/]+\.html$/.test(p));
const data = read('build/data.py');
const INDEXABLE = /^INDEXABLE = True/m.test(data);
const sha8 = (rel) => crypto.createHash('sha1').update(fs.readFileSync(path.join(ROOT, rel))).digest('hex').slice(0, 8);

test('«Parlar amb un professional» existeix en tres llengües i manté l\'avís de perill', () => {
  for (const p of ['professional.html', 'es/professional.html', 'en/professional.html']) {
    const h = read(p);
    assert.ok(h.includes('href="tel:112"') && h.includes('href="tel:024"'), `${p}: falta l'avís de perill`);
    for (const id of ['on-comencar', 'confianca', 'alerta', 'preguntes', 'primera-visita', 'preparar']) assert.ok(h.includes(`id="${id}"`), `${p}: falta #${id}`);
    assert.ok(h.includes('https://www.copc.cat'), `${p}: falta l'enllaç per comprovar la col·legiació`);
  }
});

test('cada fitxa convida a parlar amb un professional, abans de l\'avís d\'ajuda urgent', () => {
  for (const p of SHEETS) {
    const h = read(p);
    const cta = h.indexOf('class="card cta-pro"');
    assert.ok(cta > 0 && /href="\.\.\/professional\.html(#visita)?"/.test(h), `${p}: sense crida`);
    assert.ok(cta < h.indexOf('ajuda.html#perill'), `${p}: la crida ha d'anar abans de l'avís urgent`);
  }
});

test('dades estructurades vàlides a cada pàgina (i MedicalWebPage a les fitxes)', () => {
  for (const p of ALL) {
    if (p === '404.html') continue;
    const m = [...read(p).matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
    assert.equal(m.length, 1, `${p}: ${m.length} blocs JSON-LD`);
    const g = JSON.parse(m[0][1])['@graph'];
    const pg = g.find((x) => x['@id'] && x['@id'].endsWith('#webpage'));
    assert.ok(pg && pg.name && pg.inLanguage, `${p}: falta la pàgina`);
    if (SHEETS.includes(p)) assert.equal(pg['@type'], 'MedicalWebPage', p);
  }
});

test('els CSS i JS porten la versió del seu contingut (?v=)', () => {
  let n = 0;
  for (const p of ALL) {
    const h = read(p);
    for (const m of h.matchAll(/(?:src|href)="((?:\/Psicoleg\/|(?:\.\.\/)*)((?:css|js)\/[^"?#]+\.(?:css|js)))(\?v=([0-9a-f]+))?"/g)) {
      assert.ok(m[4], `${p}: ${m[2]} sense versió`);
      assert.equal(m[4], sha8(m[2]), `${p}: versió desfasada de ${m[2]}`);
      n++;
    }
  }
  assert.ok(n > 500);
});

test('service worker i manifest: tot el que es desa per fer servir sense connexió existeix', () => {
  const sw = read('sw.js');
  const pre = JSON.parse(sw.match(/var PRECACHE=(\[.*?\]);/)[1]);
  assert.ok(pre.includes('calma.html') && pre.includes('es/ajuda.html') && pre.includes('en/calma.html'));
  for (const u of pre) {
    const [f, q] = u.split('?v=');
    assert.ok(fs.existsSync(path.join(ROOT, f)), `falta ${f}`);
    if (q) assert.equal(q, sha8(f), `versió desfasada de ${f} al service worker`);
  }
  const noCache = JSON.parse(sw.match(/var NO_CACHE=(\[.*?\]);/)[1]);
  assert.ok(noCache.includes('trastorns/autolesions-suicidi.html') && noCache.includes('en/trastorns/autolesions-suicidi.html'));
  const man = JSON.parse(read('manifest.webmanifest'));
  for (const i of man.icons) assert.ok(fs.existsSync(path.join(ROOT, i.src)), `falta ${i.src}`);
});

test('indexació coherent amb INDEXABLE', () => {
  const sitemap = fs.existsSync(path.join(ROOT, 'sitemap.xml'));
  assert.equal(sitemap, INDEXABLE, 'sitemap.xml només si INDEXABLE = True');
  assert.ok(!fs.existsSync(path.join(ROOT, 'robots.txt')), 'a GitHub Pages el robots.txt d\'una subcarpeta no serveix');
  for (const p of ALL) {
    const noindex = /<meta name="robots" content="noindex/.test(read(p));
    assert.equal(noindex, !INDEXABLE || p === '404.html', `${p}: robots`);
  }
});

/* Revisió estàtica d'accessibilitat i estructura (abans era un script fora del repositori). */
test('accessibilitat bàsica: ids únics, imatges amb alt, camps amb etiqueta, encapçalaments sense salts', () => {
  for (const p of ALL) {
    const h = read(p).replace(/<script[\s\S]*?<\/script>/g, '').replace(/<svg[\s\S]*?<\/svg>/g, '');
    assert.match(h, /<html lang="(ca|es|en)">/, `${p}: sense lang`);
    const ids = [...h.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
    const dup = ids.filter((x, i) => ids.indexOf(x) !== i);
    assert.deepEqual(dup, [], `${p}: ids repetits`);
    for (const m of h.matchAll(/<img\b[^>]*>/g)) assert.match(m[0], /\salt="/, `${p}: imatge sense alt`);
    for (const m of h.matchAll(/<(input|select|textarea)\b([^>]*)>/g)) {
      const a = m[2];
      if (/type="(hidden|submit|button|radio|checkbox)"/.test(a)) continue;
      const id = (a.match(/\sid="([^"]+)"/) || [])[1];
      assert.ok(/aria-label=/.test(a) || (id && h.includes(`for="${id}"`)), `${p}: camp sense etiqueta (${id || m[1]})`);
    }
    const main = h.slice(h.indexOf('<main'), h.indexOf('</main>'));
    let prev = 1;
    for (const m of main.matchAll(/<h([1-6])\b/g)) {
      const lv = +m[1];
      assert.ok(lv <= prev + 1, `${p}: salta de h${prev} a h${lv}`);
      prev = lv;
    }
  }
});
