---
tema: calc-punto-rocio-humedad
titulo: Qué temperatura necesita el aire para empezar a condensar
h1: Punto de rocío y humedad relativa: calcula uno a partir del otro
titulo_seo: Punto de rocío y humedad relativa: calculadora online
descripcion: Obtén el punto de rocío con la temperatura y la humedad relativa, o la humedad a partir del punto de rocío, con la fórmula de Magnus-Tetens.
entradilla: Indica la temperatura del aire y la humedad relativa, o bien el punto de rocío, y la calculadora te devuelve el dato que falta junto con la presión de vapor.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

La humedad relativa dice cuánto vapor tiene el aire respecto al máximo que podría contener, pero no explica por sí sola cuándo se empaña un cristal o se moja una pared fría. Para eso sirve el punto de rocío: la temperatura a la que ese aire, enfriándose, empieza a condensar. Aquí puedes calcularlo en un sentido o en el contrario.

### Dos modos de uso

- Introduces **temperatura y humedad relativa** y obtienes el punto de rocío.
- Introduces **temperatura y punto de rocío** y obtienes la humedad relativa.

En ambos casos aparece también la presión de vapor en hectopascales.

### Qué fórmula se aplica

La presión de vapor de saturación se estima con es(T) = 6,11 · 10^(7,5·T / (237,3 + T)), con T en grados Celsius. La humedad relativa es el cociente entre la presión de vapor real y la de saturación, multiplicado por 100. Para el sentido inverso se despeja la temperatura con logaritmos. Si trabajas en °F, resta 32 y divide entre 1,8 antes de empezar.

### Un ejemplo completo

Con 20 °C y una humedad del 50 %, la presión de vapor es de 11,69 hPa y el punto de rocío cae en **9,27 °C**. Es decir, una superficie por debajo de esa temperatura acabará cubierta de gotas. En sentido inverso, con 20 °C y un punto de rocío de 10 °C, la humedad relativa resulta del 52,52 %.

### Otras situaciones para probar

- 25 °C con humedad del 100 % dan un punto de rocío de 25 °C: el aire ya está saturado.
- 30 °C y 60 % dejan el punto de rocío en 21,38 °C.
- Con -10 °C y 80 %, el punto de rocío baja a -12,78 °C.
- 40 °C con solo un 1 % de humedad lo llevan a -25,88 °C, un caso extremo de aire muy seco.
- 30 °C con punto de rocío de 20 °C equivalen a una humedad del 55,11 %.

### Límites a tener presentes

La fórmula de Magnus-Tetens es una aproximación pensada para temperaturas habituales de la atmósfera; no está concebida para procesos industriales ni para presiones distintas de la normal. El dato depende de la precisión del termómetro y del higrómetro que uses, de modo que un error de unas décimas en la entrada se traslada al resultado.

Tómalo como una guía para entender el ambiente de una habitación, un invernadero o una salida al monte, no como un diagnóstico técnico de humedades en una vivienda.
