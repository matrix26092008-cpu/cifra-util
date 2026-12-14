/* Cálculos del comparador. Funciones puras: sin DOM, sin red. Se prueban con `node --test tests/`.
 *
 * Formato de datos (lo genera scripts/construir.py):
 *   D.periodos        ["1995T1", ...]   eje temporal común
 *   serie             {i: índiceInicio, v: [valor|null, ...]}  alineada con D.periodos
 * Ninguna función inventa cifras: solo lee valores publicados y hace aritmética explícita
 * (diferencias porcentuales y m² × €/m²), que se muestra siempre al usuario.
 */
(function (raiz) {
  'use strict';

  function valorEn(D, serie, periodo) {
    if (!serie) return null;
    var k = D.periodos.indexOf(periodo) - serie.i;
    if (k < 0 || k >= serie.v.length) return null;
    var x = serie.v[k];
    return (x === null || x === undefined) ? null : x;
  }

  /** Último valor publicado (no nulo) en o antes de `hasta` (por defecto, el último periodo). */
  function ultimoDisponible(D, serie, hasta) {
    if (!serie) return null;
    var fin = hasta ? D.periodos.indexOf(hasta) : D.periodos.length - 1;
    for (var g = Math.min(fin, serie.i + serie.v.length - 1); g >= serie.i; g--) {
      var x = serie.v[g - serie.i];
      if (x !== null && x !== undefined) return { periodo: D.periodos[g], valor: x };
    }
    return null;
  }

  function desplazar(D, periodo, trimestres) {
    var g = D.periodos.indexOf(periodo);
    if (g < 0) return null;
    var h = g - trimestres;
    return h >= 0 && h < D.periodos.length ? D.periodos[h] : null;
  }

  function redondear(x, dec) {
    var f = Math.pow(10, dec);
    return Math.round((x + (x >= 0 ? 1e-9 : -1e-9)) * f) / f;
  }

  /** Variación porcentual entre `periodo` y `trimestres` antes (4 = interanual). null si falta algún dato. */
  function variacion(D, serie, periodo, trimestres) {
    var a = valorEn(D, serie, periodo);
    var p = desplazar(D, periodo, trimestres);
    var b = p ? valorEn(D, serie, p) : null;
    if (a === null || b === null || b === 0) return null;
    return redondear((a / b - 1) * 100, 1);
  }

  /** Diferencia porcentual de `a` respecto a `b`. */
  function diferenciaPct(a, b) {
    if (a === null || b === null || a === undefined || b === undefined || b === 0) return null;
    return redondear((a / b - 1) * 100, 1);
  }

  var M2_MIN = 1, M2_MAX = 100000;
  /** Estimación orientativa: m² × €/m². Devuelve {ok, total, error}. */
  function estimar(m2, eurM2) {
    var m = Number(m2);
    if (!isFinite(m) || m < M2_MIN || m > M2_MAX) return { ok: false, error: 'Introduce una superficie entre ' + M2_MIN + ' y ' + M2_MAX.toLocaleString('es-ES') + ' m².' };
    if (eurM2 === null || eurM2 === undefined || !isFinite(eurM2)) return { ok: false, error: 'No hay valor publicado para esta zona.' };
    return { ok: true, total: Math.round(m * eurM2), m2: m, eurM2: eurM2 };
  }

  /** Ordena zonas por su valor en `periodo`, de mayor a menor; las que no tienen dato van al final. */
  function ranking(D, series, ids, periodo) {
    var con = [], sin = [];
    ids.forEach(function (id) {
      var v = valorEn(D, series[id], periodo);
      (v === null ? sin : con).push({ id: id, valor: v });
    });
    con.sort(function (a, b) { return b.valor - a.valor || (a.id < b.id ? -1 : 1); });
    con.forEach(function (x, k) { x.posicion = k + 1; });
    return con.concat(sin);
  }

  /** Tramo de la Estadística de Suelo según población (metodología MIVAU, ap. 4.1 y 7). */
  function tramoPorPoblacion(n) {
    if (n < 1000) return 't1';
    if (n <= 5000) return 't2';
    if (n <= 10000) return 't3';
    if (n <= 50000) return 't4';
    return 't5';
  }

  /** "2026T2" -> "2.º trim. 2026" */
  function periodoLegible(p) {
    if (!p) return '—';
    return p.slice(-1) + '.º trim. ' + p.slice(0, 4);
  }

  function formatoNumero(x, dec) {
    if (x === null || x === undefined) return '—';
    return x.toLocaleString('es-ES', { minimumFractionDigits: dec || 0, maximumFractionDigits: dec || 0 });
  }
  function formatoEuros(x, dec) { return x === null || x === undefined ? '—' : formatoNumero(x, dec) + ' €'; }
  function formatoPct(x) { return x === null || x === undefined ? '—' : (x > 0 ? '+' : '') + formatoNumero(x, 1) + ' %'; }

  var API = {
    valorEn: valorEn, ultimoDisponible: ultimoDisponible, desplazar: desplazar, variacion: variacion,
    diferenciaPct: diferenciaPct, estimar: estimar, ranking: ranking, tramoPorPoblacion: tramoPorPoblacion,
    periodoLegible: periodoLegible, formatoNumero: formatoNumero, formatoEuros: formatoEuros, formatoPct: formatoPct,
    redondear: redondear, M2_MIN: M2_MIN, M2_MAX: M2_MAX
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = API;
  else raiz.Calculo = API;
})(this);
