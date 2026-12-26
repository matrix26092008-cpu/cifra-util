---
tema: calc-elipse-ecuacion-en-us
titulo: Finding the foci from the standard equation
h1: Ellipse foci and eccentricity calculator
titulo_seo: Ellipse Calculator: Foci, Eccentricity and Semi-Axes
descripcion: Enter the center (h, k) and the denominators' roots p and q of an ellipse to get its semi-axes, focal distance, both foci and its eccentricity.
entradilla: Works for ellipses whose axes run parallel to the x-axis and y-axis, whether they are wide or tall.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

An ellipse in standard position, shifted to the point (h, k), can be written as (x − h)²/p² + (y − k)²/q² = 1. Here p is the horizontal half-width and q the vertical half-height. The calculator sorts out which is longer for you.

### The chain of steps

1. The semi-major axis a is the larger of p and q.
2. The semi-minor axis b is the smaller one.
3. The focal distance is c = √(a² − b²).
4. Eccentricity is e = c/a.

The foci lie on the major axis, c units on each side of the center. If p wins, they move left and right; if q wins, they move up and down.

### A shifted example

Let h = 2, k = −1, p = 13 and q = 12. Then a = 13.00, b = 12.00 and c = 5.00. Since the horizontal value is larger, the foci are (−3.00, −1.00) and (7.00, −1.00). The eccentricity is 0.38, and for any point on the curve the two distances to the foci add up to 26.00.

### Wide versus tall

With the center at the origin, p = 5 and q = 3 put the foci at (−4.00, 0.00) and (4.00, 0.00). Swap them to p = 3 and q = 5 and the foci become (0.00, −4.00) and (0.00, 4.00). The eccentricity stays 0.80 in both, because turning the shape does not change how stretched it is.

### What eccentricity tells you

A value of 0.00 means a circle: with p = q = 4, c vanishes and both foci sit on the center. Values near the top of the range describe long, thin curves. For p = 7 and q = 25 the result is 0.96, with foci at (0.00, −24.00) and (0.00, 24.00).

### Common slips

- Entering p² instead of p. If your equation shows 25 under the x term, type 5.
- Flipping the signs of the center. The factor (x + 3)² means h = −3.
- Assuming a always belongs to x.

For h = −3, k = 2, p = 2, q = 1, the foci come out as decimals, (−4.73, 2.00) and (−1.27, 2.00), since c is the irrational 1.73 after rounding.

### Scope

Tilted ellipses with an xy term are not supported, and neither are parabolas or hyperbolas. If your equation is in general form, complete the square first, then read off h, k, p and q.
