---
tema: calc-sistema-ecuaciones-2x2
titulo: Dos incógnitas, dos ecuaciones: cómo leer el resultado
h1: Sistema de ecuaciones 2x2: calculadora por la regla de Cramer
titulo_seo: Sistema de ecuaciones 2x2: calculadora con solución
descripcion: Resuelve sistemas de dos ecuaciones con dos incógnitas y ecuaciones de primer grado. Te dice si hay una solución, ninguna o infinitas, y cuál es.
entradilla: Introduce los coeficientes y obtén los valores de x e y. Si las ecuaciones se contradicen o dicen lo mismo, la calculadora te avisa.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

«La suma de dos números es 10 y su diferencia es 2». El enunciado clásico de la ESO se traduce en x + y = 10 y x − y = 2, y es un buen punto de partida para ver qué hace la herramienta por dentro.

### Primero, ordenar

Cada ecuación debe quedar como a1·x + b1·y = c1 (y a2·x + b2·y = c2 la segunda): las incógnitas a un lado y el número suelto al otro. Ojo con los coeficientes invisibles. En «x − y» el de la x es 1 y el de la y es −1, y si una letra no aparece, su coeficiente es 0.

### La cuenta

La calculadora usa la regla de Cramer. Halla el determinante, D = a1·b2 − a2·b1, y si no es nulo divide: x = Dx/D, y = Dy/D.

En el ejemplo de la suma y la diferencia, D = −2, Dx = −12 y Dy = −8. Por tanto **x = 6** e **y = 4**. Basta sumarlos y restarlos para comprobar que cumplen las dos condiciones.

### Las tres situaciones posibles

Cada ecuación es una recta en el plano, y eso explica los casos:

- **Las rectas se cruzan:** hay una única solución. Es lo que ocurre cuando D es distinto de cero.
- **Son paralelas:** no hay solución. Sucede con x + y = 1 y 2x + 2y = 5, porque duplicar la primera daría un 2 donde pone un 5.
- **Se superponen:** hay infinitas. Con x + y = 1 y 2x + 2y = 2, la segunda no aporta información nueva.

En los dos últimos casos el determinante es cero, así que no basta con mirarlo para distinguirlos.

### Ecuaciones de primer grado

En el otro modo se resuelve a·x + b = c. Para 2x + 3 = 11 la respuesta es x = 4. Cuando a vale cero desaparece la incógnita: si queda 5 = 5, sirve cualquier número; si queda 5 = 7, ninguno.

### Antes de dar por bueno el ejercicio

- Si tienes paréntesis o denominadores, simplifica antes de copiar los coeficientes.
- Los términos al cuadrado o los productos de incógnitas quedan fuera: el método solo vale para sistemas lineales.
- En un examen pueden pedirte sustitución, igualación o reducción. Aquí tienes la solución para contrastar, no el desarrollo.
- En los problemas con enunciado, revisa que el resultado tenga sentido: una edad negativa o media entrada de cine delatan un planteamiento erróneo, aunque el cálculo esté bien.
