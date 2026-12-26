---
tema: calc-binomio-newton
titulo: Desarrollar (ax + b)^n sin multiplicar paréntesis uno a uno
h1: Calculadora del binomio de Newton con triángulo de Pascal
titulo_seo: Calculadora del binomio de Newton y triángulo de Pascal
descripcion: Desarrolla (ax + b) elevado a n, localiza el coeficiente de la potencia de x que te interese y repasa con ejemplos cómo influyen los signos y los factores.
entradilla: Introduce a, b, el exponente y el grado del término buscado. Tendrás ese coeficiente junto al resto del polinomio para corregir tus ejercicios.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Elevar un binomio al cuadrado se hace de memoria; a partir de la cuarta o quinta potencia, multiplicar paréntesis se convierte en una fuente segura de despistes. La fórmula de Newton da cada término por separado: C(n,k)·aᵏ·bⁿ⁻ᵏ·xᵏ, con k desde 0 hasta n.

### Tres ingredientes en cada coeficiente

- El número combinatorio C(n,k), que se lee en la fila n del triángulo de Pascal.
- La potencia de a, con el mismo exponente que x.
- La potencia de b, con el exponente que falta hasta n.

En el triángulo, cada número interior es la suma de los dos que tiene encima. La fila 4 es 1, 4, 6, 4, 1, de modo que en (x + 1)⁴ el coeficiente de x² vale **6,00** y la suma de todos es 16,00.

### Cuando b es negativo

Pide el término en x³ de (x − 2)⁵. El número combinatorio es 10 y b queda al cuadrado, así que sale **40,00** en positivo. En cambio, el término independiente es −32 y el de x⁴ es −10. Los signos cambian según la paridad del exponente de b, no por turnos caprichosos.

### Cuando a no es 1

En (2x + 3)³ el triángulo solo aporta un 3 al término cuadrático, pero el coeficiente real es **36,00**, porque el 2 también se eleva al cuadrado. Los otros tres son 8, 54 y 27, y juntos suman 125. Para (3x − 1)⁴ aparecen 81, −108, 54, −12 y 1.

### Una comprobación rápida

Sustituye x por 1 en la expresión original: el resultado debe coincidir con la suma de los coeficientes. En (1 + x)¹⁰ esa suma es 1024, hay 11 términos y el central es 252.

### Hasta dónde llega

La calculadora trabaja con exponentes enteros no negativos. Con n igual a 0 devuelve un único término de valor 1, y con a igual a 0 desaparece la x, como en (0x + 2)³, que se queda en 8. No desarrolla exponentes negativos o fraccionarios, que dan series sin final, ni potencias de tres sumandos. Tampoco admite letras en los coeficientes: a y b han de ser números concretos.
