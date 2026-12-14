// Tests del módulo de cálculo con los datos reales incrustados en la página construida.
// Ejecutar: node --test tests/
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const C = require('../web/herramientas/comparador-vivienda/calculo.js');

const html = fs.readFileSync(path.join(__dirname, '..', 'sitio', 'vivienda', 'comparador-precio-m2', 'index.html'), 'utf8');
const D = JSON.parse(html.match(/window\.DATOS=(\{.*?\});<\/script>/s)[1]);
const muni = (nombre) => Object.keys(D.munis).find((c) => D.munis[c].n === nombre);

test('lee celdas oficiales (2.º trim. 2026)', () => {
  assert.equal(C.valorEn(D, D.vt.total.ES, '2026T2'), 2355.0);
  assert.equal(C.valorEn(D, D.vt.total.CA13, '2026T2'), 4089.6);
  assert.equal(C.valorEn(D, D.suelo.total.ES, '2026T2'), 207.76);
  assert.equal(C.valorEn(D, D.vtm[muni('Almuñécar')], '2026T2'), 3015.8);
  assert.equal(C.valorEn(D, D.tasm[muni('Almería')], '2026T2'), 723);
});

test('variación interanual = la publicada por el Ministerio', () => {
  // 35101000.xls: Total nacional +12,5 % anual, +1,7 % trimestral; Almería +13,9 / +2,6
  assert.equal(C.variacion(D, D.vt.total.ES, '2026T2', 4), 12.5);
  assert.equal(C.variacion(D, D.vt.total.ES, '2026T2', 1), 1.7);
  assert.equal(C.variacion(D, D.vt.total.P04, '2026T2', 4), 13.9);
  assert.equal(C.variacion(D, D.vt.total.P04, '2026T2', 1), 2.6);
  // 36400500.xls: suelo total nacional +15,3 % anual, +10,6 % trimestral
  assert.equal(C.variacion(D, D.suelo.total.ES, '2026T2', 4), 15.3);
  assert.equal(C.variacion(D, D.suelo.total.ES, '2026T2', 1), 10.6);
});

test('sin dato publicado => null, nunca se rellena', () => {
  assert.equal(C.valorEn(D, D.suelo.t1.P04, '2004T4'), null); // la fuente publica '.'
  assert.equal(C.variacion(D, D.suelo.t1.P04, '2004T4', 4), null);
});

test('último disponible salta los huecos y dice de qué trimestre es', () => {
  const s = { i: D.periodos.indexOf('2025T1'), v: [10, null, 30, null] };
  assert.deepEqual(C.ultimoDisponible(D, s), { periodo: '2025T3', valor: 30 });
  assert.equal(C.ultimoDisponible(D, { i: 0, v: [null] }), null);
});

test('estimación = m² × €/m² y valida la entrada', () => {
  assert.deepEqual(C.estimar(90, 2355.0), { ok: true, total: 211950, m2: 90, eurM2: 2355.0 });
  assert.equal(C.estimar(90, 3015.8).total, 271422);
  assert.equal(C.estimar(0, 2000).ok, false);
  assert.equal(C.estimar(-5, 2000).ok, false);
  assert.equal(C.estimar('abc', 2000).ok, false);
  assert.equal(C.estimar(200000, 2000).ok, false);
  assert.equal(C.estimar(90, null).ok, false);
});

test('ranking ordena de mayor a menor y deja sin dato al final', () => {
  const r = C.ranking(D, { a: { i: 0, v: [1] }, b: { i: 0, v: [3] }, c: { i: 0, v: [null] } }, ['a', 'b', 'c'], D.periodos[0]);
  assert.deepEqual(r.map((x) => x.id), ['b', 'a', 'c']);
  assert.equal(r[0].posicion, 1);
  // Madrid es la primera provincia en valor tasado en 2T 2026
  const ids = [...new Set(D.orden_provincias.map((p) => D.zonas[p].eq || p))];
  const series = Object.fromEntries(ids.map((id) => [id, D.vt.total[id]]));
  assert.equal(C.ranking(D, series, ids, '2026T2')[0].id, 'CA13');
});

test('tramos de tamaño según la metodología de suelo', () => {
  assert.equal(C.tramoPorPoblacion(999), 't1');
  assert.equal(C.tramoPorPoblacion(1000), 't2');
  assert.equal(C.tramoPorPoblacion(5000), 't2');
  assert.equal(C.tramoPorPoblacion(5001), 't3');
  assert.equal(C.tramoPorPoblacion(10001), 't4');
  assert.equal(C.tramoPorPoblacion(50000), 't4');
  assert.equal(C.tramoPorPoblacion(50001), 't5');
  for (const c of Object.keys(D.munis)) assert.equal(C.tramoPorPoblacion(D.munis[c].pob), D.munis[c].tr, c);
});

test('formatos en español', () => {
  assert.equal(C.periodoLegible('2026T2'), '2.º trim. 2026');
  assert.equal(C.formatoPct(12.5), '+12,5 %');
  assert.equal(C.formatoPct(-3.6), '-3,6 %');
  assert.equal(C.formatoEuros(271422), '271.422 €');
});
