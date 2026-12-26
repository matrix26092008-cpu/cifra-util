---
tema: calc-raices-polinomio
titulo: Factorizar sin probar a ciegas
h1: Calculadora para factorizar polinomios y hallar sus raíces
titulo_seo: Factorizar polinomios de grado 3 y 4: calculadora online
descripcion: Factoriza polinomios de grado 3 o 4 con coeficientes enteros: factor común, raíces racionales con su multiplicidad y factores de segundo grado, explicados.
entradilla: Introduce los coeficientes y obtén las raíces racionales y el polinomio escrito como producto, el mismo trabajo que harías con la regla de Ruffini.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

En la ESO se aprende a factorizar combinando varias técnicas: sacar factor común, reconocer identidades notables y buscar raíces. La calculadora las encadena en ese orden y te permite revisar tu cuaderno.

### Un ejemplo que las usa casi todas

Sea 4x⁴ − 4x², con coeficientes «4 0 −4 0 0».

1. Todos son múltiplos de 4, que sale como factor común.
2. Faltan el término independiente y el de grado 1, así que x² también se extrae.
3. Queda x² − 1, una diferencia de cuadrados.

El resultado es **4x²(x − 1)(x + 1)**. Las raíces son −1, 0 y 1; el 0 es doble, de modo que contando repeticiones hay cuatro.

### Cómo busca las raíces

Toda raíz racional, escrita como fracción irreducible r/q, cumple que r divide al término independiente y q al coeficiente principal. Con esa lista de candidatas se divide por (q·x − r) mientras el resto sea cero.

En x³ − 6x² + 11x − 6 aparecen 1, 2 y 3, y la factorización es (x − 1)(x − 2)(x − 3). En x³ − 3x² + 4 salen −1 y 2, esta última dos veces: (x + 1)(x − 2)².

### Signo delante

Si el primer coeficiente es negativo, el factor común se lleva también el signo. Así, −2x³ + 2x² + 4x queda como −2x(x + 1)(x − 2).

### Cuando algo no se descompone más

Que un factor no tenga raíces racionales no siempre significa que sea irreducible si es de cuarto grado: x⁴ + 4 se parte en dos trinomios de segundo grado, y la herramienta intenta encontrarlos. En cambio, x³ − 2 se queda como está, porque su única raíz real no es una fracción.

### Entrada de datos

Los coeficientes van separados por espacios, del grado mayor al menor, con un 0 en cada hueco. Solo se admiten enteros y polinomios de tercer o cuarto grado. Si tu expresión tiene fracciones, multiplica todo por el común denominador antes de introducirla y recuerda dividir al final: las raíces no cambian, pero el factor numérico sí.

Las soluciones irracionales o complejas quedan dentro de los factores que no se han podido separar, así que una respuesta sin raíces racionales no quiere decir que el polinomio carezca de soluciones.
