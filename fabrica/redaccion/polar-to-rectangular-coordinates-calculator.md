---
tema: calc-coordenadas-polares-us
titulo: Moving points between the rectangular and polar planes
h1: Polar to rectangular coordinates calculator, both ways
titulo_seo: Polar to Rectangular Coordinates Calculator (Both Ways)
descripcion: Turn (r, θ) into (x, y) or go from rectangular to polar form, in degrees or radians, with both the signed angle and its nonnegative equivalent.
entradilla: Type a polar pair or an (x, y) point and get the equivalent form instantly.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Precalculus introduces a second address system for the plane. Instead of walking x units right and y units up, you turn through an angle θ from the positive x-axis and then travel a distance r from the origin.

### Polar to rectangular

Use the cosine for the horizontal part and the sine for the vertical part:

- x = r·cos θ
- y = r·sin θ

For r = 10 at an angle of −45 degrees, the calculator returns x = **7.07** and y = −7.07, a point below the x-axis. The same direction can be written as 315 degrees, and it reports that too.

For r = 2 at 60 degrees the answer is (1.00, 1.73). If your angle is in radians, switch the unit first: a radius of 4 at pi radians gives (−4.00, 0.00).

### Rectangular to polar

Here r = √(x² + y²), which is just the distance formula, and θ comes from the two-argument arctangent, atan2(y, x). The second function looks at the signs of both numbers, so the angle lands in the correct quadrant.

Some results to compare against your homework:

| Point | r | θ in degrees | θ in radians |
|---|---|---|---|
| (3, 4) | 5.00 | 53.13 | 0.93 |
| (−1, 1) | 1.41 | 135.00 | 2.36 |
| (0, −2) | 2.00 | −90.00 | −1.57 |
| (−5, 0) | 5.00 | 180.00 | 3.14 |

### Degree mode mix-ups

A common source of wrong answers is a handheld calculator left in radian mode while the problem uses degrees, or the reverse. Before trusting a conversion, picture where the point should be. A 60 degree direction must give a positive x and a positive y, with y the larger of the two.

### Several names for one point

Adding a full turn to θ does not move anything, so a single location has endlessly many polar names. This tool picks one principal angle greater than −180 and no larger than 180 degrees, plus its nonnegative twin, always less than one full turn. At the origin, r is 0 and no angle is meaningful; the display shows 0 by convention.

Negative radii are not accepted as input. If a textbook problem gives one, use the positive value and rotate θ by 180 degrees. Outputs are rounded to two decimals, so keep exact forms such as radicals in your written work.
