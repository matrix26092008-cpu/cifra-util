# Prueba del control de calidad

Fecha de la prueba: 2026-12-14 (la de la muestra). Base: página real de Zaragoza.

| # | Caso | Esperado | Resultado | ¿Bien? | Motivo que da el robot |
|---|---|---|---|---|---|
| 1 | Página correcta (control) | VERDE | ROJO | **NO** | Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 |
| 2 | Sin fuente: se quitan los enlaces a las fuentes oficiales | ROJO | ROJO | sí | Fuente oficial: la página no enlaza la fuente mivau_vt_4; la página no enlaza la fuente mivau_suelo_4; la página no enlaza la fuente mivau_suelo_4_5; la página no enlaza la fuente ine_padron / Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 |
| 3 | Cifra distinta a la oficial: 2240,3 → 2260,3 €/m² | ROJO | ROJO | sí | Cifras iguales a las oficiales: cifra «2260,3» no está en los datos oficiales de la pieza / Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 |
| 4 | Duplicada: el mismo tema ya está publicado | ROJO | ROJO | sí | Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 |
| 5 | Casi idéntica con otro nombre (clon de Zaragoza) | ROJO | ROJO | sí | Texto único: casi idéntico a «precio-vivienda-municipio-zaragoza» (similitud 1.00 > 0.3): contenido casi igual con otro nombre |
| 6 | Sin nota de método («Tu caso concreto puede variar.») | ROJO | ROJO | sí | Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 / Aviso orientativo: falta la nota de método («Tu caso concreto puede variar.») |
| 7 | Titular (H1) de 71 caracteres (máx. 70) | ROJO | ROJO | sí | Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 / Metadatos SEO: titular de 71 caracteres (máximo 70) |
| 8 | Sin fecha de actualización de la fuente (no concluyente) | AMBAR | ROJO | **NO** | Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 |
| 9 | Pensiones con fórmula sin verificar en BOE/Seguridad Social | AMBAR | ROJO | **NO** | Sin duplicados: el tema ya está producido en la pieza 2026-12-15_04-358 |

**Resultado: HAY FALLOS** (6/9 casos como se esperaba).
