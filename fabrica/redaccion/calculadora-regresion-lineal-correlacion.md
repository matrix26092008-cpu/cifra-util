---
tema: calc-regresion-lineal
titulo: Recta de regresión y correlación: cómo interpretar el ajuste
h1: Calculadora de regresión lineal y correlación
titulo_seo: Calculadora de regresión lineal y correlación por pares
descripcion: Calcula la recta de mínimos cuadrados, el coeficiente de correlación, el de determinación y una predicción a partir de tus pares de datos, con ejemplos.
entradilla: Pega tus parejas de valores y descubre qué recta los resume mejor y hasta qué punto puedes fiarte de ella para predecir.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Cuando dos variables se anotan juntas, lo primero es dibujar la nube de puntos. Si tiene aspecto alargado, una recta puede resumirla. El método de mínimos cuadrados elige la que hace menor la suma de los errores verticales al cuadrado.

### Lo que devuelve

La recta se escribe y = a + b·x. La pendiente b es Sxy/Sxx y la ordenada a se obtiene restando b·x̄ a la media de y. El coeficiente r, igual a Sxy dividido entre la raíz de Sxx·Syy, va de -1 a 1. Su cuadrado es el coeficiente de determinación.

### Ajuste perfecto

Con (0, 1), (1, 3) y (2, 5) los puntos están alineados: pendiente 2,00, ordenada 1,00 y r = 1,00.

### Ajuste a medias

Los pares (1, 1), (2, 3) y (3, 2) dan pendiente 0,50 y r = 0,50. El coeficiente de determinación es 0,25: la recta solo explica una cuarta parte de la variación de y.

Con una serie algo más larga, (1, 2), (2, 4), (3, 5), (4, 4), (5, 5), resulta y = 2,20 + 0,60·x, con r = 0,77. Si x vale 6, la predicción es 5,80.

### Dos trampas habituales

Una r cercana a 1 no garantiza que la relación sea lineal. Los puntos (1, 1), (2, 4), (3, 9), (4, 16) alcanzan 0,98 y, sin embargo, siguen una curva: la recta predice 20,00 para x = 5.

Y una r de 0,00 no significa independencia. En (-1, 1), (0, 0), (1, 1) la pendiente es nula y la ordenada 0,67, aunque y depende claramente de x.

### Antes de sacar conclusiones

Un solo dato atípico puede girar la recta, sobre todo con muestras cortas. Correlación tampoco es causalidad. Al predecir, quédate dentro del intervalo de x que has observado, y si todos los valores de x o de y son iguales, asume que algunos de estos indicadores no se pueden calcular.
