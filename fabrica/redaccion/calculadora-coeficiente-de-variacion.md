---
tema: calc-coeficiente-variacion
titulo: ¿Qué conjunto de datos está más disperso en términos relativos?
h1: Calculadora del coeficiente de variación de dos series
titulo_seo: Coeficiente de variación: calculadora para dos conjuntos
descripcion: Compara la dispersión de dos grupos de datos con su media, desviación típica y coeficiente de variación, eligiendo fórmula poblacional o muestral.
entradilla: La desviación típica sola engaña cuando las medias son muy distintas. Aquí la divides por la media y obtienes un porcentaje comparable.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Imagina dos grupos de notas, medidas o importes con niveles muy diferentes. Para saber cuál es más irregular no basta mirar cuánto se separan los datos: hay que verlo en proporción a su promedio. Eso hace el coeficiente de variación, CV = desviación típica / media · 100.

### Ejemplo con dos series

El primer conjunto es 2, 4, 4, 4, 5, 5, 7, 9. Su media es 5,00 y su desviación poblacional 2,00, así que el CV es **40,00 %**.

El segundo es 48, 49, 50, 51, 52, con media 50,00 y desviación 1,41. Su CV se queda en 2,83 %. La conclusión es clara: el primero está mucho más disperso respecto a su centro.

### ¿Dividir entre n o entre n − 1?

Elige la versión poblacional si tienes todos los elementos que te interesan, y la muestral si son una parte con la que quieres estimar el total. Con los mismos datos, la muestral eleva las desviaciones a 2,14 y 1,58, y los coeficientes a 42,76 % y 3,16 %. Conviene decir en el trabajo cuál has usado, y emplear la misma en los dos grupos.

### Dos casos que aclaran la idea

- Las series 10, 20, 30 y 100, 200, 300 comparten un CV de 40,82 %: al multiplicar todo por una constante positiva, la dispersión relativa no varía.
- Las series 1, 3 y 101, 103 tienen idéntica desviación, 1,00, pero sus coeficientes son 50,00 % y 0,98 %.

### Límites que debes vigilar

Con una media igual a cero el cociente no existe, y con medias cercanas a cero se dispara sin decir nada útil. Tampoco es buena idea usarlo en escalas donde el cero es arbitrario, porque al cambiar de escala cambiaría el resultado. En el extremo contrario, una serie constante como 7, 7, 7 tiene CV 0,00.

Por último, dos conjuntos con el mismo coeficiente pueden tener formas muy distintas. Si hay un valor muy alejado del resto, influirá tanto en la media como en la desviación, así que revisa los datos antes de sacar conclusiones.
