---
tema: calc-extremos-monotonia
titulo: Lo que cuenta el signo de la derivada
h1: Máximos, mínimos y crecimiento de un polinomio: calculadora
titulo_seo: Máximos y mínimos de un polinomio: calculadora y monotonía
descripcion: Calcula extremos relativos e intervalos de crecimiento y decrecimiento de polinomios de hasta grado 3 estudiando el signo de la derivada, con ejemplo resuelto.
entradilla: Teclea los coeficientes de un polinomio de grado 3 como mucho y obtén dónde sube, dónde baja y en qué puntos cambia.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Para saber si una función sube o baja no hace falta dibujarla: su derivada lo dice. Donde P'(x) es positiva, el polinomio crece; donde es negativa, decrece; y los candidatos a máximo o mínimo son los puntos en que se anula.

### Un estudio completo

Tomemos P(x) = −2x³ + 3x² + 12x, que se introduce como «−2 3 12 0».

**Derivada:** P'(x) = −6x² + 6x + 12.

**Puntos críticos:** al igualarla a cero salen x = −1 y x = 2.

**Signo y monotonía:**

- A la izquierda de −1 la derivada es negativa: la función decrece.
- Entre −1 y 2 es positiva: crece.
- A partir de 2 vuelve a ser negativa: decrece.

**Conclusión:** hay un mínimo relativo en (−1, −7) y un máximo relativo en (2, 20).

### Anularse no basta

El cambio de signo es imprescindible. En x³ − 3x² + 3x la derivada vale cero en x = 1, pero es positiva a ambos lados, así que la función sigue creciendo: ese punto, (1, 1), no es extremo. Y en x³ + 3x la derivada no se anula nunca, con lo que tampoco hay máximos ni mínimos.

### Parábolas y rectas

En grado 2 solo existe un punto crítico, el vértice. Para x² − 4x + 3 es un mínimo en (2, −1); para −x² + 4x, un máximo en (2, 4). Una recta como 2x − 5 tiene pendiente constante y ningún extremo.

### Cómo escribir los coeficientes

Van del término de mayor grado al independiente, separados por espacios o por punto y coma. No omitas los huecos: x³ − 3x + 2 es «1 0 −3 2», y da un máximo en (−1, 4) y un mínimo en (1, 0). La coma y el punto se reservan para los decimales.

### Qué queda fuera

La calculadora admite hasta grado 3. No estudia cocientes, raíces ni funciones trigonométricas, tampoco calcula extremos absolutos en un intervalo cerrado; para eso tendrías que comparar los valores en los extremos del intervalo con los de los puntos críticos interiores. La curvatura y los puntos de inflexión, que dependen de la segunda derivada, tampoco forman parte del resultado.
