---
tema: calc-cuerpo-negro
titulo: Qué color de luz y cuánta potencia emite un cuerpo caliente
h1: Radiación del cuerpo negro: ley de Wien y Stefan-Boltzmann
titulo_seo: Radiación de cuerpo negro: calculadora Wien y Stefan
descripcion: Calcula la longitud de onda del máximo, la exitancia y la potencia radiada por un cuerpo negro a partir de su temperatura, o halla la temperatura desde λ.
entradilla: Dos leyes, un mismo dato de partida: la temperatura absoluta. Con ella salen el pico de emisión y la potencia que sale de cada metro cuadrado.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Todo objeto emite radiación por el hecho de estar a cierta temperatura. El **cuerpo negro** es el emisor ideal de referencia, y dos expresiones lo describen de forma compacta.

### Las dos fórmulas

- **Ley de Wien:** λmax = b / T. La longitud de onda en la que la emisión es máxima es inversamente proporcional a la temperatura en kelvin.
- **Ley de Stefan-Boltzmann:** P/A = σT⁴. La potencia emitida por unidad de superficie, llamada exitancia, crece con la cuarta potencia de T.

Las constantes b y σ ya están incorporadas. Usted solo indica la temperatura y el área, y el resultado principal es la exitancia en vatios por metro cuadrado. Si elige el otro modo, introduce la longitud de onda del pico en nanómetros y la herramienta despeja la temperatura.

### Un caso resuelto a 5800 K

Tomemos una superficie de 2 m² a 5800,00 K. El máximo de emisión cae en 499,62 nm. La exitancia alcanza 64.168.769,43 W/m² y, multiplicada por el área, da una potencia total de 128.337.538,87 W.

### El contraste con la temperatura ambiente

A 300,00 K el panorama cambia por completo: el pico se desplaza hasta 9659,24 nm y cada metro cuadrado emite solo 459,30 W/m². Con 1,7 m² de superficie, la potencia es de 780,81 W. Enfriar un cuerpo no solo reduce mucho la energía radiada, también alarga la longitud de onda dominante.

### Calcular al revés

Si conoce dónde está el pico, puede estimar la temperatura. Un máximo en 1000,00 nm corresponde a 2897,77 K, con una exitancia de 3.998.237,21 W/m². Un máximo en 10.000,00 nm indica 289,78 K y apenas 399,82 W/m².

### Hasta dónde llega el cálculo

- Supone un emisor perfecto. No pide la emisividad de un material real, así que para una superficie cualquiera la cifra es una referencia ideal y no una medida.
- La potencia es la que el cuerpo emite; no resta la que recibe de su entorno.
- Toda el área se considera a una misma temperatura. Si hay zonas calientes y frías, conviene calcularlas por separado.
- La temperatura debe estar en kelvin, no en grados Celsius. Confundir las escalas altera muchísimo el resultado, porque T aparece elevada a la cuarta.
- El pico de Wien es un solo punto del espectro. El cuerpo emite además en muchas otras longitudes de onda, y esta calculadora no dibuja cómo se reparte la energía entre ellas.
