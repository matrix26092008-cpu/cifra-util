---
tema: calc-matrices
titulo: Primero el determinante, después la inversa
h1: Calculadora de matrices: determinante e inversa 2×2 y 3×3
titulo_seo: Calculadora de matrices: determinante e inversa 2×2 y 3×3
descripcion: Calcula el determinante y la matriz inversa de matrices 2×2 y 3×3. Comprueba tus ejercicios de Bachillerato y descubre cuándo una matriz no es invertible.
entradilla: Elige el orden de la matriz, rellena sus elementos y obtén el determinante. Si no es nulo, verás también cada término de la inversa.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

Antes de intentar invertir una matriz cuadrada hay una pregunta que lo decide todo: ¿cuánto vale su determinante? Si es cero, no existe inversa y puedes dejar de calcular. La herramienta sigue ese mismo orden.

### Orden 2

Para una matriz con filas (a11, a12) y (a21, a22):

det = a11·a22 − a12·a21

La inversa sale casi de memoria: intercambia los dos elementos de la diagonal principal, cambia el signo a los otros dos y divide todo entre el determinante.

Con las filas (4, 7) y (2, 6) el determinante es 10,00. La inversa queda formada por las filas (0,60; −0,70) y (−0,20; 0,40).

### Orden 3

Aquí se trabaja con adjuntos. El adjunto de un elemento es el determinante 2×2 que queda al tachar su fila y su columna, con el signo alterno que le corresponde según su posición. Después se traspone la matriz de adjuntos y se divide entre det(A):

A⁻¹ = adj(A)ᵀ / det(A)

Toma las filas (2, 1, 1), (1, 3, 2) y (1, 0, 0). La tercera fila tiene dos ceros, así que conviene desarrollar por ella: solo sobrevive un término y el determinante es −1,00. La inversa tiene como filas (0, 0, 1), (−2, 1, 3) y (3, −1, −5). Que todos los elementos salgan enteros no es casualidad: al dividir entre −1 solo cambian los signos.

### Cuando no hay inversa

Prueba con las filas (1, 2, 3), (4, 5, 6) y (7, 8, 9). Parece una matriz corriente, pero su determinante es 0,00: la fila central es el promedio de las otras dos, de modo que las filas son linealmente dependientes. La calculadora la marca como no invertible y no muestra inversa.

### Cómo aprovecharla para estudiar

- Resuelve primero a mano y usa el resultado solo para contrastar.
- Si discrepas, revisa el patrón de signos de los adjuntos y la trasposición, dos despistes habituales.
- Multiplica A por la inversa: debe salir la identidad.

### Límites

Solo admite órdenes 2 y 3. No calcula rangos, no resuelve sistemas paso a paso ni trabaja con parámetros: si tu ejercicio incluye una letra como k, tendrás que discutirla por escrito. Los elementos de la inversa aparecen redondeados a dos decimales, por lo que una fracción periódica se verá aproximada y el producto de comprobación podría no dar exactamente la identidad.
