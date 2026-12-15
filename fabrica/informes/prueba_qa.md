# Prueba del control de calidad

Fecha de la prueba: 2026-12-14 (la de la muestra). Base: página real de Zaragoza.

| # | Caso | Esperado | Resultado | ¿Bien? | Motivo que da el robot |
|---|---|---|---|---|---|
| 1 | Página correcta (control) | VERDE | VERDE | sí | — |
| 2 | Sin fuente: se quitan los enlaces a las fuentes oficiales | ROJO | ROJO | sí | Fuente oficial: la página no enlaza la fuente mivau_vt_4; la página no enlaza la fuente mivau_suelo_4; la página no enlaza la fuente mivau_suelo_4_5; la página no enlaza la fuente ine_padron |
| 3 | Cifra distinta a la oficial: 2240,3 → 2260,3 €/m² | ROJO | ROJO | sí | Cifras iguales a las oficiales: cifra «2260,3» no está en los datos oficiales de la pieza |
| 4 | Duplicada: el mismo tema ya está publicado | ROJO | ROJO | sí | Sin duplicados: el tema ya está producido en la pieza 2026-12-15_02-358 |
| 5 | Casi idéntica con otro nombre (clon de Zaragoza) | ROJO | ROJO | sí | Texto único: casi idéntico a «precio-vivienda-municipio-zaragoza» (similitud 1.00 > 0.3): contenido casi igual con otro nombre / Sin duplicados: título idéntico al de la pieza 2026-12-15_02-358 |
| 6 | Sin nota de método («Tu caso concreto puede variar.») | ROJO | ROJO | sí | Aviso orientativo: falta la nota de método («Tu caso concreto puede variar.») |
| 7 | Titular (H1) de 71 caracteres (máx. 70) | ROJO | ROJO | sí | Metadatos SEO: titular de 71 caracteres (máximo 70) |
| 8 | Sin fecha de actualización de la fuente (no concluyente) | AMBAR | AMBAR | sí | Fecha de vigencia: falta la fecha de actualización o referencia de mivau_vt_4; falta la fecha de actualización o referencia de mivau_suelo_4; falta la fecha de actualización o referencia de mivau_suelo_4_5; falta la fecha de actualización o referencia de ine_padron |
| 9 | Pensiones con fórmula sin verificar en BOE/Seguridad Social | AMBAR | AMBAR | sí | Fórmula BOE/AEAT: fórmula «pensiones_minimas_cuantias» sin verificar contra BOE/AEAT (no figura en formulas_verificadas.json) / Pensiones: tu OK es obligatorio aunque todo salga bien |

**Resultado: TODO CORRECTO** (9/9 casos como se esperaba).
