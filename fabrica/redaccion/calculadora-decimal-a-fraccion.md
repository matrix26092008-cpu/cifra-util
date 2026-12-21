---
tema: calc-decimal-fraccion
titulo: Cómo pasar un decimal a fracción, también si es periódico
h1: Decimal a fracción: exactos, periódicos y camino inverso
titulo_seo: Pasar de decimal a fracción irreducible, también periódico
descripcion: Convierte decimales exactos o periódicos en fracción irreducible y fracciones en decimal, con su número mixto y el periodo. Incluye ejemplos resueltos.
entradilla: Escribe un decimal y obtén la fracción simplificada, o introduce numerador y denominador para ver qué decimal sale de la división.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

En la ESO se pide moverse con soltura entre las distintas formas de escribir un mismo número, y ese es justo el trabajo de esta herramienta. Tiene dos sentidos: de decimal a fracción y de fracción a decimal.

### Si el decimal termina

La regla es directa: el numerador es el número sin la coma y el denominador es un 1 seguido de tantos ceros como cifras decimales haya. Después se divide todo entre el máximo común divisor. Con 0,71 sale **71/100**, y como el mcd es 1, no hay nada que simplificar.

A veces la simplificación es mucho mayor. En el caso que da **3/8**, numerador y denominador se han dividido entre 125 para llegar a la forma irreducible.

### Si el decimal es periódico

Las cifras que se repiten se escriben entre paréntesis, como en 0,(3). El procedimiento resta dos enteros: el que forman todas las cifras hasta el final del primer periodo y el que forman las cifras anteriores al periodo. El resultado se divide entre tantos nueves como cifras tenga el periodo, seguidos de tantos ceros como decimales haya antes de él.

Para 0,(3) eso da 3 partido por 9, que se reduce con mcd 3 a **1/3**. La cifra que muestra la pantalla, 0,33, es solo un redondeo de la fracción.

El caso más curioso es 0,(9): la fracción resultante es 1/1, es decir, **exactamente 1**. No se trata de un error ni de una aproximación.

### De fracción a decimal

Aquí se hace la división larga y se vigilan los restos. Cuando un resto vuelve a aparecer, las cifras empiezan a repetirse.

- 1/7 produce un periodo de 6 cifras, que arranca justo después de la coma.
- 1/6 es 0,1(6): primero una cifra fija y luego el 6 sin fin.
- 22/7 tiene parte entera 3 y resto 1, así que como número mixto es 3 y 1/7.
- -5/20 se reduce a -1/4, o sea, -0,25.

### Un ejemplo con parte entera

Hay decimales periódicos con un entero delante que terminan en fracciones como **137/110**, obtenida tras dividir entre 9. Su número mixto es 1 y 27/110, y redondeado queda en 1,25.

### Qué conviene tener presente

El denominador no puede ser cero, porque esa división carece de sentido. El resultado destacado va con dos decimales, de modo que para trabajar sin pérdida conviene quedarse con la fracción. Si tu número es irracional, como la raíz cuadrada de 2, cualquier cifra que escribas será una versión recortada y la fracción corresponderá a esa versión, no al número original.
