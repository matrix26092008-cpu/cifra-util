---
tema: calc-bomba-calor-consumo
titulo: Cuánta electricidad gasta una bomba de calor frente a tu calefacción
h1: Calculadora de consumo de una bomba de calor para calefacción
titulo_seo: Consumo de bomba de calor: calculadora de calefacción
descripcion: Estima la electricidad anual de una bomba de calor para calefacción y agua caliente y compárala con el consumo del sistema que ya tienes en casa.
entradilla: Indica cuánta energía necesita tu casa para calentarse y para el agua caliente, qué bomba piensas instalar y qué sistema tienes ahora. Verás el consumo y el ahorro.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-19
---

Cambiar la caldera por una bomba de calor suele plantearse con una pregunta práctica: ¿cuánta electricidad gastaré al año y cuánta energía me ahorro respecto a lo que uso hoy? Esta herramienta aplica el método con que el IDAE calcula el ahorro de energía final al instalar bombas de calor, y lo reduce a unos pocos datos.

### Qué datos se piden

- La **demanda de calefacción** de la vivienda, en kilovatios hora al año: la energía térmica que necesitas, no la que factura tu compañía.
- La **demanda de agua caliente sanitaria (ACS)**, también en kilovatios hora al año. Puede ser cero si el agua se calienta con otro equipo.
- La **tecnología** de la bomba: aerotermia, geotermia, hidrotermia, o una opción propia en la que escribes el rendimiento de tu equipo.
- El **sistema de calefacción anterior**, del que depende la eficiencia con la que se compara.

### Cómo se calcula

Una bomba de calor no genera calor quemando algo: mueve el que ya existe en el aire, el suelo o el agua, y gasta electricidad para hacerlo. Cuanta más energía térmica entrega por cada unidad de electricidad, mejor es su rendimiento estacional, el **SCOP**. Por eso el consumo con la bomba es la demanda de calefacción dividida entre el SCOP de calefacción, más la demanda de agua caliente dividida entre el SCOP de agua caliente.

El consumo anterior se obtiene sumando las dos demandas y dividiendo por la eficiencia del sistema que sustituyes. El **ahorro** es la diferencia entre ambos consumos, y la herramienta lo muestra también en porcentaje del consumo anterior.

Los rendimientos por defecto de cada tecnología y sistema salen de las tablas 1 y 2 de la metodología del IDAE (Guías y metodologías 003, 2025). Si conoces el SCOP real de tu equipo, puedes introducirlo.

### Cómo leer los resultados

La cifra principal es la electricidad anual de la bomba, en kilovatios hora. Debajo aparecen lo que gastaba el sistema anterior, el ahorro en kilovatios hora y el ahorro en porcentaje. Cuanto menos eficiente sea el sistema actual, mayor es la diferencia; con una resistencia eléctrica, por ejemplo, el salto suele ser mayor que con otra bomba de calor.

### Límites

- Son **kilovatios hora**, no euros. La herramienta no aplica precios de la luz ni del combustible, así que no estima la factura.
- Solo vale tanto como las demandas que introduces. Si las has estimado mal, el resultado se desplaza en la misma proporción.
- Los rendimientos por defecto son valores medios de una metodología: tu instalación real puede dar otros.
- No incluye el coste del equipo, la obra, las ayudas ni el mantenimiento.
- La demanda de refrigeración no se calcula.
