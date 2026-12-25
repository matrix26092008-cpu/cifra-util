---
tema: calc-conversor-velocidad-angular
titulo: Revoluciones, radianes y grados: el mismo giro en cuatro escalas
h1: Conversor de rpm a rad/s, grados por segundo y hercios
titulo_seo: Conversor de rpm a rad/s, grados por segundo y hercios
descripcion: Pasa de rpm a rad/s, grados por segundo o revoluciones por segundo. Con la fórmula de cada escala, ejemplos resueltos y el significado del signo negativo.
entradilla: Escribe una velocidad de giro, indica en qué unidad está y a cuál la quieres. Útil para enunciados de física y fichas de motores.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

En un taller se habla de revoluciones por minuto; en clase de cinemática, de radianes por segundo. Para aplicar fórmulas como v = ω·r necesitas la segunda, y ahí es donde suele colarse el error.

### Todo gira en torno a las vueltas por segundo

La herramienta halla primero cuántas vueltas completas se dan cada segundo, que es la frecuencia en hercios. A partir de ese número:

- se multiplica por 60 para tener rpm;
- se multiplica por 2π para tener rad/s;
- se multiplica por 360 para tener grados por segundo.

Por tanto, para ir de rpm a rad/s en un solo paso basta multiplicar por 2π y dividir entre 60.

### Del cuadro del motor al ejercicio

Un eje que marca 3000 rpm da 50,00 vueltas por segundo. Su velocidad angular es **314,16 rad/s**, o 18.000,00 grados por segundo. Con 60 rpm, la cifra es mucho más fácil de visualizar: una vuelta por segundo, 6,28 rad/s.

### El camino de vuelta

Si el enunciado te da 1 rad/s, son 9,55 rpm, 57,30 grados cada segundo y 0,16 Hz. Si un giroscopio registra 90 grados por segundo, está completando un cuarto de vuelta en ese tiempo: 0,25 Hz, 15,00 rpm y 1,57 rad/s.

### Qué significa un resultado negativo

El signo se conserva al convertir. Una entrada de -45 rpm equivale a -270,00 grados por segundo, -4,71 rad/s y -0,75 Hz. Lo habitual en matemáticas es tomar como positivo el sentido antihorario, pero cada problema puede fijar el suyo: comprueba cuál usa el tuyo antes de interpretar el signo.

### Alcance del cálculo

Se convierte una sola velocidad, instantánea o media, según lo que introduzcas. No se obtiene la aceleración angular, ni el par, ni la potencia del motor. Tampoco la velocidad lineal de un punto, porque para eso hace falta el radio: multiplícalo tú por el valor en rad/s y obtendrás metros por segundo si el radio está en metros.

Los decimales se redondean a dos en pantalla. Si encadenas varias operaciones, deja π indicado hasta el final; redondear cada paso intermedio acumula pequeñas diferencias respecto al valor exacto, que pueden hacer que tu solución no coincida con la del libro.
