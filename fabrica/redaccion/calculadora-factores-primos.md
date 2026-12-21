---
tema: calc-factores-primos
titulo: Descomponer un número entero en factores primos y divisores
h1: Calculadora de factores primos y divisores de un número
titulo_seo: Factores primos de un número: calculadora de divisores
descripcion: Descompón un número entero en factores primos, comprueba si es primo y obtén la cantidad y suma de sus divisores, su lista y los primos anterior y siguiente.
entradilla: Escribe un número entero y verás su descomposición en factores primos, todos sus divisores con su cantidad y su suma, y los primos que lo rodean.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

La factorización en números primos aparece en el currículo de la ESO como estrategia para resolver problemas con factores, múltiplos y divisores. Esta herramienta hace el trabajo mecánico: descompone el número y, a partir de ahí, calcula cuántos divisores tiene, cuánto suman y entre qué primos queda.

### Cómo se obtienen los datos

Si n = p1 elevado a e1 por p2 elevado a e2, y así sucesivamente, con cada p primo, entonces la cantidad de divisores es (e1 + 1) por (e2 + 1) y así sucesivamente, y la suma de divisores es el producto, para cada primo, de 1 + p + p al cuadrado + … hasta p elevado a e. Un número es primo cuando es mayor o igual que 2 y solo se divide entre 1 y entre sí mismo.

### Ejemplo con 360

El 360 se descompone en 2 × 2 × 2 × 3 × 3 × 5. Hay 6 factores contando repeticiones y 3 primos distintos. Los exponentes 3, 2 y 1 dan 4 × 3 × 2 = 24 divisores, cuya suma es 1.170. Los primos más cercanos son 359 y 367. La lista completa de divisores es 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 60, 72, 90, 120, 180 y 360.

### Otros números para comprobar

- **60** se escribe 2 × 2 × 3 × 5, tiene 12 divisores que suman 168 y queda entre 59 y 61.
- **24** tiene 8 divisores con suma 60, entre los primos 23 y 29.
- **97** es primo: sus únicos divisores son 1 y 97, suman 98, y sus vecinos primos son 89 y 101.
- **1001** es 7 × 11 × 13, con 8 divisores que suman 1.344; lo rodean 997 y 1.009.
- **2** es primo. La suma de sus divisores es 3 y el primo siguiente es 3.
- **1** no es primo. No tiene factores primos, su único divisor es él mismo y la suma es 1; el primo siguiente es 2.

### Limitaciones

- Solo admite enteros positivos; el 0 no se descompone.
- Con números muy grandes tarda más y, fuera del rango de la aritmética entera exacta, los resultados no son fiables.
- Descompone, pero no valora si el número sirve para un fin concreto como la criptografía.
