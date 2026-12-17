---
tema: calc-semana-del-anio
titulo: Número de semana ISO de una fecha y fechas de cada semana
h1: Semana del año: calculadora del número de semana ISO 8601
titulo_seo: Semana del año: número de semana ISO 8601 de una fecha
descripcion: Averigua en qué semana del año cae cualquier fecha según ISO 8601, o consulta de qué lunes a qué domingo va una semana concreta de un año dado.
entradilla: Escribe una fecha y verás su número de semana ISO, el año ISO al que pertenece y cuántas semanas tiene; o elige año y semana para ver sus fechas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.5, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-17
---

Los calendarios de empresa, los plazos de entrega o los planes de producción suelen hablar de «semana 51» o «semana 1», y no siempre coinciden con lo que imaginas al mirar un calendario de pared. Esta calculadora aplica la norma ISO 8601 para decirte, sin ambigüedad, en qué semana cae una fecha, y también hace la operación inversa.

### La regla

En ISO 8601 las semanas van de lunes a domingo. La semana 1 de un año es la que contiene el **primer jueves** de ese año; dicho de otro modo, la que incluye el 4 de enero. La definición procede de la norma de 1988 y la reproduce el estándar federal estadounidense FIPS 4-1, de 1991.

De ahí un detalle importante: los primeros días de enero pueden pertenecer a la última semana del año anterior, y los últimos días de diciembre, a la semana 1 del siguiente. Por eso, además de la semana, la calculadora te da el **año ISO**.

### El cálculo paso a paso

1. Se busca el jueves de la semana de tu fecha: fecha + (4 − día ISO) días, con lunes = 1 y domingo = 7.
2. El año ISO es el año de ese jueves.
3. Semana = ⌊(día del año del jueves − 1) / 7⌋ + 1.

Un año ISO tiene 52 o 53 semanas; la calculadora te indica cuántas.

### Ejemplos

- **16 de diciembre de 2026**: es la semana **51** del año 2026, que tiene 53 semanas. Cae en miércoles (día 3).
- **1 de enero de 2026**: es jueves (día 4), de modo que pertenece a la semana **1** de 2026.
- **1 de enero de 2021**: viernes, pero todavía en la semana **53** del año ISO 2020.
- **3 de enero de 2027**: domingo (día 7), semana **53** del año ISO 2026.
- **El último lunes de diciembre de 2024**: ya es la semana **1** del año ISO 2025, que tiene 52 semanas. El domingo anterior sigue en la semana **52** de 2024.
- **El último lunes de diciembre de 2008**: semana **1** de 2009.
- **El día bisiesto de 2024**: semana **9**, un jueves.

En el modo inverso, si indicas año 2026 y semana 53, la calculadora te devuelve las fechas de lunes y domingo de esa semana; con año 2025 y semana 1, las de la semana que contiene el 4 de enero de 2025. Con 2020 y la semana 53 funciona igual, porque ese año ISO también la tiene.

### Límites

- Solo usa la numeración ISO 8601, de lunes a domingo. No coincide con otros sistemas de numeración semanal que empiecen en domingo o cuenten desde el 1 de enero.
- Una semana 53 solo existe en algunos años, no en todos; comprueba cuántas semanas tiene el año que consultas.
- Calcula con el calendario gregoriano y no tiene en cuenta festivos ni horarios.
