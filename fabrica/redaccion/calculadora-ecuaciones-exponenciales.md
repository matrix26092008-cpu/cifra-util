---
tema: calc-ecuacion-exponencial
titulo: Cuando la incógnita está en el exponente
h1: Calculadora de ecuaciones exponenciales con logaritmos
titulo_seo: Ecuaciones exponenciales con logaritmos: calculadora
descripcion: Resuelve ecuaciones del tipo a·b^(kx) + c = d, con base numérica o el número e: aísla la potencia, aplica logaritmos y detecta si no hay solución real.
entradilla: Introduce a, b, k, c y d. La herramienta deja sola la potencia y, si es posible, despeja el exponente.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Una ecuación como 2 elevado a x igual a 8 se resuelve de cabeza. En cuanto los números dejan de ser potencias evidentes, hacen falta los logaritmos, que son precisamente la operación que responde a la pregunta «¿a qué exponente?».

### El orden de los pasos

Se parte de a·b^(k·x) + c = d.

1. Resta c en los dos miembros y divide entre a. Queda b^(k·x) = q.
2. Mira el signo de q.
3. Si es positivo, toma logaritmos: x = ln q / (k·ln b).

No apliques el logaritmo antes de aislar la potencia: el logaritmo de una suma no se puede separar en trozos.

### Ejemplo completo

Para 3·2^x + 1 = 25:

- Al restar 1 y dividir entre 3 resulta 2^x = 8.
- Como q = 8 es potencia de 2, el exponente es **x = 3**.

Sustituyendo, 3 por 8 más 1 devuelve 25.

### Resultados no enteros

La ecuación 2^x = 10 da x = 3,32, un valor entre 3 y 4, como cabe esperar porque 8 es menor que 10 y 16 es mayor. Con base e, la solución de e^x = 10 es 2,30, el logaritmo neperiano de 10.

### Exponentes negativos

Una base menor que 1 hace que la potencia decrezca al aumentar x. En 2·0,5^x = 16 se llega a 0,5^x = 8, y la solución es −3. No es ningún error.

### Sin solución

Una potencia de base positiva nunca vale cero ni un número negativo. Si al aislarla obtienes q ≤ 0, la ecuación no tiene solución real. Ocurre, por ejemplo, con 2·5^x + 10 = 4, donde q sale −3.

### Condiciones de uso

La base debe ser positiva y distinta de 1, y tanto a como k distintos de cero. Solo se resuelve esta estructura, con la incógnita en un único exponente. Las ecuaciones con varias potencias de x, que suelen pedir un cambio de variable, o aquellas en las que x aparece además fuera del exponente, quedan fuera.
