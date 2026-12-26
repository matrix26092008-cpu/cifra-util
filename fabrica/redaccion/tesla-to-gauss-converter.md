---
tema: calc-conversor-campo-magnetico-en-us
titulo: Reading magnet specs in either unit system
h1: Tesla to gauss converter for magnetic flux density
titulo_seo: Tesla to Gauss Converter: T, mT, µT, kG, mG and Gamma
descripcion: Convert tesla to gauss and back, plus millitesla, microtesla, nanotesla, kilogauss, milligauss and gamma, with fixed factors and quick examples.
entradilla: Choose the unit on your meter or datasheet and the unit you need. Every conversion here is an exact power of ten.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

One supplier rates a magnet in kilogauss while the textbook problem expects tesla. Both describe magnetic flux density, usually written B, so moving between them is only a matter of scale.

### Factors to know

One tesla is 10,000 gauss. One gauss is 100 microtesla. One gamma, an older unit still found in some references, is exactly one nanotesla. Everything else follows from the metric prefixes: milli for a thousandth, micro for a millionth, kilo for a thousand.

### Quick conversions

| You have | You get |
|---|---|
| 1 T | 10,000.00 G or 10.00 kG |
| 3 kG | 0.30 T, or 300.00 mT |
| 1 G | 100.00 µT, or 1,000.00 mG |
| 50 µT | 0.50 G, or 50,000.00 gamma |
| 250 mG | 25.00 µT |

### Choosing a sensible unit

Pick the one that leaves a readable number. Tesla suits strong fields, while microtesla or milligauss suit weak ones. Because output is shown with two decimal places, converting a few nanotesla straight into tesla would display 0.00. That is a rounding effect, so step down to a smaller unit and the value reappears.

Watch the capital letters as well. In SI, a lowercase m means milli and an uppercase M means mega, and mixing them up is a billion-fold error. The symbol T is capitalized, as is G for gauss.

### What a conversion cannot tell you

A flux density is a value at a point. A number printed for a magnet may refer to its surface, its interior or some distance away, and converting units does not move you between those locations. Check how the figure was measured before comparing two products.

Also keep B separate from the magnetic field strength H, which is expressed in amperes per meter or, in the CGS tradition, oersteds. This converter does not handle H. Nor does it give total flux in webers, which requires knowing the area that the field passes through.

For lab reports, state the SI value first and add the gauss figure in parentheses if your equipment displays it. Convert once from the original reading instead of chaining several rounded results, and carry only as many significant figures as your instrument justifies.
