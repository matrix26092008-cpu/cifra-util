---
tema: calc-mcd-mcm
titulo: Cómo se obtienen el MCD y el mcm de dos enteros
h1: Calculadora de MCD y mcm con descomposición en factores primos
titulo_seo: Calculadora de MCD y mcm: máximo común divisor y múltiplo
descripcion: Calcula el MCD y el mcm de dos números enteros con el algoritmo de Euclides y consulta la descomposición en factores primos de cada uno de ellos.
entradilla: Escribe dos enteros positivos y obtén su máximo común divisor, su mínimo común múltiplo y la factorización en primos de ambos.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Simplificar una fracción, repartir objetos en grupos iguales o saber cuándo coinciden dos ciclos son problemas que se resuelven con el mismo par de herramientas: el máximo común divisor y el mínimo común múltiplo. Esta calculadora te da ambos a la vez y te muestra de qué primos están hechos los números de partida.

### Qué significa cada resultado

El **MCD** es el mayor número que divide a la vez a los dos valores sin dejar resto. El **mcm** es el menor número positivo que es múltiplo de los dos. Cuando el MCD vale 1 se dice que los números son primos entre sí, es decir, que no comparten ningún factor.

### El método que usa la herramienta

En lugar de probar divisores uno por uno, se aplica el algoritmo de Euclides: MCD(a, b) = MCD(b, a mod b). Se repite la división, sustituyendo el par por el divisor y el resto, hasta que el resto sea 0; el último divisor es el MCD. Después, el mcm sale de la relación mcm(a, b) = a·b / MCD(a, b).

### Un ejemplo paso a paso

Tomemos 48 y 180. Dividimos 180 entre 48: cociente 3 y resto 36. Ahora el par es 48 y 36; el resto de dividir 48 entre 36 es 12. Después, 36 entre 12 da resto 0, así que el **MCD es 12**. Para el mcm multiplicamos 48 por 180 y dividimos entre 12, lo que da **720**.

La descomposición lo confirma: 48 = 2⁴·3 y 180 = 2²·3²·5. El MCD toma cada primo con su menor exponente (2²·3 = 12) y el mcm con el mayor (2⁴·3²·5 = 720).

### Casos que conviene probar

- **12 y 18** dan MCD 6 y mcm 36.
- **7 y 13**, ambos primos, dan MCD 1 y mcm 91, que es su producto.
- **15 y 15** devuelven 15 en los dos resultados, porque un número coincide consigo mismo.
- **1 y 9** dan MCD 1 y mcm 9: el 1 no altera el múltiplo.
- **100 y 75** dan MCD 25 y mcm 300.

### Límites de la calculadora

Acepta únicamente enteros entre 1 y 1.000.000, de modo que no sirve con cero, negativos ni decimales. En el extremo superior, 1.000.000 y 999.999 son consecutivos y, por tanto, primos entre sí: su MCD es 1 y su mcm alcanza 999.999.000.000, el producto de ambos.

La factorización se muestra para cada número por separado. Si necesitas el MCD de más de dos valores, calcula el de los dos primeros y repite la operación con ese resultado y el tercero, y así sucesivamente.

Úsala para comprobar tus ejercicios, no para sustituirlos: entender por qué sale cada resultado te servirá más en el examen que copiarlo.
