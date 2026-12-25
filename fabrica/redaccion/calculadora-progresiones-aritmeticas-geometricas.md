---
tema: calc-progresiones
titulo: Sumar de diferencia en diferencia o multiplicar por la razón
h1: Progresiones aritméticas y geométricas: término y suma
titulo_seo: Progresiones aritméticas y geométricas: término y suma
descripcion: Calcula el término n-ésimo y la suma de los primeros términos de una progresión aritmética o geométrica, con razones negativas, decimales o igual a uno.
entradilla: Indica el primer término, la diferencia o la razón y cuántos términos quieres. La herramienta devuelve el último de ellos y la suma de todos.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Lo primero es saber qué tipo de sucesión tienes. Resta cada término del siguiente: si el resultado no cambia, es aritmética. Si lo que se mantiene es el cociente, es geométrica.

### Aritmética
El término general es a_n = a1 + (n−1)·d y la suma S_n = n·(a1 + a_n)/2. Con a1 = 3, diferencia 5 y 10 términos, el décimo es **48,00** y la suma de todos, 255,00. La fórmula de la suma equivale a tomar el promedio del primero y el último y repetirlo tantas veces como términos haya.

Una diferencia negativa hace bajar la sucesión. Empezando en 100 con d = -7, el término 20 es -33,00 y la suma 670,00: los valores bajo cero restan del total. Y con los enteros del 1 al 100 se obtiene el célebre 5050.

### Geométrica
Aquí a_n = a1·r^(n−1) y S_n = a1·(r^n − 1)/(r − 1). Partiendo de 2 con razón 3, el sexto término es 486,00 y la suma, 728,00.

Con razón menor que uno la sucesión se encoge: desde 800, multiplicando por 0,5, el quinto término es 50,00 y los cinco suman 1550,00.

Si la razón es negativa, los signos alternan. Para a1 = 1, r = -2 y 5 términos, el último es 16 y la suma solo 11, porque los términos pares van restando.

### Dos casos que confunden
Cuando r = 1 la fórmula general dividiría entre cero; todos los términos son iguales y la suma es n·a1. Así, 12 términos de valor 5 suman 60. Con un único término, la suma coincide con él, sea cual sea la diferencia.

### Qué no hace
La herramienta suma un número finito de términos. No calcula la suma de infinitos, que en las geométricas solo existe cuando la razón tiene valor absoluto menor que 1 y vale a1/(1 − r). Tampoco averigua la diferencia o n a partir de otros datos: para eso despeja en la fórmula del término general. Con razones grandes y muchos términos las cifras crecen tan deprisa que el redondeo puede afectar a las últimas posiciones.
