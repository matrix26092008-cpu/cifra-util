---
tema: calc-percentil-bebe
titulo: Qué dicen el percentil y la puntuación z del peso y la talla
h1: Calculadora de percentil de peso y talla del bebé según la OMS
titulo_seo: Calculadora de percentil de peso y talla del bebé (OMS)
descripcion: Introduce sexo, meses, peso y talla de tu hijo y obtén su percentil y su puntuación z con los patrones de crecimiento de la OMS, de 0 a 5 años. Gratis.
entradilla: Indica el sexo, la edad en meses, el peso y la talla de tu hijo o hija y la calculadora los sitúa en las tablas de la OMS. Sirve para entender los números, no para valorar al niño.
periodo_datos: 2006
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

## Dos formas de contar lo mismo

El percentil sitúa una medida dentro de un grupo de referencia de niños del mismo sexo y la misma edad. Si sale 50, el niño está justo en el centro. La puntuación z expresa esa posición de otro modo: cuántas desviaciones típicas separan la medida de la mediana. El 0 es la mediana, los valores negativos quedan por debajo y los positivos por encima.

Ninguno de los dos es un diagnóstico. Son una descripción, y por sí solos no explican por qué un niño está donde está. Quien debe interpretarlos es su pediatra, que conoce los antecedentes, la alimentación y la complexión de la familia.

### Cómo se calcula

La herramienta aplica el método LMS de los Patrones de Crecimiento Infantil de la OMS. Para cada sexo y cada mes de edad, de 0 a 60, las tablas oficiales dan tres parámetros: L (la asimetría de la distribución), M (la mediana) y S (la dispersión). En la talla, L vale 1 y la puntuación z se reduce a (y − M) / (M·S). En el peso, cuando L no es 0, se usa z = ((y/M)^L − 1) / (L·S).

Los pesos muy extremos reciben una corrección: por encima de 3 o por debajo de −3, el valor se reescribe con las curvas SD3 y SD2 (o sus equivalentes negativas) para que las colas no se disparen. El percentil final es 100·Φ(z), siendo Φ la curva normal estándar.

### Un ejemplo resuelto

Una niña de 36 meses que pesa 23 kg y mide 90 cm. El peso da una puntuación z de 3,73 y un percentil de 99,99, es decir, en el extremo superior de la tabla. La talla da una z de -1,33 y un percentil de 9,23, algo por debajo del centro. Esa diferencia entre peso y talla es justo el tipo de dato que conviene comentar en la revisión del pediatra.

En el otro extremo, una niña de 23 meses con 11 kg y 85 cm obtiene una z de -0,2 en peso y de -0,16 en talla: percentiles de 42,24 y 43,49, casi centrados.

### Límites de la calculadora

- Solo cubre desde el nacimiento hasta los 5 años, con la edad en meses cumplidos.
- Valora un único momento. El crecimiento se evalúa con varias medidas a lo largo del tiempo, no con una sola.
- No corrige por prematuridad ni por enfermedades.
- Los patrones de la OMS describen un crecimiento en condiciones favorables; son una referencia y no un objetivo.
- Si te equivocas en el mes o en la medida, el resultado cambia: revisa los datos antes de preocuparte.

Lleva los resultados a la próxima cita con el pediatra y coméntalos con él.
