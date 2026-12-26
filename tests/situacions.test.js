/* Situacions de la vida, cercador de centres, guia per veu a «Eines», imatges per compartir i lectors de pantalla. */
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { ROOT, read, pages } = require('./helpers');

const LANGS = ['', 'es/', 'en/'];
const SITS = ['situacio-ruptura', 'situacio-feina', 'situacio-examens', 'situacio-maternitat', 'situacio-solitud', 'situacio-cuidar',
  'situacio-assetjament', 'situacio-migracio', 'situacio-jubilacio', 'situacio-malaltia',
  'situacio-dol-suicidi', 'situacio-perdua-embaras', 'situacio-violencia-masclista', 'situacio-lgbti', 'situacio-joc-pantalles'];
const ld = (h) => JSON.parse(h.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1])['@graph'];

test('cada situació té les seccions, fonts, ajuda urgent i crida a un professional, en tres llengües', () => {
  for (const l of LANGS) for (const s of SITS) {
    const p = `${l}${s}.html`, h = read(p);
    for (const id of ['normal', 'ajuda', 'quan', 'suport', 'fonts']) assert.ok(h.includes(`id="${id}"`), `${p}: falta la secció ${id}`);
    const src = h.slice(h.indexOf('id="fonts"'));
    assert.ok((src.match(/href="https?:\/\//g) || []).length >= 3, `${p}: calen almenys 3 fonts externes`);
    assert.ok(h.includes('href="tel:112"') && h.includes('href="tel:024"'), `${p}: falta l'ajuda urgent`);
    assert.ok(h.includes('class="card cta-pro"'), `${p}: falta la crida a un professional`);
    const pg = ld(h).find((x) => x['@id'] && x['@id'].endsWith('#webpage'));
    assert.equal(pg['@type'], 'MedicalWebPage', `${p}: tipus de pàgina`);
    assert.equal(pg.breadcrumb.itemListElement.length, 3, `${p}: ruta Inici › Situacions › pàgina`);
  }
  for (const l of LANGS) {
    assert.ok(read(`${l}situacio-ruptura.html`).includes('href="tel:016"'), `${l}: la ruptura ha de donar el 016`);
    assert.ok(read(`${l}situacio-feina.html`).includes('serveiocupacio.gencat.cat'), `${l}: la pèrdua de feina ha d'enllaçar el SOC`);
  }
});

test('el centre de situacions enllaça totes les situacions, i la portada una selecció i «Totes les situacions»', () => {
  const home = read('build/build.py').match(/HOME_SITS = \[([^\]]*)\]/)[1].match(/"([^"]+)"/g).map((x) => x.slice(1, -1));
  assert.ok(home.length >= 6 && home.length <= 9, 'a la portada, entre 6 i 9 situacions');
  for (const l of LANGS) {
    const hub = read(`${l}situacions.html`), idx = read(`${l}index.html`);
    for (const s of SITS) assert.ok(hub.includes(`href="${s}.html"`), `${l}situacions.html: no enllaça ${s}`);
    for (const s of home) assert.ok(idx.includes(`class="sit-chip" href="${s}.html"`), `${l}index.html: no enllaça ${s}`);
    assert.ok(idx.includes('class="sit-chip more" href="situacions.html"'), `${l}index.html: falta «Totes les situacions»`);
  }
});

test('«Centres a prop teu»: dades vàlides, sense enviar la ubicació, avís de llista incompleta i via oficial', () => {
  const js = read('js/data/centres.js');
  const D = JSON.parse(js.slice(js.indexOf('=') + 1, js.lastIndexOf(';')));
  assert.match(D.u, /^\d{4}-\d{2}-\d{2}$/, 'data de les dades');
  const n = {};
  for (const c of D.c) {
    assert.equal(c.length, 7, 'cada centre té 7 camps');
    assert.ok(['cap', 'ac', 'csma', 'csmij'].includes(c[0]), `tipus desconegut: ${c[0]}`);
    assert.ok(c[5] > 40.4 && c[5] < 42.95 && c[6] > 0.1 && c[6] < 3.4, `${c[1]}: coordenades fora de Catalunya`);
    assert.ok(!/^ASSIR/.test(c[1]), `${c[1]}: les unitats ASSIR no són CAP`);
    n[c[0]] = (n[c[0]] || 0) + 1;
  }
  assert.ok(n.cap > 400 && n.ac > 50 && n.csma > 20 && n.csmij > 20, `pocs centres: ${JSON.stringify(n)}`);
  const cj = read('js/centres.js');
  assert.ok(!/fetch\(|XMLHttpRequest|sendBeacon/.test(cj), 'el cercador no ha de fer cap petició de xarxa');
  for (const l of LANGS) {
    const h = read(`${l}trobar-centres.html`);
    assert.ok(h.indexOf('js/data/centres.js') < h.indexOf('js/centres.js'), `${l}: les dades s'han de carregar abans`);
    assert.ok(h.includes('catsalut.gencat.cat/ca/centres-sanitaris/'), `${l}: falta el cercador oficial`);
    assert.ok(h.includes(`datetime="${D.u}"`), `${l}: la data de les dades no coincideix`);
    assert.ok(h.includes('href="tel:112"') && h.includes('href="tel:061"'), `${l}: falten 112 i 061`);
    assert.ok(read(`${l}ajuda.html`).includes('href="trobar-centres.html"'), `${l}ajuda.html: no enllaça el cercador`);
  }
});

test('«Calma\'t ara» funciona fora de línia: tots els seus scripts són a la memòria cau', () => {
  const sw = read('sw.js');
  for (const l of LANGS) {
    const h = read(`${l}calma.html`);
    for (const m of h.matchAll(/<script src="(?:\.\.\/)*(js\/[^"?]+)\?v=[^"]+"/g)) assert.ok(sw.includes(`"${m[1]}?v=`), `${l}calma.html: ${m[1]} no és a la memòria cau`);
  }
});

test('«Eines» ofereix guia per veu a respiració, grounding i relaxació', () => {
  for (const l of LANGS) {
    const h = read(`${l}eines.html`);
    for (const id of ['b-voice', 'g-voice', 'r-voice']) assert.ok(h.includes(`id="${id}"`), `${l}eines.html: falta ${id}`);
    assert.ok(h.indexOf('js/veu.js') > 0 && h.indexOf('js/veu.js') < h.indexOf('js/eines.js'), `${l}eines.html: veu.js ha d'anar abans`);
  }
  const js = read('js/eines.js');
  assert.ok((js.match(/V\.stop\(\)/g) || []).length >= 2, 'eines.js ha d\'aturar la veu en aturar');
});

test('cada pàgina té una imatge per compartir que existeix', () => {
  for (const p of pages()) {
    const m = read(p).match(/<meta property="og:image" content="[^"]*?\/Psicoleg\/([^"]+)">/);
    assert.ok(m, `${p}: falta og:image`);
    assert.ok(fs.existsSync(path.join(ROOT, m[1])), `${p}: no existeix ${m[1]}`);
  }
  assert.ok(read('trastorns/depressio.html').includes('img/og/ca/depressio.png'), 'les fitxes tenen imatge pròpia');
  assert.ok(read('en/situacio-solitud.html').includes('img/og/en/situacio-solitud.png'), 'les situacions tenen imatge pròpia');
});

test('els emojis i les fletxes dels títols, enllaços i botons no es llegeixen en veu alta', () => {
  const EMO = /[\u{1F300}-\u{1FAFF}\u2600-\u27BF\u2190-\u21FF]/u;
  for (const p of pages()) {
    const h = read(p).replace(/<script[\s\S]*?<\/script>/g, '');
    const body = h.slice(h.indexOf('<body'));
    for (const m of body.matchAll(/<(h[1-6]|a|button)\b[^>]*>([\s\S]*?)<\/\1>/g)) {
      const txt = m[2].replace(/<(\w+)[^>]*aria-hidden="true"[^>]*>[\s\S]*?<\/\1>/g, '').replace(/<[^>]+>/g, '');
      assert.ok(!EMO.test(txt), `${p}: «${txt.trim().slice(0, 40)}» llegeix un emoji`);
    }
  }
});

test('revisió: avisos sense JavaScript traduïts, menú amb Esc, cercador amb descripcions, 404 en tres llengües', () => {
  for (const l of ['es/', 'en/']) for (const p of ['cerca.html', 'trobar-centres.html']) {
    const ns = (read(`${l}${p}`).match(/<noscript>([\s\S]*?)<\/noscript>/) || [])[1] || '';
    assert.ok(ns && !/necessita|Pots /.test(ns), `${l}${p}: l'avís sense JavaScript és en català`);
  }
  const main = read('js/main.js');
  assert.ok(/Escape/.test(main) && /menu\.contains\(e\.target\)/.test(main), 'el menú s\'ha de tancar amb Esc i tocant fora');
  global.window = {};
  require(path.join(ROOT, 'js/search/es.js'));
  const mat = window.PSI_INDEX.find((e) => e.u === 'situacio-maternitat.html');
  assert.ok(mat && /posparto/.test(mat.d), 'l\'índex ha d\'incloure el títol i la descripció');
  const nf = read('404.html');
  for (const [lang, home] of [['es', '/Psicoleg/es/index.html'], ['en', '/Psicoleg/en/index.html']])
    assert.ok(nf.includes(`lang="${lang}"`) && nf.includes(`href="${home}"`), `404: falta la part en ${lang}`);
});

test('el missatge de risc del PHQ-9 enllaça el pla de seguretat en les tres llengües', () => {
  assert.ok(/Gràcies per ser sincer[\s\S]{0,700}pla-seguretat\.html/.test(read('js/cribratges.js')), 'ca');
  for (const l of ['es', 'en']) assert.ok(/(sincero\/a|being honest)[\s\S]{0,800}pla-seguretat\.html/.test(read(`js/lang/${l}.js`)), l);
});

test('situacions noves: telèfons i recursos verificats en tres llengües', () => {
  for (const l of LANGS) {
    const a = read(`${l}situacio-assetjament.html`);
    for (const t of ['900923098', '017', '116111', '900202010']) assert.ok(a.includes(`href="tel:${t}"`), `${l}assetjament: falta el ${t}`);
    assert.ok(read(`${l}situacio-migracio.html`).includes('catsalut.gencat.cat/ca/coneix-catsalut/acces-sistema-salut/'), `${l}migració: falta l'accés a la sanitat pública`);
    assert.ok(read(`${l}situacio-malaltia.html`).includes('programa-pacient-expert-catalunya'), `${l}malaltia: falta el Programa Pacient Expert`);
    assert.ok(read(`${l}situacio-jubilacio.html`).includes('voluntariat.gencat.cat'), `${l}jubilació: falta el voluntariat`);
  }
  const phones = read('scripts/check-links.py');
  assert.ok(phones.includes('"900923098"') && phones.includes('"017"'), 'els telèfons nous han de ser a la llista de verificats');
});

test('títols de pàgina curts (65 caràcters com a molt) i icona PNG de reserva', () => {
  const llargs = pages().filter((p) => p !== '404.html').map((p) => [p, read(p).match(/<title>([\s\S]*?)<\/title>/)[1]
    .replace(/&amp;/g, '&').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"')]).filter(([, t]) => [...t].length > 65);
  assert.deepEqual(llargs, [], 'títols massa llargs');
  for (const l of LANGS) assert.ok(read(`${l}index.html`).includes('img/favicon-32.png'), `${l}: falta la icona PNG`);
  assert.ok(fs.existsSync(path.join(ROOT, 'img/favicon-32.png')), 'img/favicon-32.png');
  assert.ok(read('sw.js').includes('img/favicon-32.png'), 'la icona PNG ha de funcionar fora de línia');
});

test('avís quan les dades dels centres són antigues, i fulls per a la revisió nativa', () => {
  const b = read('build/build.py');
  assert.ok(/CENTRES_AGE > 183/.test(b) && /scripts\/centres-salut\.py/.test(b), 'la compilació ha d\'avisar si les dades tenen més de sis mesos');
  for (const l of ['es', 'en']) assert.ok(fs.existsSync(path.join(ROOT, `notes/revisio-traduccions-${l}.xlsx`)), `falta el full de revisió ${l}`);
});

test('«Trobar ajuda»: el 116 111 és Infància Respon (a Catalunya), no l\'ANAR', () => {
  for (const l of LANGS) {
    const h = read(`${l}ajuda.html`);
    const anar = h.match(/<h3>ANAR[^<]*<\/h3><p>([^<]*)<\/p>/);
    assert.ok(anar && !anar[1].includes('116'), `${l}ajuda.html: la fitxa de l'ANAR no ha de donar el 116 111`);
    assert.ok(/<h3>Infància Respon[^<]*<\/h3><p>[^<]*<\/p><\/div><a class="num blue" href="tel:116111"/.test(h), `${l}ajuda.html: falta Infància Respon amb el 116 111`);
  }
});

test('cinc situacions noves: telèfons verificats, sortida ràpida a la violència masclista i ajuda per a familiars', () => {
  for (const l of LANGS) {
    const v = read(`${l}situacio-violencia-masclista.html`);
    for (const t of ['900900120', '016', '112']) assert.ok(v.includes(`href="tel:${t}"`), `${l}violència masclista: falta el ${t}`);
    assert.ok(v.includes('data-quick-exit'), `${l}violència masclista: cal la sortida ràpida`);
    assert.ok(read(`${l}situacio-joc-pantalles.html`).includes('href="tel:900900540"'), `${l}joc: falta la Línia Verda`);
    assert.ok(read(`${l}situacio-joc-pantalles.html`).includes('ordenacionjuego.es'), `${l}joc: falta l'autoprohibició del joc en línia`);
    assert.ok(read(`${l}situacio-dol-suicidi.html`).includes('dsas.org'), `${l}dol per suïcidi: falta l'associació de supervivents`);
    assert.ok(read(`${l}situacio-lgbti.html`).includes('xarxa-sai'), `${l}LGBTI+: falta la Xarxa SAI`);
    assert.ok(read(`${l}situacio-perdua-embaras.html`).includes('petitsambllum.org'), `${l}pèrdua d'un embaràs: falta el suport a famílies`);
  }
  const phones = read('scripts/check-links.py');
  assert.ok(phones.includes('"900900120"') && phones.includes('"900900540"'), 'els telèfons nous han de ser a la llista de verificats');
});

test('fàcil de llegir: tres pàgines en tres llengües, enllaçades amb la versió completa i amb el mateix pla de seguretat', () => {
  const PAIRS = [['ajuda.html', 'ajuda-facil.html'], ['calma.html', 'calma-facil.html'], ['pla-seguretat.html', 'pla-seguretat-facil.html']];
  for (const l of LANGS) for (const [full, easy] of PAIRS) {
    const f = read(`${l}${full}`), e = read(`${l}${easy}`);
    assert.ok(f.includes(`href="${easy}"`), `${l}${full}: no enllaça la versió fàcil`);
    assert.ok(e.includes(`href="${full}"`), `${l}${easy}: no enllaça la versió completa`);
    assert.ok(e.includes('class="notice soft facil-note"'), `${l}${easy}: falta l'avís que és un esborrany pendent de validar`);
    assert.ok(e.includes('href="tel:112"'), `${l}${easy}: falta el 112`);
  }
  for (const l of LANGS) {
    assert.ok(read(`${l}ajuda-facil.html`).includes('data-quick-exit'), `${l}ajuda-facil.html: cal la sortida ràpida`);
    const ps = read(`${l}pla-seguretat-facil.html`);
    assert.ok(ps.includes('data-quick-exit') && ps.includes('js/seguretat.js'), `${l}pla-seguretat-facil.html: sortida ràpida i el mateix script`);
    const ids = [...read('js/seguretat.js').matchAll(/\$\('([a-z-]+)'\)/g)].map((m) => m[1]);
    for (const id of new Set(ids)) assert.ok(ps.includes(`id="${id}"`), `${l}pla-seguretat-facil.html: falta #${id}, que fa servir seguretat.js`);
    for (const f of ['warn', 'cope', 'places', 'safe', 'why']) assert.ok(ps.includes(`id="ps-${f}"`), `${l}: falta el camp ps-${f}`);
  }
  assert.ok(read('sw.js').includes('"calma-facil.html"'), '«Calma\'t ara» fàcil ha de funcionar fora de línia');
  for (const l of LANGS) for (const [, easy] of PAIRS) {
    assert.ok(!/Lectura Fàcil|Lectura Fácil|Easy Read\b/.test(read(`${l}${easy}`)), `${l}${easy}: sense la marca Lectura Fàcil fins que es validi`);
  }
});
