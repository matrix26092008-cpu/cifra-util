---
tema: calc-division-polinomios
titulo: Comprueba tu división larga de polinomios
h1: Calculadora de división de polinomios: cociente y resto
titulo_seo: División de polinomios: calculadora de cociente y resto
descripcion: Divide dos polinomios escribiendo sus coeficientes y obtén cociente, resto y el valor del dividendo en un punto, con ejemplos y consejos para evitar fallos.
entradilla: Pensada para revisar ejercicios: escribe los coeficientes del mayor grado al menor, con espacios entre ellos.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### La identidad que siempre se cumple

Toda división debe satisfacer P(x) = D(x)·Q(x) + R(x), con el resto de grado menor que el divisor. Si multiplicas el cociente por el divisor, sumas el resto y no recuperas el dividendo, hay un fallo en algún paso, casi siempre un signo al restar.

### Cómo escribir los datos

Cada número es el coeficiente de una potencia, sin saltarse ninguna. Para x⁶ − 64 hay que teclear 1 0 0 0 0 0 -64. Si omites los ceros, estarás dividiendo otro polinomio.

### Tres situaciones típicas

**Resto cero.** (x³ − 6x² + 11x − 6) : (x − 1) da x² − 5x + 6. El divisor es factor, así que 1 es raíz y puedes seguir factorizando.

**Resto con x.** (2x³ + 3x² − 4x + 5) : (x² + 1) tiene cociente 2x + 3 y resto −6x + 2.

**Divisor constante.** (4x² − 2x + 6) : 2 es simplemente repartir cada coeficiente: 2x² − x + 3.

### El punto de evaluación

La casilla x sirve para calcular P en ese valor. En el primer ejemplo, P(2) = 0, de modo que 2 es otra raíz. Cuando divides entre x − a y pones x = a, el resultado coincide con el resto: es el teorema del resto. Así, x² + 2x + 3 entre x + 1 deja resto 2, igual que P(−1).

### Si el divisor es mayor

Con 3x + 2 entre x² + 4 el cociente es cero y todo el dividendo queda como resto. Es correcto, aunque al principio sorprenda.

### Restricciones

Una sola variable y coeficientes numéricos; los parámetros como k o m no se admiten. Los decimales se escriben con coma: 0,5 1 entre 2 1 da cociente 0,25 y resto 0,75. No se puede dividir entre el polinomio nulo, y la herramienta no busca raíces ni factoriza por sí sola. Para estudiar el método, haz primero la división en papel y usa la pantalla solo al final.
