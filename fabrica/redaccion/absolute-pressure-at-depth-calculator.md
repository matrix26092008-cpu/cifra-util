---
tema: calc-presion-hidrostatica-en-us
titulo: Absolute pressure below the surface of a liquid
h1: Absolute pressure at depth calculator
titulo_seo: Absolute Pressure at Depth Calculator for Still Liquids
descripcion: Find absolute pressure at any depth with p = p0 + ρgh, or solve backward for depth. Enter density, surface pressure and gravity; results come in kPa.
entradilla: Enter a liquid density and a depth to get the total pressure there. You can also start from a pressure reading and work back to how deep it is.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A diver, a tank wall and a sensor at the bottom of a column all feel two things at once: whatever pushes down on the liquid surface, and the weight of the liquid above them. Adding both gives the **absolute pressure**.

### Gauge versus absolute

The hydrostatic term, ρ·g·h, is what the liquid alone contributes. It is the value a gauge zeroed at the surface would show. Absolute pressure adds the surface value p0:

**p = p0 + ρ·g·h**

Here ρ is density in kg/m³, g is gravitational acceleration in m/s² and h is depth in meters. The calculator handles the unit change so that p and p0 stay in kilopascals.

### A worked case at 30 meters

Take a liquid with density 1025 kg/m³, a surface pressure of 101.3 kPa, g equal to 9.8 m/s² and a depth of 30 m.

- Liquid column alone: 301.35 kPa
- Surface contribution: 101.3 kPa
- Absolute pressure: **402.65 kPa**

Notice that the column accounts for most of the total here. Near the surface the balance flips, and at a depth of 0 the answer is simply p0.

### Solving for depth

Switch modes when you know the pressure and want the depth: h = (p − p0)/(ρ·g). For instance, with ρ = 1000 kg/m³, p0 = 100 kPa, g = 10 m/s² and a reading of 200 kPa, the liquid supplies 100 kPa and the depth is 10.00 m.

If you set p0 to 0, the output is the column pressure by itself. That is handy when a problem asks for gauge pressure, or when the space above the liquid is treated as empty. A column with density 13600 kg/m³ and height 0.76 m, under g = 9.81 m/s² and no surface pressure, gives 101.40 kPa.

### Where the formula stops applying

The result assumes a liquid at rest with the same density from top to bottom. Flowing water, pumps, waves and sloshing add effects that are not included. Gases are compressible, so a tall gas column needs a different model.

In depth mode, the pressure you enter cannot be smaller than p0, since that would place the point above the surface. Density and gravity must be greater than zero. Check which kind of reading your instrument reports before typing it in: entering a gauge value as if it were absolute shifts the computed depth.
