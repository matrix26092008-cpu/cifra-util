---
tema: calc-indice-calor-us
titulo: Heat index: what hot, humid air really feels like
h1: Heat Index Calculator: The Feels-Like Temperature in Heat
titulo_seo: Heat Index Calculator: Feels-Like Temperature in Heat
descripcion: Calculate the heat index from air temperature in °F and relative humidity, using the Rothfusz regression and the National Weather Service adjustments.
entradilla: Enter the air temperature in degrees Fahrenheit and the relative humidity, and see how hot it feels once humidity is taken into account.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

A 90-degree afternoon in a dry climate and a 90-degree afternoon on the Gulf Coast do not feel alike. Sweat cools you only when it evaporates, and humid air slows that process. The heat index turns the combination of temperature and humidity into a single feels-like number.

### What to enter

Type the air temperature in °F and the relative humidity as a percentage. The calculator applies the formula used by the National Weather Service and returns the heat index in °F, plus an indicator, «aplica_tabla», that says whether your inputs fall in the region the reference table covers.

### How the number is built

The core is the Rothfusz regression, a polynomial in temperature and humidity. The NWS adds two adjustments: one for very dry air and one for very humid air between 80 and 87 °F. When the result would come out below 80 °F, a simpler formula based on Steadman's work takes over. The agency's own check: 96 °F at 65 % humidity gives 121 °F.

### Worked example

At **96 °F and 65 %**, the tool reports a heat index of **121.03 °F**. At 90 °F and 70 % humidity it rises to 105.92 °F, so the air feels about 16 degrees hotter than the thermometer says.

### Comparing other conditions

- 85 °F and 90 %: 101.78 °F.
- 110 °F and 50 %: 151.96 °F.
- 80 °F and 40 %: 79.58 °F, almost no humidity effect.
- 100 °F and 10 %: 94.12 °F, which is lower than the air temperature because dry air lets sweat evaporate quickly.
- 68 °F and 50 %: 66.85 °F, computed with the simple formula.

### Where the model stops being reliable

The formula assumes a healthy adult in shade with light wind. Direct sun, hard exertion or heavy clothing can make the heat feel stronger. Outside the range where the regression was fitted, the output stops describing real conditions: 122 °F with 100 % humidity returns 403.08 °F, which should be read as out of range, not as a forecast.

When «aplica_tabla» shows 0, treat the number with extra caution.

Use the calculator to plan outdoor work, sports or a walk, and to know when to slow down and drink more water. For alerts and advisories, follow your local National Weather Service office.
