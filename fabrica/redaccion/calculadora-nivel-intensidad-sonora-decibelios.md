---
tema: calc-nivel-sonoro
titulo: Qué mide el decibelio y cómo se pasa de W/m² a dB
h1: Calculadora de decibelios a partir de la intensidad sonora
titulo_seo: Calculadora de decibelios: nivel de intensidad sonora
descripcion: Convierte una intensidad en W/m² a nivel sonoro en dB, o al revés, con la fórmula logarítmica de Física y ejemplos resueltos para entender la escala decibélica.
entradilla: El oído abarca un intervalo de intensidades tan enorme que expresarlo en W/m² resulta incómodo. La escala en decibelios lo comprime con un logaritmo.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

La calculadora trabaja en los dos sentidos: introduces la intensidad de una onda sonora y obtienes su nivel en dB, o escribes un nivel y recuperas la intensidad que lo produce.

### La expresión que hay detrás

El nivel se define como **L = 10·log10(I/I0)**, donde I es la intensidad que quieres evaluar e I0 es la de referencia, 10⁻¹² W/m². El cociente I/I0 no tiene unidades: indica cuántas veces supera tu sonido a ese punto de partida. Para el camino inverso se despeja I = I0·10^(L/10).

### Un ejemplo paso a paso

Supón una intensidad de 10⁻⁵ W/m². Al dividirla entre la referencia sale 10.000.000. El logaritmo decimal de ese cociente es 7 y, multiplicado por 10, da **70 dB**.

Si esa misma intensidad se hace diez veces mayor, el nivel no se multiplica por diez: pasa de 70 a 80 dB. Esa es la idea que más cuesta al principio y la que más se pregunta en los ejercicios. Cada factor 10 en la energía que atraviesa un metro cuadrado añade 10 unidades a la escala.

Con el doble ocurre algo parecido. Una intensidad de 2·10⁻⁶ W/m² corresponde a 63,01 dB, y al duplicarla se llega a 66,02 dB. Dos fuentes iguales sonando a la vez no doblan los decibelios: suman unos 3,01.

### Los extremos de la escala

- Una intensidad igual a la de referencia da un cociente de 1 y, por tanto, 0 dB. Cero decibelios no significa ausencia de vibración.
- Con 1 W/m² se alcanzan 120 dB.
- Un nivel de 130 dB equivale a 10 W/m².

### Qué no hace esta herramienta

Al buscar la intensidad de sonidos moderados, el resultado es un número diminuto. Para 50 dB el cociente respecto a I0 es 100.000, pero la intensidad en W/m² redondeada a dos decimales aparece como 0,00. No es un fallo de la fórmula, sino del redondeo.

Tampoco calcula cómo se atenúa el sonido con la distancia ni tiene en cuenta ecos o paredes. El valor de I que introduces es el que hay en el punto de escucha. Y no aplica ponderaciones por frecuencia: un sonómetro puede ofrecer lecturas ajustadas a la sensibilidad del oído, que aquí no se reproducen. Para comparar fuentes, suma siempre las intensidades y convierte después, nunca sumes directamente los niveles.
