---
tema: calc-conversor-viscosidad-en-us
titulo: Two kinds of viscosity, two families of units
h1: Viscosity converter: poise, centipoise, stokes and Pa·s
titulo_seo: Viscosity Converter: Centipoise, Stokes, Pa·s and ft²/s
descripcion: Convert dynamic viscosity in Pa·s, centipoise or pound-foot units, and kinematic viscosity in centistokes, mm²/s or ft²/s, using NIST factors.
entradilla: Pick dynamic or kinematic units and convert within that family. US customary pound and foot units are included alongside the metric ones.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Viscosity measures a fluid's resistance to flow, but the word covers two different quantities. Dynamic viscosity describes the internal friction itself. Kinematic viscosity is dynamic viscosity divided by density. Units from one family never convert into the other without knowing that density.

### Dynamic units

The SI unit is the pascal-second. The older poise equals 0.10 Pa·s, or 100.00 mPa·s, and the centipoise matches the millipascal-second one for one. So 1 Pa·s is 10.00 P, or 1,000.00 cP.

US engineering tables often use pounds and feet. One pound per foot-second is 1.49 Pa·s. One pound-force second per square foot is much larger, 47.88 Pa·s, which equals 32.17 lb/(ft·s). Pound mass and pound force are not interchangeable, so read the label carefully.

### Kinematic units

Here the metric unit is square meters per second, with the stokes and centistokes as everyday submultiples. One stokes is 100.00 mm²/s, which is also 100.00 cSt. On the customary side, 1 ft²/s equals 92,903.04 cSt, or 929.03 St.

### The method

Each value is multiplied by the factor of its starting unit and divided by the factor of the target unit. The calculation only runs between two units of the same quantity.

### If you need to cross over

Suppose a data sheet lists centipoise and your pipe-flow formula wants centistokes. Divide the centipoise figure by the specific density in grams per cubic centimeter; the quotient is in centistokes. That step is outside this converter, and the density must be taken at the same temperature as the viscosity.

### Temperature matters

A viscosity without a temperature is an incomplete specification. Liquids such as oils can change considerably as they warm up, and changing units does nothing to adjust for that. Compare two products only at matching test temperatures.

Displayed results are rounded to two decimals. A tiny kinematic value expressed in square meters per second may therefore show 0.00; choose square millimeters per second instead. Cup-based readings in seconds, common in paint shops, depend on the particular cup and are not included here, since there is no single factor that turns them into the units above.
