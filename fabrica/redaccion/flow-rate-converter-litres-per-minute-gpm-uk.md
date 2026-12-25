---
tema: calc-conversor-caudal-en-gb
titulo: Litres a minute, imperial gallons and the US trap
h1: Litres per Minute to GPM Converter (UK and US Gallons)
titulo_seo: Litres per Minute to GPM Converter with UK and US Gallons
descripcion: Switch a flow rate between litres per minute, imperial or US gpm, cfm, m³/h and L/s. Includes the formula, a worked conversion and what it leaves out.
entradilla: A shower pump quoted in litres, an imported pump in gallons and an extractor fan in cubic metres an hour can all be compared here.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

British paperwork mostly uses litres, yet gallons per minute still turn up on older plant and on kit sourced from America. The awkward part is that "gpm" alone does not tell you which gallon is meant.

### Two gallons, two answers

An imperial gallon per minute is 4.55 L/min, or 0.08 L/s. A US gallon per minute is only 3.79 L/min. Put another way, 1 imperial gpm is equal to 1.20 US gpm. If a catalogue printed in the United States lists gallons, treat them as US gallons unless it says otherwise.

### How the sum is done

Your figure is multiplied by the size of its own unit, measured in cubic metres per second, and then divided by the size of the unit you want:

**Result = value × (m³/s of the starting unit) ÷ (m³/s of the target unit)**

The conversion factors follow the NIST SP 811 appendix, which covers imperial and US gallons, cubic feet per minute and litres.

### Worked conversion

Suppose a data sheet gives 36 m³/h and you need litres per second to check it against a drawing. Pick m³/h as the starting unit and L/s as the target: the converter returns 10.00 L/s. The same flow is 600.00 L/min.

Ventilation figures sometimes arrive in cubic feet per minute instead. Here 1 cfm comes to 0.47 L/s, 28.32 L/min or 1.70 m³/h.

### Where its usefulness stops

This is a unit conversion and nothing more.

- It cannot tell you the flow your taps or pump actually deliver; for that, time how long a container of known volume takes to fill.
- Pressure, pipe bore and friction losses are outside its scope.
- Kilograms per second is a mass rate, so you would need the density of the liquid before using it here.
- Gas volumes change with pressure and temperature, and no correction is applied for either.

Before ordering parts on the strength of a converted figure, check that both documents describe the flow under the same operating conditions. A pump's maximum is often measured with no head at all, which flatters the number.
