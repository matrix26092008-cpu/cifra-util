---
tema: calc-ecuacion-circunferencia
titulo: Forma ordinaria y forma general de la circunferencia
h1: Ecuación de la circunferencia: calcula centro y radio
titulo_seo: Ecuación de la circunferencia: centro, radio y forma
descripcion: Obtén la ecuación de una circunferencia desde su centro y radio, o halla ambos a partir de D, E y F, con aviso cuando la expresión no representa ninguna.
entradilla: Trabaja en las dos direcciones: escribe la ecuación a partir del centro o extrae centro y radio de la forma desarrollada.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Todos los puntos de una circunferencia equidistan del centro C(h, k). Esa condición, escrita con la fórmula de la distancia y elevada al cuadrado, es la forma ordinaria:

(x − h)² + (y − k)² = r²

Si se desarrollan los cuadrados y se agrupa todo, aparece la forma general x² + y² + Dx + Ey + F = 0.

### Tres lecturas de ejemplo

| Datos | Centro | Radio |
| --- | --- | --- |
| D = −4, E = 6, F = −12 | (2, −3) | 5,00 |
| D = 1, E = −3, F = 0 | (−0,50, 1,50) | 1,58 |
| D = 0, E = 0, F = −2 | (0, 0) | 1,41 |

Las reglas para leerlas son h = −D/2, k = −E/2 y r = √(h² + k² − F).

Un detalle útil del segundo caso: como F es cero, el origen satisface la ecuación, así que esa circunferencia pasa por él.

### Del centro a la general

Para el camino de ida se usa D = −2h, E = −2k y F = h² + k² − r². Con centro en el origen y radio 3, los dos primeros coeficientes se anulan y queda x² + y² − 9 = 0.

### Cuándo no hay circunferencia

No basta con que la expresión tenga x² e y². El valor h² + k² − F es el cuadrado del radio y debe ser positivo. Si sale cero, solo la cumple un punto; si sale negativo, ningún punto real. En ambas situaciones verás un aviso en lugar del radio.

### Antes de introducir los coeficientes

Comprueba que x² e y² tengan coeficiente 1. Si los dos van multiplicados por el mismo número, divide la ecuación entera entre él. Pasa también al primer miembro cualquier término que esté a la derecha, cambiándole el signo.

### Límites

La herramienta no trata elipses, parábolas ni expresiones con el producto xy. Tampoco calcula tangentes o cortes con rectas. El radio que escribas en el primer modo tiene que ser mayor que cero.
