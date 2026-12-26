---
tema: calc-conversor-campo-magnetico-en-gb
titulo: SI and CGS units for B, without losing a decimal place
h1: Tesla and gauss converter with SI submultiples
titulo_seo: Tesla to Gauss Converter UK: SI and CGS Flux Density
descripcion: Change flux density between T, mT, µT, nT and the CGS-based G, kG, mG and gamma, with the multiplying rule, sample values and tips for A level work.
entradilla: For practical notes, datasheets and older textbooks: switch a flux density between SI and CGS-based units in one step.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A level physics works in tesla, but gaussmeters, legacy apparatus and some older books quote gauss. Converting is easy in principle and surprisingly easy to get wrong by a factor of ten when done in your head.

### The rule

B in gauss equals B in tesla multiplied by 10,000. To go from gauss to tesla, divide by the same figure. For prefixed units, first move to the base unit, then apply the rule. A millitesla is a thousandth of a tesla, so it corresponds to 10 G.

### Worked values

Suppose a data booklet gives 3 kG. That is 3,000 G, which divides down to 0.30 T or 300.00 mT.

Going the other way, a field of 50 µT reads as 0.50 G. In nanotesla it is 50,000.00, and the figure in gamma is identical because the two units are the same size.

For very small quantities, 250 mG becomes 25.00 µT, and a single gauss is 0.10 mT. A full tesla comes out as 10,000.00 G.

### A check you can do mentally

Ask which unit is bigger. The tesla is far larger than the gauss, so a value expressed in gauss must carry a much larger number than the same field in tesla. If your answer shrank when it should have grown, you divided by mistake.

### Practical advice

- Convert to tesla before substituting into F = BIl or F = BQv, so that the force comes out in newtons.
- Record the unit shown on the instrument alongside your converted value.
- Keep extra digits in the middle of a calculation and round at the end.
- A displayed 0.00 usually means the target unit is too large for two decimal places.

### Scope

The tool converts flux density only. Magnetic flux in webers is a different quantity: you obtain it by multiplying B by an area and allowing for the angle. Flux linkage adds the number of turns on top. Neither can be reached from this converter, and nor can the field of a particular wire or solenoid, which depends on current and geometry. Treat the result as a change of label on a measurement you already have, carrying exactly the uncertainty it had before.
