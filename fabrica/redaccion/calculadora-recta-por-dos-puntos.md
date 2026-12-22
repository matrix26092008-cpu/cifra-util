---
tema: calc-recta-dos-puntos
titulo: De dos puntos a la ecuación: pendiente y cortes con los ejes
h1: Calculadora de la recta que pasa por dos puntos
titulo_seo: Ecuación de la recta por dos puntos: calculadora online
descripcion: Escribe las coordenadas de dos puntos y obtén la ecuación y = mx + n, la pendiente, la ordenada en el origen y el corte con el eje X, con su gráfica.
entradilla: Dos puntos distintos determinan una única recta. Introduce sus coordenadas y verás la ecuación, de dónde sale y cómo queda dibujada.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

En los ejercicios de funciones lineales se repite una tarea: te dan dos parejas de coordenadas y te piden la expresión de la recta. Se resuelve en dos pasos, y conviene hacerlos en este orden.

### Primero, la pendiente

La pendiente indica cuánto varía y por cada unidad que avanza x:

m = (y2 − y1) / (x2 − x1)

El error habitual es mezclar el orden, restando «el segundo menos el primero» arriba y lo contrario abajo. Si mantienes el mismo orden en numerador y denominador, da igual qué punto llames primero.

### Después, la ordenada en el origen

Con m ya conocida, sustituyes un punto cualquiera: n = y1 − m·x1. El resultado es el valor de y cuando x vale 0, y la ecuación queda y = m·x + n.

### Ejemplo resuelto

Toma los puntos (−2, 3) y (4, 0). La pendiente es (0 − 3) / (4 − (−2)), que da **−0,5**: la recta baja. La ordenada en el origen es 3 − (−0,5)·(−2) = **2**. Por tanto, la ecuación es y = −0,5x + 2.

Para saber dónde cruza el eje horizontal se iguala y a cero y se despeja: x = −n / m, que aquí es **4**. Coincide con el segundo punto, cuya segunda coordenada ya era 0, lo que sirve de comprobación.

### Otros casos que merece la pena probar

- Con (0, 0) y (4, 3) la recta pasa por el origen: es una función de proporcionalidad, con pendiente 0,75.
- Con (1, 5) y (7, 5) las dos alturas coinciden. La pendiente es 0, la ecuación es y = 5 y no hay corte con el eje X.
- Con (1, 2) y (3, 8) sale y = 3x − 1, que corta el eje horizontal en un valor periódico, aproximadamente 0,33.

### Dónde se detiene la calculadora

Si los dos puntos tienen la misma x, la recta es vertical. Se escribe x = constante, no admite la forma y = m·x + n y verás un aviso en lugar de un resultado. Tampoco sirve si los dos puntos son el mismo, porque por uno solo pasan infinitas rectas.

Las cifras con muchos decimales se muestran redondeadas. Si tu profesor pide el resultado exacto, escríbelo como fracción a partir de las dos restas, sin convertirlo a decimal. La gráfica ayuda a detectar un signo cambiado: si esperabas una recta creciente y la ves bajar, revisa las coordenadas.
