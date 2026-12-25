---
tema: calc-tamano-muestra
titulo: Cuántas respuestas hacen falta antes de salir a preguntar
h1: Calculadora de tamaño de muestra para proporciones y medias
titulo_seo: Calculadora de tamaño de muestra: proporción o media
descripcion: Calcula cuántas personas o unidades necesitas para estimar una proporción o una media, fijando confianza y margen de error, con población finita opcional.
entradilla: Decide el margen de error que puedes tolerar y la confianza que quieres, y obtendrás el número mínimo de observaciones para tu estudio.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Antes de enviar un cuestionario o de revisar piezas en un almacén conviene saber hasta dónde hay que llegar. Quedarse corto deja un resultado demasiado impreciso; pasarse cuesta tiempo y dinero.

### Las dos fórmulas de partida

Cuando quieres conocer un porcentaje, el primer cálculo es n0 = z²·p(1−p)/e². Si lo que buscas es un promedio, se usa n0 = z²·σ²/e². En ambos casos, z depende del nivel de confianza (1,96 para el 95 %) y e es el margen de error. La p es la proporción que esperas encontrar; σ, la desviación típica que supones en la población.

Si sabes cuántos individuos hay en total (N), se corrige así: n = n0/(1 + (n0 − 1)/N). El valor final se redondea siempre hacia arriba.

### Ejemplo con una población de 1.000

Imagina un colectivo de 1.000 socios y una pregunta de sí o no. No tienes ninguna pista previa, así que pones p = 50 %, con un 95 % de confianza y un margen de 5 puntos.

- Sin corregir, n0 ronda 384,15, es decir, 385 personas.
- Al aplicar la población finita baja a 277,73.
- Redondeado, necesitas **278** respuestas.

La corrección ahorra más de cien encuestas. Con un grupo minúsculo el efecto es extremo: si fueran solo 10 personas, el resultado sería 10, o sea, todas.

### Cuando estimas una media

Con una desviación típica de 15, un margen de 2 unidades, un 99 % de confianza y 2.000 elementos, la muestra sin corrección sería de 374 y con ella queda en **315**. El valor de σ casi nunca se conoce de antemano: suele sacarse de un estudio anterior o de una prueba piloto, y si lo infravaloras la muestra se quedará pequeña.

### Lo que la cifra no cubre

- Las personas que no contestan: el número calculado son respuestas válidas, no invitaciones enviadas.
- El modo de elegir a los participantes. Una selección sesgada sigue siéndolo por grande que sea.
- Los análisis por subgrupos, que exigen su propio tamaño.
- Las proporciones muy próximas a los extremos o las muestras diminutas, donde la aproximación normal falla.

Si dudas entre dos márgenes, prueba ambos en la calculadora y compara el esfuerzo que supone cada uno antes de decidir.
