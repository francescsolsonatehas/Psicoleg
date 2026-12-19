/* Puntuació dels qüestionaris: llindars, ítem de seguretat i CBI (inclòs el text validat en castellà). */
const test = require('node:test');
const assert = require('node:assert/strict');
const { cribratges, dict } = require('./helpers');

const C = cribratges();
/* Les dades vénen d'un context vm: es copien perquè deepStrictEqual no compari prototips d'un altre context. */
const arr = (a) => Array.from(a);
const answers = (n, sum, max = 3) => { const a = Array(n).fill(0); let s = sum; for (let i = 0; i < n && s > 0; i++) { a[i] = Math.min(max, s); s -= a[i]; } return a; };

test('PHQ-9: 9 ítems, 4 opcions de resposta', () => {
  assert.equal(C.TESTS.phq.items.length, 9);
  assert.equal(C.OPTS.length, 4);
});

test('PHQ-9: franges 0-4, 5-9, 10-14, 15-19 i 20-27', () => {
  const cases = [[0, 'Mínim'], [4, 'Mínim'], [5, 'Lleu'], [9, 'Lleu'], [10, 'Moderat'], [14, 'Moderat'], [15, 'Moderadament greu'], [19, 'Moderadament greu'], [20, 'Greu'], [27, 'Greu']];
  for (const [sum, name] of cases) {
    const vals = answers(8, Math.min(sum, 24)); vals.push(Math.max(0, sum - 24));
    const r = C.scoreQ('phq', vals);
    assert.equal(r.sum, sum); assert.equal(r.missing, 0); assert.equal(r.band[1], name, `suma ${sum}`);
  }
});

test("PHQ-9: l'ítem 9 positiu activa l'avís de seguretat encara que la puntuació sigui mínima", () => {
  const r = C.scoreQ('phq', [0, 0, 0, 0, 0, 0, 0, 0, 1]);
  assert.equal(r.risk, true); assert.equal(r.band[1], 'Mínim');
  assert.equal(C.scoreQ('phq', [3, 3, 3, 3, 3, 3, 3, 3, 0]).risk, false);
});

test('PHQ-9: respostes que falten', () => {
  const r = C.scoreQ('phq', [1, null, 2, '', 0, 0, 0, 0, 0]);
  assert.equal(r.missing, 2); assert.equal(r.band, null);
});

test('GAD-7: 7 ítems i franges 0-4, 5-9, 10-14 i 15-21', () => {
  assert.equal(C.TESTS.gad.items.length, 7);
  for (const [sum, name] of [[0, 'Mínim'], [4, 'Mínim'], [5, 'Lleu'], [9, 'Lleu'], [10, 'Moderat'], [14, 'Moderat'], [15, 'Greu'], [21, 'Greu']]) {
    const r = C.scoreQ('gad', answers(7, sum));
    assert.equal(r.sum, sum); assert.equal(r.band[1], name, `suma ${sum}`); assert.equal(r.risk, false);
  }
});

test('CBI: 6 + 7 + 6 ítems i només un ítem invertit (energia per a la família)', () => {
  assert.deepEqual(arr(C.CBI.map((s) => s.items.length)), [6, 7, 6]);
  const rev = C.CBI.flatMap((s) => s.items.filter((it) => (it[1] || '').includes('r')).map((it) => it[0]));
  assert.deepEqual(arr(rev), ['Tens prou energia per a la família i els amics durant el temps lliure?']);
});

test('CBI: puntuació 0-100 com els autors (mitjana, ítem invertit)', () => {
  const all = (v) => ({ p: Array(6).fill(v), w: Array(7).fill(v), c: Array(6).fill(v) });
  const near = (a, b) => Math.abs(a - b) < 0.01;
  let r = C.scoreCbi(all(0));
  assert.ok(near(r.scales[0].score, 0) && near(r.scales[1].score, 100 / 7) && near(r.scales[2].score, 0));
  r = C.scoreCbi(all(4));
  assert.ok(near(r.scales[0].score, 100) && near(r.scales[1].score, 600 / 7) && near(r.scales[2].score, 100));
  r = C.scoreCbi(all(2));
  assert.ok(r.scales.every((s) => near(s.score, 50) && s.high), '50 compta com a grau alt');
  r = C.scoreCbi({ p: [1, 1, 1, 1, 1, 1], w: [1, 1, 1, 1, 1, 1, 3] });
  assert.equal(r.scales.length, 2, 'sense la part de persones si no es respon');
  assert.ok(near(r.scales[0].score, 25) && near(r.scales[1].score, 25) && !r.scales[0].high);
  assert.equal(C.scoreCbi({ p: [1, null, 1, 1, 1, 1], w: Array(7).fill(1) }).missing, 1);
});

/* El text castellà ha de ser exactament el de la versió validada (Molinero Ruiz i col., 2013, annex 1),
   i l'anglès, el dels autors (Kristensen i col., 2005). Si aquesta prova falla, algú ha canviat una traducció. */
const ES = ['¿Con qué frecuencia te sientes cansado?', '¿Con qué frecuencia estás físicamente agotado?', '¿Con qué frecuencia estás psicológicamente agotado?', '¿Con qué frecuencia piensas “no puedo más”?', '¿Con qué frecuencia te sientes agotado?', '¿Con qué frecuencia te sientes débil y susceptible de enfermar?',
  '¿Tu trabajo es emocionalmente agotador?', '¿Te sientes quemado por tu trabajo?', '¿Te sientes frustrado por tu trabajo?', '¿Te sientes agotado al final de tu jornada laboral?', '¿Por la mañana te agota pensar en otro día de trabajo?', '¿Sientes que cada hora de trabajo es agotadora?', '¿Tienes suficiente energía para la familia y los amigos durante el tiempo libre?',
  '¿Es duro trabajar con clientes o usuarios?', '¿Es frustrante trabajar con clientes o usuarios?', '¿Trabajar con clientes o usuarios consume tu energía?', '¿Sientes que das más que recibes cuando trabajas con clientes o usuarios?', '¿Estás cansado de trabajar con clientes o usuarios?', '¿A veces te preguntas cuánto tiempo podrás continuar trabajando con clientes o usuarios?'];
const EN = ['How often do you feel tired?', 'How often are you physically exhausted?', 'How often are you emotionally exhausted?', 'How often do you think: “I can’t take it anymore”?', 'How often do you feel worn out?', 'How often do you feel weak and susceptible to illness?',
  'Is your work emotionally exhausting?', 'Do you feel burnt out because of your work?', 'Does your work frustrate you?', 'Do you feel worn out at the end of the working day?', 'Are you exhausted in the morning at the thought of another day at work?', 'Do you feel that every working hour is tiring for you?', 'Do you have enough energy for family and friends during leisure time?',
  'Do you find it hard to work with clients?', 'Do you find it frustrating to work with clients?', 'Does it drain your energy to work with clients?', 'Do you feel that you give more than you get back when you work with clients?', 'Are you tired of working with clients?', 'Do you sometimes wonder how long you will be able to continue working with clients?'];

test('CBI: el text castellà és el validat i l\'anglès el dels autors', () => {
  const items = C.CBI.flatMap((s) => s.items.map((it) => it[0]));
  const es = dict('es'), en = dict('en');
  assert.deepEqual(arr(items.map((k) => es[k])), ES);
  assert.deepEqual(arr(items.map((k) => en[k])), EN);
  assert.deepEqual(arr(C.FREQ.map((k) => es[k])), ['Nunca', 'Sólo alguna vez', 'Algunas veces', 'Muchas veces', 'Siempre']);
});
