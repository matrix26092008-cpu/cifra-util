---
tema: calc-desintegracion-radiactiva
titulo: Cuánta muestra queda: la ley de desintegración paso a paso
h1: Calculadora de desintegración radiactiva a partir de la semivida
titulo_seo: Calculadora de desintegración radiactiva y semivida
descripcion: Calcula la cantidad que queda de una muestra radiactiva, el tiempo necesario para reducirla y la constante de desintegración a partir de su semivida.
entradilla: Con la cantidad inicial y la semivida puedes saber qué queda pasado un tiempo, o cuánto hay que esperar para llegar a una cantidad concreta.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Cada núcleo inestable se desintegra al azar, pero un conjunto enorme de ellos sigue una pauta muy regular: en cada intervalo igual a la semivida desaparece la mitad de lo que había. Es contenido de Física de Bachillerato.

### Las expresiones

- N = N0 · (1/2)^(t/T)
- λ = ln 2 / T

N0 es la cantidad de partida, T la semivida, t el tiempo transcurrido y λ la constante de desintegración. N puede ser número de núcleos, masa o actividad, siempre que N0 venga en lo mismo.

### Tres semividas seguidas

Parte de 800 unidades con una semivida de 8 y deja pasar un tiempo de 24. Han transcurrido 3 semividas: la muestra se ha partido por la mitad en tres ocasiones. Quedan **100,00**, el 12,50 % del inicio, y se han transformado 700,00.

### Preguntar por el tiempo

También puedes invertir el problema. Para que 640 unidades con semivida de 6 bajen a 40 hacen falta 24,00 unidades de tiempo, que son 4 semividas. Si el objetivo es pasar de 100 a 10 con semivida de 2, el resultado es 6,64: no sale un número entero de semividas y hay que recurrir al logaritmo.

En un ejemplo con una semivida de 5730 años, al cumplirse ese plazo, de 1000 unidades quedan 500,00.

### Detalles que evitan errores

- El tiempo y la semivida deben estar en la misma unidad. Mezclar días con años arruina el exponente.
- La constante λ puede ser un número muy pequeño; con semividas largas, dos decimales la muestran como 0,00 aunque no sea nula.
- Para tiempo cero queda todo: con 50 iniciales siguen siendo 50,00.

### Límites del modelo

La ley describe el promedio de muchos núcleos. Con muestras minúsculas las fluctuaciones son notables. Además, solo sigue al isótopo original: si el producto que aparece es también radiactivo, su evolución exige ecuaciones encadenadas que esta calculadora no resuelve. Tampoco informa sobre dosis ni sobre seguridad en la manipulación de fuentes.
