---
tema: calc-combinatoria
titulo: Contar casos sin escribirlos: qué fórmula toca en cada problema
h1: Calculadora de combinatoria: permutaciones y combinaciones
titulo_seo: Calculadora de combinatoria, permutaciones y variaciones
descripcion: Calcula factoriales, permutaciones, variaciones y combinaciones, con y sin repetición, y aprende a elegir la fórmula con dos preguntas y ejemplos resueltos.
entradilla: Elige el tipo de recuento, escribe n y k y obtendrás el número exacto de casos, junto con la operación que lo produce.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-21
---

Casi todos los tropiezos en combinatoria vienen de escoger mal la fórmula, no de operar mal. Antes de teclear nada, responde a dos preguntas sobre tu problema: ¿cambia el resultado si altero el orden de lo elegido? ¿Puede salir el mismo elemento más de una vez?

### El mapa de las cinco opciones

- **Permutaciones**, P = n!: colocas todos los elementos en fila.
- **Variaciones**, V = n!/(n − k)!: tomas k de n, el orden cuenta y no se repite.
- **Variaciones con repetición**, VR = n^k: el orden cuenta y cada puesto admite cualquiera de los n.
- **Combinaciones**, C = n!/(k!·(n − k)!): formas un grupo, sin que importe quién va primero.
- **Combinaciones con repetición**, CR = (n + k − 1)!/(k!·(n − 1)!): formas un grupo en el que puedes coger varias unidades de lo mismo.

### Un sorteo, paso a paso

Quieres saber cuántos boletos distintos existen al marcar 6 números entre 49. El boleto es el mismo marques los números en el orden que los marques, y ninguno puede aparecer dos veces: son combinaciones sin repetición. La calculadora, con n = 49 y k = 6, devuelve 13.983.816. Debajo verás la cuenta escrita con factoriales, útil para copiarla en un ejercicio y justificar el resultado.

Cambia ahora de enunciado. En una clase de 10 alumnos hay que nombrar delegado, subdelegado y secretario. Los cargos son distintos, así que el orden pesa: variaciones de 10 elementos tomados de 3 en 3, un total de 720. Si solo se pidiera una comisión de tres sin cargos, habría que pasar a combinaciones.

Los dos casos extremos también tienen sentido. El factorial de 0 vale 1, porque hay una única manera de ordenar un conjunto vacío, y elegir 0 elementos de 7 da igualmente 1.

### Qué más muestra la página

Además del resultado, aparece una tabla con los cinco recuentos para los mismos valores, de modo que puedes comparar cuánto pesa cada hipótesis. También se indica cuántas cifras tiene el número.

### Hasta dónde llega

n y k deben ser enteros no negativos. En las opciones sin repetición, k no puede superar a n, y en las que permiten repetir hace falta que n sea al menos 1. Los valores enormes se rechazan, y los resultados muy largos se presentan en notación científica. La herramienta cuenta casos, pero no decide por ti si todos son igual de probables ni resuelve problemas con restricciones añadidas, como obligar a que dos personas se sienten juntas: ahí tendrás que dividir el problema en partes y sumar o multiplicar los recuentos.
