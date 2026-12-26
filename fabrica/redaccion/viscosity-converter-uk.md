---
tema: calc-conversor-viscosidad-en-gb
titulo: Poise to pascal-seconds, stokes to mm²/s
h1: Viscosity unit converter for dynamic and kinematic values
titulo_seo: Viscosity Converter UK: cP, mPa·s, cSt and SI Units
descripcion: Change dynamic viscosity between Pa·s, mPa·s, P, cP and pound-foot units, or kinematic viscosity between mm²/s, cSt, St and ft²/s, with examples.
entradilla: Older handbooks use poise and stokes, while current work favours SI. This tool moves a value from one to the other within the same quantity.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Before converting anything, decide which viscosity you hold. A figure in poise or pascal-seconds is dynamic. A figure in stokes or square millimetres per second is kinematic, meaning density has already been divided out. The units tell you which is which.

### How a conversion is carried out

The new value equals the old value multiplied by the old unit expressed in SI, divided by the new unit expressed in SI. The definitions of the poise and stokes are fixed, so these are pure scaling steps.

### Dynamic examples

- A reading of 1 cP is 1.00 mPa·s, or 0.01 P. In practice the two names can be swapped freely.
- A whole poise is 100.00 cP.
- One pascal-second is 10.00 P.
- From imperial sources, 1 lb/(ft·s) is 1.49 Pa·s and 1 lbf·s/ft² is 47.88 Pa·s.

That last pair differ by a factor of 32.17 because one counts pounds of mass and the other pounds of force. Missing the small f in lbf is an expensive mistake.

### Kinematic examples

One stokes equals 100.00 mm²/s, and one square millimetre per second is the same size as a centistokes. A square foot per second is large by comparison: 92,903.04 cSt.

### Getting between the two families

This converter deliberately will not turn cP into cSt. The link is density: kinematic viscosity equals dynamic viscosity divided by density, both measured at the same temperature. Do that sum separately, keeping everything in SI to avoid stray powers of ten, then convert the result here if a different unit is wanted.

### Reporting your figure

Give the temperature with the value, and if the fluid thins or thickens when stirred, state the shear conditions too, since a single number then describes only one situation. Results appear to two decimal places; where that leaves 0.00, switch to a smaller target unit. Zero entered in gives zero out, which is a quick way to confirm that no additive offset is involved, unlike temperature scales. Flow times from efflux cups are not covered and need the calibration supplied with the cup.
