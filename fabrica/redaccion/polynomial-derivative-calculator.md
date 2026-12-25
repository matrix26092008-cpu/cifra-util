---
tema: calc-derivada-polinomio-us
titulo: Differentiate a polynomial and draw its tangent
h1: Polynomial Derivative Calculator with Tangent Line
titulo_seo: Polynomial Derivative Calculator and Tangent Line Finder
descripcion: Enter polynomial coefficients to get the derivative, the value and slope at a point and the tangent line in y = mx + n form, with a worked cubic.
entradilla: Type the coefficients from the highest power down, pick a point and see the derivative and the line that touches the curve there.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

The derivative tells you how steep a curve is at each point. California's calculus standards describe it as the slope of the tangent line to the graph, and this tool shows both together.

### The power rule, term by term

**P(x) = Σ c·xᵏ, so P′(x) = Σ k·c·xᵏ⁻¹**

Multiply each coefficient by its exponent, then lower the exponent by 1. A constant term disappears. For the tangent at x = a, the slope is m = P′(a) and the intercept is n = P(a) − m·a.

### Entering a polynomial

Write the coefficients separated by spaces, starting with the highest degree. Every missing power needs a 0. So "1 0 -3 2" means x³ − 3x + 2.

### Worked example at x = 2

The derivative of that cubic is 3x² − 3. At x = 2 the curve's height is 4.00 and its slope 9.00. The intercept is -14.00, which gives the tangent line y = 9x − 14.

### Other cases worth trying

- "1 -4 3" at x = 5: value 8.00, slope 6.00, intercept -22.00.
- "7", a constant: the slope is 0.00 everywhere and the tangent is the horizontal line y = 7.
- "2 -5", already a straight line: the slope is 2.00 and the tangent is the line itself.
- "1 0 0 0 0 0 0" means x⁶. At x = -1 the slope is -6.00 and the value 1.00.
- "0.5 0 1" at x = 4: height 9.00, slope 4.00.

A slope of zero marks a flat spot, as in "3 -2 0 5" at x = 0. A flat tangent alone does not say whether the point is a maximum, a minimum or neither; check the sign of the derivative on each side.

### What it cannot do

Only polynomials with whole, non-negative powers are accepted. Trigonometric, exponential, logarithmic and rational functions need other rules, and the product and chain rules are not applied to factored input, so expand first. The calculator does not solve P′(x) = 0 for you or sketch the whole graph. Use it to confirm hand work, then explain each step in your own notation.
