---
tema: calc-indice-calor-gb
titulo: Heat index: how hot it feels with humidity, in °C
h1: Heat Index Calculator: Feels-Like Temperature in Hot Weather
titulo_seo: Heat Index Calculator: Feels-Like Temperature in °C
descripcion: Work out the heat index from air temperature in degrees Celsius and relative humidity, using the Rothfusz regression and NWS adjustments for hot weather.
entradilla: Enter the temperature in °C and the relative humidity, and see how warm it feels, with the result also given in degrees Fahrenheit.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

During a British heatwave, the number on the thermometer is only part of the story. When the air is muggy, sweat evaporates slowly and your body cannot shed heat easily, so the same temperature feels more oppressive. The heat index expresses that effect as one figure you can compare with the reading outside.

### The inputs

You need the air temperature in degrees Celsius and the relative humidity in per cent. The calculator converts to Fahrenheit, applies the equation published by the US National Weather Service and gives the answer in °C along with the Fahrenheit value.

### How it works

The base is the Rothfusz regression, a polynomial combining temperature and humidity. The NWS adds a correction for very dry air and another for very humid air between 80 and 87 °F. If the outcome falls below 80 °F, a simpler formula by Steadman is used. A well-known check: 96 °F at 65 % comes out at 121 °F.

### Example: a sticky afternoon

At **35 °C and 50 % humidity** the heat index is **40.68 °C**, which is 105.22 °F, nearly six degrees above the air temperature. At 29 °C with 90 % humidity it reaches 37.23 °C, and 30 °C with 70 % gives 35.04 °C.

### Other readings to compare

- 27 °C and 40 %: 26.86 °C, barely any difference.
- 38 °C and 10 %: 34.73 °C, cooler than the air because the dryness helps sweat evaporate.
- 20 °C and 50 %: 19.36 °C, using the simple formula.
- 43 °C and 60 %: 75.78 °C.

### Reading the results sensibly

The model describes a healthy adult in the shade with a light breeze. Strong sun, exercise or heavy clothing could make it feel hotter. In extreme cases the regression leaves its valid range: 50 °C with 100 % humidity gives 206.15 °C, which is a figure outside the scale rather than a prediction.

The flag «aplica_tabla» tells you whether the inputs sit inside the reference table; where it shows 0, be wary of the number.

Use it for planning a hike, an allotment session or a match on a hot day, and for knowing when to find shade. Official heat-health alerts take priority over any calculator.
