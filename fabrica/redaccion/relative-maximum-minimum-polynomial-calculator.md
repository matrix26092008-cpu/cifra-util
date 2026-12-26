---
tema: calc-extremos-monotonia-us
titulo: Using the first derivative to locate peaks and valleys
h1: Relative maximum and minimum calculator for polynomials
titulo_seo: Relative Maximum and Minimum Calculator for Polynomials
descripcion: Get the relative maxima and minima of a polynomial up to degree three, plus the intervals where it is increasing or decreasing, from its coefficients.
entradilla: Enter coefficients and see each critical point classified by how the sign of the derivative behaves around it.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

In first-year calculus, curve sketching starts with one question: where does the function stop going up and start going down? The answer lies in the sign of P'(x).

### The first derivative test

1. Differentiate the polynomial.
2. Solve P'(x) = 0 to get the critical numbers.
3. Check the sign of P' on each side.

A change from positive to negative marks a relative maximum. A change from negative to positive marks a relative minimum. No change means neither.

### A cubic with both

Enter 1 0 -3 2 for x³ − 3x + 2. The derivative, 3x² − 3, vanishes at −1 and 1. The function rises up to x = −1, falls between −1 and 1, then rises again. That gives a **relative maximum of 4 at x = −1** and a relative minimum of 0 at x = 1.

Flip the leading sign and the order reverses. For −2x³ + 3x² + 12x, the minimum comes first, at (−1, −7), and the maximum follows at (2, 20).

### Parabolas

A quadratic has a single turning point. x² − 4x + 3 bottoms out at (2, −1). On the other hand, −x² + 4x tops out at (2, 4). The interval of increase sits left of the vertex for the second and right of it for the first.

### Critical point, but no extremum

The case 1 -3 3 0 is the classic trap. The derivative of x³ − 3x² + 3x is zero at x = 1, where the graph has height 1, yet P' stays positive on both sides. The curve flattens for an instant and keeps climbing, so the calculator reports zero extrema.

Some polynomials have no critical numbers at all. The derivative of x³ + 3x is never zero, and a line such as 2x − 5 increases everywhere.

### Scope and cautions

The input accepts up to four coefficients, so the highest degree is three. Decimals are allowed. The values found are relative, not absolute: a cubic grows without bound in one direction and drops without bound in the other. If your problem restricts x to a closed interval, evaluate the two endpoints as well and compare them with the critical values before naming the largest or smallest output.

When writing up a solution, name the intervals using the x-values, never the y-values, and state the location and the value of each extremum separately.
