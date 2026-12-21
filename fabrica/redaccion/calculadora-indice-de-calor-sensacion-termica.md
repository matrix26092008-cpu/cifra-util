---
tema: calc-indice-calor
titulo: Índice de calor: por qué 35 grados parecen más con humedad
h1: Índice de calor: sensación térmica por calor y humedad
titulo_seo: Índice de calor: calculadora de sensación térmica por calor
descripcion: Calcula el índice de calor a partir de la temperatura del aire y la humedad relativa, con la regresión de Rothfusz y los ajustes del NWS de EE. UU.
entradilla: Indica la temperatura en °C y la humedad relativa y comprueba cuánto calor se siente de verdad, con el resultado también en grados Fahrenheit.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

El sudor enfría el cuerpo cuando se evapora, y lo hace peor cuando el aire ya va cargado de vapor. Por eso una tarde húmeda se siente más sofocante que una seca con la misma temperatura. El índice de calor pone un número a esa diferencia: la temperatura que «parece» que hace.

### Datos de entrada

Hacen falta la temperatura del aire en grados Celsius y la humedad relativa en porcentaje. La calculadora pasa a Fahrenheit (°F = 1,8·°C + 32), aplica la ecuación del Servicio Meteorológico Nacional de EE. UU. y te devuelve la sensación en °C junto con el valor en °F.

### La fórmula y sus ajustes

La base es la regresión de Rothfusz, un polinomio que combina la temperatura y la humedad. El NWS añade dos correcciones: una para humedades muy bajas y otra para humedades muy altas a temperaturas entre 80 y 87 °F. Si el resultado de la fórmula queda por debajo de 80 °F, se sustituye por una expresión simple. Un caso de comprobación clásico: 96 °F y 65 % dan 121 °F.

### Ejemplo con una tarde de verano

Con **35 °C y 50 %**, el índice es de **40,68 °C**, es decir, 105,22 °F. Casi seis grados más que el termómetro. Con 29 °C y una humedad del 90 % se llega a 37,23 °C, y con 30 °C y 70 % a 35,04 °C.

### Otros puntos de comparación

- 27 °C con un 40 % de humedad dan 26,86 °C: casi no hay diferencia.
- 38 °C con solo un 10 % quedan en 34,73 °C, por debajo de lo que marca el aire.
- 20 °C y 50 % dan 19,36 °C; con temperaturas suaves la fórmula simple domina.
- 43 °C y 60 % se disparan hasta 75,78 °C.

### Cuándo mirar con cautela

El resultado tiene en cuenta una persona sana, a la sombra y con viento flojo. Al sol directo, con esfuerzo físico o con ropa gruesa, la sensación real puede ser mayor. La fórmula se ajustó con datos de un rango concreto, y fuera de él los valores dejan de ser representativos: el caso de 50 °C y 100 % aparece como 206,15 °C, y debe leerse como un valor fuera de rango, no como una predicción.

El resultado incluye un indicador, «aplica tabla», que informa de si la combinación cae en la zona de la tabla de referencia; si no es así, trata el número con más cautela.

Úsala para planificar actividad al aire libre, hidratarte con antelación y reconocer los días en que conviene reducir el ritmo. No sustituye a los avisos oficiales de calor de tu zona.
