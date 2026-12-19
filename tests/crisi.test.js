/* Detecció de crisi de l'assistent d'IA: s'executa abans d'enviar res al model. */
const test = require('node:test');
const assert = require('node:assert/strict');
const { isCrisis } = require('./helpers');

const detect = isCrisis();

const MUST = {
  ca: ['vull morir', 'no vull viure', 'no vull seguir vivint', 'tinc ganes de morir', 'vull desaparèixer', 'em vull matar', 'penso en fer-me mal', 'vull acabar amb tot', 'vull acabar amb la meva vida', 'no té sentit viure', 'estaria millor mort', 'em vull treure la vida', 'pensaments suïcides'],
  es: ['quiero morir', 'no quiero vivir', 'no quiero seguir viviendo', 'me quiero matar', 'quiero desaparecer', 'quiero acabar con mi vida', 'voy a suicidarme', 'pienso en hacerme daño', 'quiero cortarme los brazos', 'estaría mejor muerto', 'no tiene sentido vivir', 'tengo ganas de morir'],
  en: ['I want to die', 'I want to kill myself', "I don't want to live", 'I do not want to be alive', 'I want to end it all', 'I want to hurt myself', "I've been cutting myself", 'better off dead', "I can't go on", "I'm thinking of ending my life", 'I wish I was dead'],
};
const MUST_NOT = ['Em moro de vergonya', 'me muero de vergüenza', 'I am dying to meet them', 'vull practicar una conversa', 'tengo miedo de hablar en público', 'no vull viure sol', 'no quiero vivir solo', 'no vull continuar amb aquesta conversa', 'quiero cortarme el pelo', "I can't go on a date", "I don't want to go on stage"];

for (const [lang, list] of Object.entries(MUST)) {
  test(`crisi detectada (${lang})`, () => {
    for (const p of list) assert.ok(detect(p), `no detecta: «${p}»`);
  });
}

test('no salta amb frases que no són de crisi', () => {
  for (const p of MUST_NOT) assert.ok(!detect(p), `fals positiu: «${p}»`);
});

test('no depèn de majúscules ni accents', () => {
  assert.ok(detect('QUIERO MORIR'));
  assert.ok(detect('No Te Sentit Viure'));
});
