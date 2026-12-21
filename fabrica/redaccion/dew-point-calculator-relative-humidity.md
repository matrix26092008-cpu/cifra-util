---
tema: calc-punto-rocio-humedad-us
titulo: Dew point and relative humidity, one from the other
h1: Dew Point Calculator: Find It from Temperature and Humidity
titulo_seo: Dew Point Calculator from Temperature and Humidity
descripcion: Find the dew point from air temperature in °F and relative humidity, or get the relative humidity from a dew point, using the Magnus-Tetens formula.
entradilla: Enter the air temperature in degrees Fahrenheit plus either relative humidity or dew point, and the calculator returns the missing value.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Relative humidity is the number you see on most weather apps, yet it changes with the temperature even when the amount of moisture in the air stays the same. The dew point is steadier and more useful: it is the temperature at which air, cooling down, becomes saturated and starts forming dew, fog or condensation on a cold glass.

### Two ways to use it

- Enter **air temperature and relative humidity** to get the dew point.
- Enter **air temperature and dew point** to get the relative humidity.

The result also shows the vapor pressure in hectopascals and the dew point in both Fahrenheit and Celsius.

### The formula behind it

Saturation vapor pressure is es(T) = 6.11 hPa multiplied by 10 raised to an exponent that depends on the Celsius temperature. Relative humidity is the actual vapor pressure divided by the saturation value, times 100. The dew point comes from rearranging that relation with logarithms. Because you type °F, the tool converts to Celsius first by subtracting 32 and dividing by the standard factor.

### Example: a mild spring day

At **68 °F and 50 % humidity**, the vapor pressure is 11.69 hPa and the dew point is **48.68 °F**, which is 9.27 °C. Any surface cooler than that will collect moisture. Run it backward: 77 °F with a dew point of 59 °F means a relative humidity of 53.84 %.

### More cases

- 95 °F and 40 %: dew point 66.87 °F, with vapor pressure of 22.5 hPa.
- 86 °F and 70 %: dew point 75.06 °F.
- 32 °F and 100 %: dew point 32 °F, since the air is saturated.
- 14 °F and 80 %: dew point 9 °F, or -12.78 °C.
- 104 °F with a dew point of 50 °F: relative humidity of 16.65 %.
- 50 °F with a dew point of 50 °F: 100 %.

### Limits of the estimate

Magnus-Tetens is an approximation designed for ordinary atmospheric temperatures. It isn't meant for industrial processes or for pressures far from normal. Your answer is also only as good as your thermometer and hygrometer, since a small measurement error carries straight through.

As a rule of thumb, the closer the dew point sits to the air temperature, the more likely you are to see fog or condensation. Treat the number as a guide to how a room, greenhouse or outdoor day will feel, not as a moisture survey of a building.
