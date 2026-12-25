---
tema: calc-intervalo-confianza
titulo: Del dato de una muestra a un rango razonable
h1: Intervalo de confianza para una media o una proporción
titulo_seo: Intervalo de confianza: media y proporción, Wald o Wilson
descripcion: Obtén el margen de error y los extremos de un intervalo de confianza para una media con sigma conocida o para una proporción, por Wald o por Wilson.
entradilla: Una encuesta o una tanda de mediciones nunca dan el valor exacto de la población. El intervalo indica cuánto margen conviene dejar alrededor de lo observado.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Para una media cuya desviación típica poblacional σ se conoce, los extremos son x̄ ± z·σ/√n. El valor z depende del nivel elegido: 1,64 para el 90 %, 1,96 para el 95 % y 2,58 para el 99 %.

Para una proporción, el método de Wald usa p̂ ± z·√(p̂(1 − p̂)/n), y el de Wilson corrige el centro y la anchura para comportarse mejor con muestras pequeñas o proporciones extremas.

### Un caso con media
Con media muestral 50, σ = 10, 100 observaciones y confianza del 95 %, el margen es **1,96**. El intervalo va de 48,04 a 51,96.

Si la muestra fuera de 36 datos con media 100 y σ = 15, al 90 %, el margen subiría a 4,11: de 95,89 a 104,11. La raíz de n en el denominador explica que para estrechar el intervalo a la mitad haya que multiplicar por cuatro el tamaño de la muestra.

### Un caso con proporción
De 1000 personas, 540 responden que sí. Por Wald, al 95 %, el margen es 0,03 y el intervalo queda entre 0,51 y 0,57.

### Por qué existe Wilson
Imagina que en 10 pruebas no aparece ningún éxito. Wald devuelve un margen de 0,00, como si supiéramos con certeza que la proporción es cero, lo cual es absurdo. Wilson ofrece un intervalo entre 0,00 y 0,28, mucho más sensato. Con 50 éxitos de 100, en cambio, Wilson da aproximadamente de 0,40 a 0,60.

### Cómo leer el resultado
Un 95 % de confianza se refiere al procedimiento: si repitieras el muestreo muchas veces, cerca del 95 % de los intervalos así construidos contendrían el parámetro. No es la probabilidad de que este intervalo concreto acierte.

El cálculo presupone observaciones independientes obtenidas al azar. Una encuesta con voluntarios, con poca respuesta o mal diseñada puede tener un sesgo mucho mayor que el margen mostrado. Además, la versión para medias necesita σ conocida; si solo dispones de la desviación de tu muestra y esta es pequeña, corresponde usar la t de Student, que aquí no se calcula.
