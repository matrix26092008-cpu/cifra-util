---
tema: calc-tasa-variacion-media
titulo: Cuánto cambia una función entre dos puntos
h1: Calculadora de tasa de variación media y recta secante
titulo_seo: Tasa de variación media: calculadora y recta secante
descripcion: Calcula la tasa de variación media de un polinomio en un intervalo y obtén la ecuación de la recta secante, con f(x₁), f(x₂) y los incrementos a la vista.
entradilla: Escribe los coeficientes de un polinomio y los dos extremos del intervalo para saber a qué ritmo medio crece o decrece la función.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Saber que una función vale más al final de un tramo que al principio dice poco si no se sabe cuánto ha avanzado la variable. La tasa de variación media junta las dos cosas en un solo cociente: lo que sube (o baja) la función dividido entre lo que se ha recorrido en el eje horizontal.

### La fórmula y su lectura geométrica

TVM = (f(x₂) − f(x₁)) / (x₂ − x₁)

Gráficamente, ese número es la pendiente de la recta que une los puntos de la curva situados en x₁ y en x₂, llamada secante. Conocida la pendiente, la recta queda escrita como y = TVM·x + f(x₁) − TVM·x₁.

### Un caso resuelto paso a paso

Tomemos el polinomio de coeficientes −4,9, 20 y 1,5, es decir, f(x) = −4,9x² + 20x + 1,5, entre x = 0 y x = 2.

- En el extremo izquierdo la función vale 1,5.
- En el derecho alcanza 21,9.
- El intervalo mide 2 unidades.

La diferencia de alturas repartida entre esas 2 unidades da una **tasa de 10,20**. La secante corta el eje vertical en 1,50, de modo que su ecuación es y = 10,2x + 1,5.

### Cómo introducir los datos

Los coeficientes se escriben separados por espacios, empezando por el término de mayor grado, y no se puede saltar ninguno: para x² se anota «1 0 0», porque faltan el término en x y el independiente. Admite hasta grado 6.

### Qué conviene vigilar

Una tasa igual a cero no significa que la función sea constante. Con f(x) = −x² + 4x entre 0 y 4, la curva sube y vuelve a bajar hasta la misma altura, así que la secante es horizontal aunque dentro del intervalo haya habido movimiento.

El orden de los extremos tampoco altera el resultado, porque numerador y denominador cambian de signo a la vez. En cambio, los dos valores de x tienen que ser distintos: con un intervalo de longitud nula habría que dividir entre cero.

Por último, esta herramienta trabaja solo con polinomios y ofrece un promedio del tramo. No calcula la variación instantánea en un punto, que es asunto de la derivada, ni acepta funciones racionales, exponenciales o trigonométricas.
