---
tema: calc-tiro-parabolico
titulo: Cómo se descompone el lanzamiento de un proyectil
h1: Calculadora de tiro parabólico: alcance, altura y tiempo de vuelo
titulo_seo: Tiro parabólico: calculadora de alcance y altura máxima
descripcion: Calcula el tiro parabólico con altura inicial: alcance, altura máxima y tiempo de vuelo a partir de la velocidad, el ángulo y la gravedad, sin rozamiento.
entradilla: Un proyectil hace dos cosas a la vez: avanza a ritmo constante y sube o cae acelerado. Separar ambos movimientos resuelve casi cualquier ejercicio.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
El principio de superposición permite estudiar la trayectoria en dos ejes independientes. En horizontal no actúa ninguna fuerza, de modo que la velocidad no varía. En vertical la gravedad resta velocidad hacia arriba segundo a segundo.

### Las ecuaciones

- Posición horizontal: x = v0·cos θ·t
- Posición vertical: y = h + v0·sin θ·t − ½·g·t²

Aquí v0 es la velocidad de salida, θ el ángulo respecto al suelo y h la altura desde la que se lanza. El vuelo termina cuando y se anula; el tiempo que cumple esa condición, llevado a la primera ecuación, da el alcance.

### Ejemplo con números redondos

Tomamos una velocidad de 50 m/s, un ángulo de 53,13 grados, salida desde el suelo y g = 10 m/s². Ese ángulo es cómodo porque reparte la velocidad en 30 m/s horizontales y 40 m/s verticales.

La subida dura 4 segundos, ya que la gravedad elimina 10 m/s en cada segundo. La bajada tarda lo mismo, así que el proyectil pasa 8 segundos en el aire. En ese punto más alto se encuentra a 80 metros. Como avanza 30 metros cada segundo, cae a 240 metros del punto de partida.

### Casos particulares que ayudan a entenderlo

Con ángulo cero hablamos de tiro horizontal. Desde 20 metros y a 20 m/s, el objeto tarda 2 segundos en llegar al suelo y recorre 40 metros.

Con un ángulo de 90 grados el lanzamiento es vertical: a 20 m/s sube 20 metros, vuelve al cabo de 4 segundos y el alcance es nulo.

También se admite un ángulo negativo, es decir, apuntando hacia abajo. A -30 grados desde 15 metros y con 20 m/s, el vuelo dura 1 segundo y el alcance es de 17,32 metros. La altura máxima coincide entonces con la inicial, porque el proyectil nunca sube.

### Qué deja fuera

El modelo ignora la resistencia del aire, el viento y el efecto de rotación. Para una piedra lanzada a poca velocidad la aproximación es razonable; para un balón golpeado con fuerza o una pluma, la distancia real será claramente distinta. Tampoco contempla suelos inclinados: el aterrizaje se calcula siempre en la cota cero. Puedes cambiar g para simular otra gravedad, pero mantén las unidades coherentes, con metros y segundos.
