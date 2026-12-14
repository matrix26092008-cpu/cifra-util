/* Interfaz del comparador. Lee window.DATOS (incrustado en la página) y window.Calculo. Sin red. */
(function () {
  'use strict';
  var D = window.DATOS, C = window.Calculo;
  var $ = function (id) { return document.getElementById(id); };
  var MAX_COMP = 3;
  var COLORES = ['--serie-1', '--serie-2', '--serie-3', '--serie-4'];
  var NOMBRE_TRAMO = { todos: 'Todos los tamaños' };
  Object.keys(D.tramos).forEach(function (k) { NOMBRE_TRAMO[k] = D.tramos[k]; });

  var estado = { zona: 'ES', muni: '', antig: 'total', tramo: 'todos', m2: '', parcela: '',
    comp: [], metrica: 'vt', rango: 40, rank: 'vt' };

  // ---------- utilidades ----------
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function el(tag, attrs, html) { var e = document.createElement(tag); for (var k in attrs || {}) e.setAttribute(k, attrs[k]); if (html !== undefined) e.innerHTML = html; return e; }
  function css(v) { return getComputedStyle(document.documentElement).getPropertyValue(v).trim(); }
  function nombre(id) {
    if (id.charAt(0) === 'M') { var m = D.munis[id.slice(1)]; return m ? m.n : id; }
    return D.zonas[id] ? D.zonas[id].n : id;
  }
  function fechaLegible(iso) { if (!iso) return '—'; var p = iso.slice(0, 10).split('-'); return p[2] + '/' + p[1] + '/' + p[0]; }

  // Resolución de series: provincias uniprovinciales -> comunidad; Ceuta/Melilla en suelo -> agregado.
  function idVT(id) { var z = D.zonas[id]; return z && z.eq ? z.eq : id; }
  function idSuelo(id) {
    var r = idVT(id);
    if (r === 'CA18' || r === 'CA19') return 'CEML';
    return r;
  }
  /** Serie de valor tasado para una selección (zona o 'M'+código de municipio). */
  function serieVT(sel, antig) {
    if (sel.charAt(0) === 'M') return { s: D.vtm[sel.slice(1)], f: 'mivau_vt_4', muni: true };
    var f = { total: 'mivau_vt_1', hasta5: 'mivau_vt_1_1', mas5: 'mivau_vt_1_2' }[antig];
    return { s: D.vt[antig][idVT(sel)], f: f, muni: false };
  }
  function serieSuelo(sel, tramo) {
    var base = sel.charAt(0) === 'M' ? D.munis[sel.slice(1)].p : sel;
    var id = idSuelo(base);
    var f = tramo === 'todos' ? 'mivau_suelo_4' : 'mivau_suelo_4_' + tramo.slice(1);
    return { s: D.suelo[tramo === 'todos' ? 'total' : tramo][id], f: f, id: id, agregado: id === 'CEML' && base !== 'CEML' };
  }
  function seleccionActual() { return estado.muni ? 'M' + estado.muni : estado.zona; }
  function provinciaDe(sel) {
    if (sel.charAt(0) === 'M') return D.munis[sel.slice(1)].p;
    var z = D.zonas[sel]; if (!z) return null;
    if (z.t === 'provincia') return sel;
    if (z.t === 'ccaa' && z.pr && z.pr.length === 1) return 'P' + z.pr[0];
    return null;
  }
  function textoFuente(fid, periodo) {
    var f = D.fuentes[fid];
    return 'Fuente: <a href="' + esc(f.url_pagina) + '" rel="noopener noreferrer">' + esc(f.operacion) + '</a> (' + esc(f.organismo) + '), ' +
      esc(f.tabla) + '. Dato de ' + C.periodoLegible(periodo) + ' · actualizado por la fuente el ' + fechaLegible(f.act) + '.';
  }

  // ---------- controles ----------
  function poblarZonas() {
    var s = $('sel-zona');
    s.appendChild(el('option', { value: 'ES' }, 'España (total nacional)'));
    var og = el('optgroup', { label: 'Comunidades autónomas' });
    D.orden_ccaa.forEach(function (id) { og.appendChild(el('option', { value: id }, esc(D.zonas[id].n))); });
    s.appendChild(og);
    D.orden_ccaa.forEach(function (ca) {
      var provs = D.orden_provincias.filter(function (p) { return D.zonas[p].ca === ca; });
      var g = el('optgroup', { label: 'Provincias · ' + D.zonas[ca].n });
      provs.forEach(function (p) { g.appendChild(el('option', { value: p }, esc(D.zonas[p].n))); });
      s.appendChild(g);
    });
    var t = $('sel-tramo');
    Object.keys(NOMBRE_TRAMO).forEach(function (k) { t.appendChild(el('option', { value: k }, esc(NOMBRE_TRAMO[k]))); });
  }
  function poblarMunis() {
    var s = $('sel-muni'); s.innerHTML = '';
    var prov = provinciaDe(estado.zona);
    var lista = prov ? Object.keys(D.munis).filter(function (c) { return D.munis[c].p === prov; }) : [];
    lista.sort(function (a, b) { return D.munis[a].n.localeCompare(D.munis[b].n, 'es'); });
    s.appendChild(el('option', { value: '' }, prov ? '— Toda la provincia —' : '— Elige antes una provincia —'));
    lista.forEach(function (c) { s.appendChild(el('option', { value: c }, esc(D.munis[c].n))); });
    s.disabled = !lista.length;
    if (lista.indexOf(estado.muni) < 0) estado.muni = '';
    s.value = estado.muni;
    $('ayuda-muni').textContent = prov && !lista.length ? 'Esta provincia no tiene municipios con dato propio.' : 'Solo hay dato municipal para municipios de más de 25.000 habitantes.';
  }
  function opcionesComparador(sel) {
    var html = '<option value="">— Ninguna —</option><option value="ES">España (total nacional)</option><optgroup label="Comunidades autónomas">';
    D.orden_ccaa.forEach(function (id) { html += '<option value="' + id + '">' + esc(D.zonas[id].n) + '</option>'; });
    html += '</optgroup><optgroup label="Provincias">';
    D.orden_provincias.slice().sort(function (a, b) { return D.zonas[a].n.localeCompare(D.zonas[b].n, 'es'); })
      .forEach(function (id) { html += '<option value="' + id + '">' + esc(D.zonas[id].n) + '</option>'; });
    html += '</optgroup><optgroup label="Municipios de más de 25.000 hab.">';
    Object.keys(D.munis).sort(function (a, b) { return D.munis[a].n.localeCompare(D.munis[b].n, 'es'); })
      .forEach(function (c) { html += '<option value="M' + c + '">' + esc(D.munis[c].n) + ' (' + esc(D.zonas[D.munis[c].p].n) + ')</option>'; });
    sel.innerHTML = html + '</optgroup>';
  }
  function poblarComparadores() {
    var cont = $('comparadores');
    for (var k = 0; k < MAX_COMP; k++) {
      var d = el('div');
      d.appendChild(el('label', { 'for': 'comp-' + k }, 'Zona para comparar ' + (k + 1)));
      var s = el('select', { id: 'comp-' + k, 'data-k': String(k) });
      opcionesComparador(s); d.appendChild(s); cont.appendChild(d);
      s.addEventListener('change', function (e) {
        var arr = []; for (var j = 0; j < MAX_COMP; j++) { var v = $('comp-' + j).value; if (v) arr.push(v); }
        estado.comp = arr; actualizar();
      });
    }
  }
  function sincronizarControles() {
    $('sel-zona').value = estado.zona;
    poblarMunis();
    var esMuni = !!estado.muni;
    $('sel-antig').disabled = esMuni;
    if (esMuni) estado.antig = 'total';
    $('sel-antig').value = estado.antig;
    $('ayuda-antig').textContent = esMuni ? 'Para municipios solo se publica el total.' : 'Desglose publicado desde 2010 y solo para provincias y comunidades.';
    $('sel-tramo').value = estado.tramo;
    $('in-m2').value = estado.m2; $('in-parcela').value = estado.parcela;
    for (var k = 0; k < MAX_COMP; k++) $('comp-' + k).value = estado.comp[k] || '';
    marcar('seg-metrica', estado.metrica); marcar('seg-rango', String(estado.rango)); marcar('seg-rank', estado.rank);
  }
  function marcar(grupo, v) {
    $(grupo).querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.v === v ? 'true' : 'false'); });
  }

  // ---------- estado en la URL (sin cookies) ----------
  function leerHash() {
    var h = new URLSearchParams(location.hash.slice(1));
    if (h.get('zona') && (D.zonas[h.get('zona')])) estado.zona = h.get('zona');
    if (h.get('muni') && D.munis[h.get('muni')]) estado.muni = h.get('muni');
    if (['total', 'hasta5', 'mas5'].indexOf(h.get('ant')) >= 0) estado.antig = h.get('ant');
    if (NOMBRE_TRAMO[h.get('tramo')]) estado.tramo = h.get('tramo');
    if (h.get('m2')) estado.m2 = h.get('m2');
    if (h.get('parcela')) estado.parcela = h.get('parcela');
    if (h.get('comp')) estado.comp = h.get('comp').split(',').filter(function (x) { return D.zonas[x] || (x.charAt(0) === 'M' && D.munis[x.slice(1)]); }).slice(0, MAX_COMP);
    else estado.comp = ['ES'];
    if (h.get('graf') === 'suelo') estado.metrica = 'suelo';
    if (['20', '40', '0'].indexOf(h.get('rango')) >= 0) estado.rango = Number(h.get('rango'));
  }
  function escribirHash() {
    var h = new URLSearchParams();
    h.set('zona', estado.zona); if (estado.muni) h.set('muni', estado.muni);
    if (estado.antig !== 'total') h.set('ant', estado.antig);
    if (estado.tramo !== 'todos') h.set('tramo', estado.tramo);
    if (estado.m2) h.set('m2', estado.m2); if (estado.parcela) h.set('parcela', estado.parcela);
    if (estado.comp.length) h.set('comp', estado.comp.join(','));
    if (estado.metrica !== 'vt') h.set('graf', estado.metrica);
    if (estado.rango !== 40) h.set('rango', String(estado.rango));
    history.replaceState(null, '', '#' + h.toString());
  }

  // ---------- tarjetas ----------
  function bloqueCambio(serie, periodo) {
    var a = C.variacion(D, serie, periodo, 4), t = C.variacion(D, serie, periodo, 1);
    if (a === null && t === null) return '<span class="peq" style="color:var(--texto-3)">Sin variación calculable</span>';
    var cls = a === null ? '' : (a >= 0 ? 'sube' : 'baja');
    return '<span class="cambio ' + cls + '">' + C.formatoPct(a) + ' interanual</span> <span class="peq" style="color:var(--texto-3)">· ' + C.formatoPct(t) + ' frente al trimestre anterior</span>';
  }
  function pintarTarjeta(pref, info, ultimoGlobal, unidad, extra) {
    var u = C.ultimoDisponible(D, info.s);
    if (!u) {
      $(pref + '-cifra').innerHTML = 'Sin dato';
      $(pref + '-cambio').innerHTML = '';
      $(pref + '-chips').innerHTML = '<span class="chip alerta">La fuente no publica cifra para esta selección</span>';
      $(pref + '-meta').innerHTML = textoFuente(info.f, ultimoGlobal);
      return null;
    }
    $(pref + '-cifra').innerHTML = C.formatoNumero(u.valor, u.valor < 100 ? 2 : 0) + '<span class="ud">' + unidad + '</span>';
    $(pref + '-cambio').innerHTML = bloqueCambio(info.s, u.periodo);
    var chips = [];
    if (u.periodo !== ultimoGlobal) chips.push('<span class="chip alerta">Sin dato en ' + C.periodoLegible(ultimoGlobal) + ': se muestra el último disponible, de ' + C.periodoLegible(u.periodo) + '</span>');
    chips = chips.concat(extra(u) || []);
    $(pref + '-chips').innerHTML = chips.join(' ');
    $(pref + '-meta').innerHTML = textoFuente(info.f, u.periodo);
    return u;
  }

  var ultimoVT = null, ultimoSuelo = null;
  function pintarResultados() {
    var sel = seleccionActual();
    $('nombre-zona').textContent = nombre(sel);
    $('periodo-res').textContent = 'último trimestre publicado: ' + C.periodoLegible(D.ultimo.vt);
    var iv = serieVT(sel, estado.antig);
    ultimoVT = pintarTarjeta('vt', iv, D.ultimo.vt, '€/m² construido', function (u) {
      var c = [];
      if (iv.muni) {
        var n = C.valorEn(D, D.tasm[sel.slice(1)], u.periodo);
        if (n !== null) c.push('<span class="chip">' + C.formatoNumero(n) + ' tasaciones en el trimestre</span>');
        if (n !== null && n < 100) c.push('<span class="chip alerta">Pocas tasaciones: la media es menos estable</span>');
      }
      if (estado.antig !== 'total') c.push('<span class="chip">' + (estado.antig === 'hasta5' ? 'Viviendas de hasta 5 años' : 'Viviendas de más de 5 años') + '</span>');
      return c;
    });
    var is = serieSuelo(sel, estado.tramo);
    ultimoSuelo = pintarTarjeta('su', is, D.ultimo.suelo, '€/m² de terreno', function (u) {
      var c = [];
      var n = C.valorEn(D, D.trans[is.id], u.periodo);
      if (n !== null) c.push('<span class="chip">' + C.formatoNumero(n) + ' compraventas de suelo en ' + esc(nombre(is.id)) + ' (todos los tamaños)</span>');
      if (n !== null && n < 50) c.push('<span class="chip alerta">Pocas compraventas: cifra muy volátil</span>');
      c.push('<span class="chip">' + esc(nombre(is.id)) + ' · ' + esc(NOMBRE_TRAMO[estado.tramo]) + '</span>');
      if (is.agregado) c.push('<span class="chip alerta">La fuente publica Ceuta y Melilla juntas</span>');
      return c;
    });
    var ayudaTramo = 'El precio del suelo se publica por provincia y tamaño de municipio, no por municipio.';
    if (estado.muni) {
      var m = D.munis[estado.muni];
      ayudaTramo = m.n + ' tenía ' + C.formatoNumero(m.pob) + ' habitantes a ' + fechaLegible(m.pobp) + ' (INE): tramo «' + NOMBRE_TRAMO[m.tr] + '».';
    }
    $('ayuda-tramo').textContent = ayudaTramo;
  }

  function pintarEstimacion() {
    function bloque(destino, m2txt, u, unidad, que) {
      if (!m2txt) { $(destino).innerHTML = ''; return; }
      var r = C.estimar(m2txt, u ? u.valor : null);
      if (!r.ok) { $(destino).innerHTML = '<p class="chip alerta" style="margin-top:.6rem">' + esc(r.error) + '</p>'; return; }
      $(destino).innerHTML = '<div style="margin-top:.6rem"><div class="etiqueta">' + que + '</div>' +
        '<div class="resultado num">≈ ' + C.formatoEuros(r.total) + '</div>' +
        '<span class="formula">' + C.formatoNumero(r.m2, r.m2 % 1 ? 2 : 0) + ' m² × ' + C.formatoNumero(r.eurM2, r.eurM2 < 100 ? 2 : 1) + ' ' + unidad + ' = ' + C.formatoEuros(r.total) + '</span>' +
        '<p class="ayuda">Media de ' + esc(nombre(seleccionActual())) + ', ' + C.periodoLegible(u.periodo) + '. Referencia orientativa, no es una tasación.</p></div>';
    }
    bloque('est-viv', estado.m2, ultimoVT, '€/m²', 'Valor de referencia de una vivienda media de ese tamaño en la zona');
    bloque('est-suelo', estado.parcela, ultimoSuelo, '€/m²', 'Valor de referencia de un terreno urbano medio de ese tamaño');
  }

  // ---------- comparación ----------
  function filasComparacion() {
    var sel = seleccionActual();
    var ids = [sel].concat(estado.comp.filter(function (x) { return x !== sel; }));
    return ids.map(function (id) {
      var iv = serieVT(id, iv0Antig(id)), is = serieSuelo(id, estado.tramo);
      return { id: id, vt: C.ultimoDisponible(D, iv.s), vtS: iv.s, su: C.ultimoDisponible(D, is.s), suS: is.s, suId: is.id };
    });
  }
  function iv0Antig(id) { return id.charAt(0) === 'M' ? 'total' : estado.antig; }
  function pintarComparacion() {
    var filas = filasComparacion(), base = filas[0];
    var thead = '<tr><th>Zona</th><th class="n">Vivienda €/m²</th><th class="n">Interanual</th><th class="n">Frente a tu zona</th><th class="n">Suelo €/m²</th><th class="n">Interanual</th><th class="n">Frente a tu zona</th></tr>';
    $('tabla-comp').querySelector('thead').innerHTML = thead;
    var notas = [];
    var html = filas.map(function (f, k) {
      function celdas(u, s, uBase, ultimo) {
        if (!u) return '<td class="n">sin dato</td><td class="n">—</td><td class="n">—</td>';
        var viejo = u.periodo !== ultimo ? ' <span class="chip alerta" title="Último dato disponible">' + esc(u.periodo) + '</span>' : '';
        if (viejo) notas.push(nombre(f.id));
        var dif = k === 0 ? '—' : C.formatoPct(C.diferenciaPct(u.valor, uBase ? uBase.valor : null));
        return '<td class="n">' + C.formatoNumero(u.valor, u.valor < 100 ? 2 : 0) + viejo + '</td><td class="n">' + C.formatoPct(C.variacion(D, s, u.periodo, 4)) + '</td><td class="n">' + dif + '</td>';
      }
      var etiqueta = esc(nombre(f.id)) + (k === 0 ? ' <span class="chip">tu zona</span>' : '') +
        (f.id.charAt(0) === 'M' ? '<div class="ayuda">Suelo: ' + esc(nombre(f.suId)) + '</div>' : '');
      return '<tr class="' + (k === 0 ? 'mia' : '') + '"><td>' + etiqueta + '</td>' + celdas(f.vt, f.vtS, base.vt, D.ultimo.vt) + celdas(f.su, f.suS, base.su, D.ultimo.suelo) + '</tr>';
    }).join('');
    $('tabla-comp').querySelector('tbody').innerHTML = html;
    $('nota-comp').textContent = 'Vivienda: ' + (estado.antig === 'total' ? 'todas las antigüedades' : (estado.antig === 'hasta5' ? 'hasta 5 años (municipios: total)' : 'más de 5 años (municipios: total)')) +
      '. Suelo: ' + NOMBRE_TRAMO[estado.tramo].toLowerCase() + '; para un municipio se usa su provincia. Datos de ' + C.periodoLegible(D.ultimo.vt) + ' salvo donde se indica otro trimestre.' +
      (filas.length < 2 ? ' Añade zonas arriba para compararlas.' : '');
  }

  // ---------- gráfico ----------
  function seriesGrafico() {
    var sel = seleccionActual();
    var ids = [sel].concat(estado.comp.filter(function (x) { return x !== sel; })).slice(0, 4);
    return ids.map(function (id, k) {
      var s = estado.metrica === 'vt' ? serieVT(id, iv0Antig(id)).s : serieSuelo(id, estado.tramo).s;
      var nom = nombre(id);
      if (estado.metrica === 'suelo' && id.charAt(0) === 'M') nom += ' (provincia)';
      return { id: id, nombre: nom, s: s, color: css(COLORES[k]) };
    });
  }
  function pintarGrafico() {
    var series = seriesGrafico();
    var ultimo = estado.metrica === 'vt' ? D.ultimo.vt : D.ultimo.suelo;
    var gFin = D.periodos.indexOf(ultimo);
    var gIni = 0;
    series.forEach(function (x) { if (x.s) gIni = Math.min(gIni || x.s.i, x.s.i); });
    var primero = Infinity;
    series.forEach(function (x) { if (x.s) for (var k = 0; k < x.s.v.length; k++) if (x.s.v[k] !== null) { primero = Math.min(primero, x.s.i + k); break; } });
    gIni = isFinite(primero) ? primero : 0;
    if (estado.rango) gIni = Math.max(gIni, gFin - estado.rango + 1);
    var periodos = D.periodos.slice(gIni, gFin + 1);
    var W = Math.max(320, $('grafico').clientWidth || 800), H = W < 560 ? 260 : 320;
    var m = { t: 24, r: W < 560 ? 12 : 175, b: 28, l: 56 };
    var vals = [];
    series.forEach(function (x) { periodos.forEach(function (p) { var v = C.valorEn(D, x.s, p); if (v !== null) vals.push(v); }); });
    var cont = $('grafico');
    cont.querySelectorAll('svg').forEach(function (n) { n.remove(); });
    $('leyenda').innerHTML = series.map(function (x) { return '<span><i style="background:' + x.color + '"></i>' + esc(x.nombre) + '</span>'; }).join('');
    if (!vals.length) { cont.insertAdjacentHTML('afterbegin', '<svg viewBox="0 0 ' + W + ' 60"><text x="10" y="30" fill="currentColor">Sin datos publicados para esta selección.</text></svg>'); return; }
    var min = Math.min.apply(null, vals), max = Math.max.apply(null, vals);
    var paso = escalaBonita(min, max), y0 = Math.max(0, Math.floor(min / paso) * paso), y1 = Math.ceil(max / paso) * paso;
    if (y1 === y0) y1 = y0 + paso;
    var X = function (k) { return m.l + (periodos.length === 1 ? 0 : k * (W - m.l - m.r) / (periodos.length - 1)); };
    var Y = function (v) { return m.t + (1 - (v - y0) / (y1 - y0)) * (H - m.t - m.b); };
    var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Evolución trimestral de ' + (estado.metrica === 'vt' ? 'valor tasado de la vivienda' : 'precio del suelo urbano') + ' en euros por m²">';
    svg += '<g class="eje">';
    for (var v = y0; v <= y1 + 1e-9; v += paso) {
      svg += '<line class="rejilla-l" x1="' + m.l + '" x2="' + (W - m.r) + '" y1="' + Y(v) + '" y2="' + Y(v) + '"/>';
      svg += '<text x="' + (m.l - 8) + '" y="' + (Y(v) + 4) + '" text-anchor="end">' + C.formatoNumero(v) + '</text>';
    }
    var cadaAnyos = Math.max(1, Math.ceil(periodos.length / 4 / (W < 560 ? 4 : 8)));
    periodos.forEach(function (p, k) {
      var a = Number(p.slice(0, 4));
      if (p.slice(-1) === '1' && a % cadaAnyos === 0) svg += '<text x="' + X(k) + '" y="' + (H - 8) + '" text-anchor="middle">' + a + '</text>';
    });
    svg += '<text x="' + (m.l - 8) + '" y="' + (m.t - 12) + '" text-anchor="end">€/m²</text></g>';
    var finales = [];
    series.slice().reverse().forEach(function (x) {
      var d = '', abierto = false, ultimoPunto = null;
      periodos.forEach(function (p, k) {
        var val = C.valorEn(D, x.s, p);
        if (val === null) { abierto = false; return; }
        d += (abierto ? 'L' : 'M') + X(k).toFixed(1) + ' ' + Y(val).toFixed(1); abierto = true; ultimoPunto = { x: X(k), y: Y(val), v: val };
      });
      svg += '<path class="linea" d="' + d + '" stroke="' + x.color + '"/>';
      if (ultimoPunto) {
        svg += '<circle cx="' + ultimoPunto.x + '" cy="' + ultimoPunto.y + '" r="4" fill="' + x.color + '" stroke="' + css('--superficie') + '" stroke-width="2"/>';
        finales.push({ y: ultimoPunto.y, x: ultimoPunto.x, txt: x.nombre });
      }
    });
    if (W >= 560) { // etiquetas directas al final, separadas para no solaparse
      finales.sort(function (a, b) { return a.y - b.y; });
      for (var k = 1; k < finales.length; k++) if (finales[k].y - finales[k - 1].y < 14) finales[k].y = finales[k - 1].y + 14;
      finales.forEach(function (f) { svg += '<text class="etq-fin" x="' + (W - m.r + 10) + '" y="' + (f.y + 4) + '">' + esc(f.txt.length > 24 ? f.txt.slice(0, 23) + '…' : f.txt) + '</text>'; });
    }
    svg += '<line class="cruz" id="cruz" x1="0" x2="0" y1="' + m.t + '" y2="' + (H - m.b) + '" visibility="hidden"/>';
    svg += '<rect id="zona-hover" x="' + m.l + '" y="0" width="' + (W - m.l - m.r) + '" height="' + H + '" fill="transparent"/></svg>';
    cont.insertAdjacentHTML('afterbegin', svg);
    var nodoSvg = cont.querySelector('svg'), tip = $('tooltip'), cruz = nodoSvg.querySelector('#cruz');
    function mover(ev) {
      var r = nodoSvg.getBoundingClientRect(), esc2 = W / r.width;
      var xs = (ev.clientX - r.left) * esc2;
      var k = Math.round((xs - m.l) / ((W - m.l - m.r) / Math.max(1, periodos.length - 1)));
      k = Math.max(0, Math.min(periodos.length - 1, k));
      var p = periodos[k];
      cruz.setAttribute('x1', X(k)); cruz.setAttribute('x2', X(k)); cruz.setAttribute('visibility', 'visible');
      tip.innerHTML = '<b>' + C.periodoLegible(p) + '</b>' + series.map(function (x) {
        var val = C.valorEn(D, x.s, p);
        return '<div class="fila"><span><i style="background:' + x.color + '"></i>' + esc(x.nombre) + '</span><span class="num">' + (val === null ? 'sin dato' : C.formatoNumero(val, val < 100 ? 2 : 0) + ' €/m²') + '</span></div>';
      }).join('');
      tip.hidden = false;
      var px = X(k) / esc2, ancho = tip.offsetWidth;
      tip.style.left = Math.min(Math.max(0, px + 12), r.width - ancho) + 'px';
      tip.style.top = '8px';
    }
    nodoSvg.addEventListener('pointermove', mover);
    nodoSvg.addEventListener('pointerdown', mover);
    nodoSvg.addEventListener('pointerleave', function () { tip.hidden = true; cruz.setAttribute('visibility', 'hidden'); });
    $('nota-graf').textContent = (estado.metrica === 'vt'
      ? 'Valor tasado medio de vivienda libre, €/m² construido.'
      : 'Precio medio del suelo urbano, €/m² de terreno (' + NOMBRE_TRAMO[estado.tramo].toLowerCase() + '). Serie muy volátil en zonas con pocas compraventas.') +
      ' Los huecos son trimestres sin dato publicado.';
    // tabla accesible (últimos 12 trimestres del rango)
    var ult = periodos.slice(-12).reverse();
    $('tabla-evo').querySelector('thead').innerHTML = '<tr><th>Trimestre</th>' + series.map(function (x) { return '<th class="n">' + esc(x.nombre) + '</th>'; }).join('') + '</tr>';
    $('tabla-evo').querySelector('tbody').innerHTML = ult.map(function (p) {
      return '<tr><td>' + C.periodoLegible(p) + '</td>' + series.map(function (x) { var val = C.valorEn(D, x.s, p); return '<td class="n">' + (val === null ? 'sin dato' : C.formatoNumero(val, 2)) + '</td>'; }).join('') + '</tr>';
    }).join('');
  }
  function escalaBonita(min, max) {
    var rango = Math.max(1, max - min), bruto = rango / 5, pot = Math.pow(10, Math.floor(Math.log10(bruto))), r = bruto / pot;
    return (r <= 1 ? 1 : r <= 2 ? 2 : r <= 5 ? 5 : 10) * pot;
  }

  // ---------- ranking ----------
  function pintarRanking() {
    var vt = estado.rank === 'vt';
    var periodo = vt ? D.ultimo.vt : D.ultimo.suelo;
    var mapa = {}, ids = [];
    D.orden_provincias.forEach(function (p) {
      var id = vt ? idVT(p) : idSuelo(p);
      if (mapa[id]) return;
      mapa[id] = vt ? D.vt[estado.antig][id] : D.suelo[estado.tramo === 'todos' ? 'total' : estado.tramo][id];
      ids.push(id);
    });
    var r = C.ranking(D, mapa, ids, periodo);
    var max = r.length && r[0].valor ? r[0].valor : 1;
    var miaProv = provinciaDe(seleccionActual());
    var mia = miaProv ? (vt ? idVT(miaProv) : idSuelo(miaProv)) : null;
    $('ranking').innerHTML = r.map(function (x) {
      var nom = x.id === 'CEML' ? 'Ceuta y Melilla' : (D.zonas[x.id].t === 'ccaa' && D.zonas[x.id].pr.length === 1 ? D.zonas['P' + D.zonas[x.id].pr[0]].n : D.zonas[x.id].n);
      var ancho = x.valor === null ? 0 : Math.max(1, 100 * x.valor / max);
      return '<li class="' + (x.id === mia ? 'mia' : '') + '" title="' + esc(nom) + ': ' + (x.valor === null ? 'sin dato' : C.formatoNumero(x.valor, 2) + ' €/m²') + '">' +
        '<span class="pos">' + (x.posicion || '—') + '</span><span class="nom">' + esc(nom) + '</span>' +
        '<span class="barra" style="width:' + ancho.toFixed(1) + '%"></span><span class="val">' + (x.valor === null ? 'sin dato' : C.formatoNumero(x.valor, x.valor < 100 ? 2 : 0)) + '</span></li>';
    }).join('');
    $('rank-sub').textContent = (vt ? 'valor tasado, ' + (estado.antig === 'total' ? 'todas las antigüedades' : estado.antig === 'hasta5' ? 'hasta 5 años' : 'más de 5 años') : 'suelo urbano, ' + NOMBRE_TRAMO[estado.tramo].toLowerCase()) + ' · ' + C.periodoLegible(periodo);
  }

  function pintarFuentes() {
    $('lista-fuentes').innerHTML = D.fuentes_orden.map(function (fid) {
      var f = D.fuentes[fid];
      return '<li><strong>' + esc(f.organismo) + '</strong> — ' + esc(f.operacion) + '. ' + esc(f.tabla) + '. ' +
        '<a href="' + esc(f.url) + '" rel="noopener noreferrer">Fichero</a> · <a href="' + esc(f.url_pagina) + '" rel="noopener noreferrer">Página</a>' +
        (f.url_metodologia ? ' · <a href="' + esc(f.url_metodologia) + '" rel="noopener noreferrer">Metodología</a>' : '') +
        '. ' + (f.act ? 'Última actualización de la fuente: ' + fechaLegible(f.act) : 'La fuente no publica fecha de actualización del fichero; fecha de referencia de los datos indicada junto a cada cifra') + '. Descargado: ' + fechaLegible(f.desc) + '. <em>' + esc(f.cita) + '</em>.</li>';
    }).join('');
  }

  // ---------- ciclo ----------
  function actualizar() {
    sincronizarControles();
    pintarResultados(); pintarEstimacion(); pintarComparacion(); pintarGrafico(); pintarRanking();
    escribirHash();
  }
  function enlazar() {
    $('sel-zona').addEventListener('change', function (e) { estado.zona = e.target.value; estado.muni = ''; actualizar(); });
    $('sel-muni').addEventListener('change', function (e) {
      estado.muni = e.target.value;
      if (estado.muni) estado.tramo = D.munis[estado.muni].tr;
      actualizar();
    });
    $('sel-antig').addEventListener('change', function (e) { estado.antig = e.target.value; actualizar(); });
    $('sel-tramo').addEventListener('change', function (e) { estado.tramo = e.target.value; actualizar(); });
    $('in-m2').addEventListener('input', function (e) { estado.m2 = e.target.value; pintarEstimacion(); escribirHash(); });
    $('in-parcela').addEventListener('input', function (e) { estado.parcela = e.target.value; pintarEstimacion(); escribirHash(); });
    [['seg-metrica', 'metrica'], ['seg-rango', 'rango'], ['seg-rank', 'rank']].forEach(function (par) {
      $(par[0]).addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b) return;
        estado[par[1]] = par[1] === 'rango' ? Number(b.dataset.v) : b.dataset.v; actualizar();
      });
    });
    var t; window.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(pintarGrafico, 150); });
    document.addEventListener('tema-cambiado', pintarGrafico);
    if (window.matchMedia) window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', pintarGrafico);
  }

  poblarZonas(); poblarComparadores(); leerHash(); enlazar(); pintarFuentes(); actualizar();
})();
