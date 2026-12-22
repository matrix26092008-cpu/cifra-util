---
tema: calc-distribucion-binomial
titulo: Cuántos aciertos esperar al repetir la misma prueba
h1: Calculadora de distribución binomial: exacta y acumulada
titulo_seo: Calculadora de distribución binomial y probabilidades
descripcion: Calculadora de distribución binomial: indica ensayos, probabilidad de éxito y número de aciertos y obtén P(X = k), las acumuladas, la media y la desviación.
entradilla: Indica cuántas veces se repite el experimento, la probabilidad de acertar en cada intento y los aciertos que te interesan. El resto de la tabla sale solo.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-22
---

Un examen tipo test contestado al azar, una tanda de piezas que pueden salir defectuosas, varios penaltis seguidos: en todos se repite un intento con dos finales posibles y se cuenta cuántas veces ocurre el que te interesa. Ese recuento sigue una **distribución binomial** siempre que los intentos sean independientes y la probabilidad no cambie de uno a otro.

### Las piezas de la fórmula

La probabilidad de obtener exactamente k éxitos en n ensayos es P(X = k) = C(n, k)·p^k·(1 − p)^(n − k). Cada factor responde a una pregunta distinta:

- **C(n, k)** cuenta de cuántas maneras se pueden repartir los aciertos entre los intentos.
- **p^k** es la probabilidad de que acierten los que tienen que acertar.
- **(1 − p)^(n − k)** exige que fallen todos los demás.

La media es n·p y la varianza n·p·(1 − p). La raíz de esta última es la desviación típica.

### Ejemplo: cuatro preguntas respondidas a ciegas

Imagina cuatro preguntas con cuatro opciones y una sola correcta. Tienes n = 4 y p = 0,25. La probabilidad de acertar justo una es de unos 0,42. La de acertar como mucho una sube a 0,74, porque suma el caso de no dar ninguna. La de acertar al menos una es 0,68. De media se acierta 1,00 pregunta.

Fíjate en que «como mucho» y «al menos» no suman la unidad: las dos incluyen el valor k. Si buscas «más de k», resta a la unidad el resultado de «como mucho».

### Casos extremos para comprobar que la entiendes

Con p = 0 no hay éxito posible: con n = 5 y k = 0, la probabilidad es 1,00 y tanto la media como la varianza valen 0,00. Con p = 1 ocurre lo contrario: pedir exactamente 3 éxitos en 5 ensayos da 0,00, mientras que «al menos 3» da 1,00.

### Qué no hace

El número de ensayos debe ser entero, y los aciertos no pueden superarlo. La probabilidad se escribe en tanto por uno, no en porcentaje. Tampoco sirve si extraes sin reposición de un grupo pequeño, porque cada extracción altera la siguiente; ahí corresponde la distribución hipergeométrica. Y si los intentos se contagian entre sí, como una racha de cansancio en un deportista, el modelo se queda corto.

El gráfico de barras marca el valor que has elegido entre los demás posibles, así que de un vistazo se ve si es un resultado corriente o uno de la cola.
