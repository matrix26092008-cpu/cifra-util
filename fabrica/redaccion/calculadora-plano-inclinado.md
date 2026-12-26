---
tema: calc-plano-inclinado-rozamiento
titulo: ¿Desliza o se queda quieto? El bloque sobre la rampa
h1: Plano inclinado con rozamiento: fuerzas y aceleración
titulo_seo: Plano inclinado con rozamiento: calculadora de fuerzas
descripcion: Calcula las componentes del peso, la normal, la fuerza de rozamiento y la aceleración de un bloque en un plano inclinado, con su tiempo y velocidad.
entradilla: Indica masa, ángulo y coeficientes de rozamiento para saber si el cuerpo arranca y, si lo hace, con qué aceleración baja.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Lo primero que hay que decidir en un problema de rampas no es la aceleración, sino si hay movimiento. El cuerpo se suelta en reposo y solo empieza a bajar cuando la tangente del ángulo supera el coeficiente estático μs. Si no lo supera, el rozamiento iguala a la componente del peso paralela al plano y todo queda como estaba.

### Las tres relaciones que se aplican

El peso se descompone en dos direcciones:

- **Px = m·g·sen θ**, que tira del bloque rampa abajo.
- **N = m·g·cos θ**, la reacción perpendicular a la superficie.

Cuando hay deslizamiento actúa el coeficiente cinético μk, y la aceleración vale a = g·(sen θ − μk·cos θ). La masa desaparece de esta última expresión: cambia las fuerzas, pero no el ritmo al que aumenta la velocidad.

### Ejemplo resuelto

Un bloque de 10 kg descansa sobre un plano de 30 grados, con μs = 0,5, μk = 0,2 y g = 10 m/s². La componente paralela es de 50 N y la normal de 86,60 N. Como la pendiente basta para vencer el agarre estático, el bloque se mueve: el rozamiento cinético es de 17,32 N y la aceleración de 3,27 m/s². Para recorrer 2 m tarda 1,11 s y llega al final a 3,62 m/s.

Ahora sube μs a 0,8, deja μk en 0,6 y no toques lo demás. El máximo que puede aportar el rozamiento estático es de 69,28 N, por encima de los 50 N que empujan. El bloque no se mueve, la aceleración es 0 y el rozamiento real vale 50 N, no el máximo. Confundir esas dos cantidades es un tropiezo habitual al resolverlo a mano.

### Dos casos para comprobar

Sin ningún rozamiento, con 30 grados y 10 m de recorrido, la aceleración es de 5 m/s², el descenso dura 2 s y la velocidad final es de 10 m/s. En horizontal, con 0 grados, la normal coincide con el peso, 100 N, y no aparece ninguna fuerza de rozamiento porque nada intenta desplazar el cuerpo.

### Hasta dónde llega el modelo

Se trata el objeto como un punto que desliza, sin rodar ni volcar, con coeficientes constantes y sin resistencia del aire. Tampoco hay fuerzas añadidas, como una cuerda o un empujón, ni velocidad inicial: para un bloque lanzado hacia arriba hacen falta otras ecuaciones. Comprueba además que el ángulo está en grados y la masa en kilogramos, y que has elegido el mismo valor de g que usa tu enunciado.
