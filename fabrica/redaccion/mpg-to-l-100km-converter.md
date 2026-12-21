---
tema: calc-consumo-combustible-conversion-us
titulo: MPG, kilometers per liter and liters per 100 km compared
h1: MPG to L/100 km Converter: Fuel Economy in Any Unit
titulo_seo: MPG to L/100 km and km/L Fuel Economy Converter Tool
descripcion: Convert fuel economy between miles per U.S. gallon, liters per 100 km and kilometers per liter, using the exact conversion factors published by NIST.
entradilla: Read a European spec sheet or an American window sticker? Convert between mpg, L/100 km and km/L in one step, with the factors NIST publishes.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

A car sold in the United States is rated in miles per gallon. Most of the rest of the world quotes liters per 100 km, and some places use kilometers per liter. The three describe the same thing, but not in the same direction, which is why mental conversion goes wrong so easily.

### Two kinds of units

- **Distance per fuel** (mpg, km/L): bigger is better.
- **Fuel per distance** (L/100 km): smaller is better.

That is the reason the conversion between mpg and L/100 km is an inverse one. Double the mpg and the consumption per 100 km is halved.

### The factors behind it

The tool uses the figures in NIST Special Publication 811, appendix B.8. A mile is defined as an exact number of kilometers, about 1.61 to two decimals, and a U.S. gallon is 231 cubic inches, about 3.79 liters, as set out in NIST Handbook 44. From these, 1 mpg equals about 0.43 km/L. NIST also gives a shortcut for L/100 km: divide about 235.21 by the miles per gallon.

In formulas:

- km/L = 100 / (L/100 km)
- mpg = km/L × (liters per gallon) / (km per mile)
- L/100 km = 100 / km/L, or about 235.21 divided by mpg

### Worked conversions

Start with a car that uses **8 L/100 km**. That is 12.5 km/L, which is **29.4 mpg**.

Going the other way:

- **30 mpg** is 7.84 L/100 km.
- **50 mpg** is 4.7 L/100 km.
- **4 L/100 km** is 58.8 mpg.
- **12.5 km/L** gives 8 L/100 km or 29.4 mpg, depending on the unit you ask for.
- **1 mpg** is 0.43 km/L.

Picking the same unit on both sides simply returns your number, so 8 L/100 km stays at 8.

### Limits

- The conversion is for **U.S. gallons**. A British imperial gallon is a different size, so a rating in imperial mpg will not convert correctly here.
- The results are the arithmetic of the units. They do not predict the fuel use of a particular car on a real trip, and test-cycle ratings differ from road figures.
- Zero or negative values make no sense for fuel economy and are not accepted.
