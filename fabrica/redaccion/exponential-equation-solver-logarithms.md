---
tema: calc-ecuacion-exponencial-us
titulo: When x sits in the exponent, take a logarithm
h1: Exponential Equation Solver Using Logarithms
titulo_seo: Exponential Equation Solver With Logarithms, Step by Step
descripcion: Solve a·b^(kx) + c = d for x: isolate the power, check that it is positive, then apply natural logarithms. Includes cases that have no real solution.
entradilla: Supply the coefficients and choose a numeric base or e to find x, or learn why no real number works.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Think of an equation like a·b^(kx) + c = d as layers wrapped around x. You peel them from the outside in: first the added constant, then the multiplier, and last the exponential itself. Only that final layer needs a logarithm.

Call what remains after the first two steps q, where q = (d − c)/a. Then b^(kx) = q, and if q is positive,

**x = ln q / (k · ln b)**

### Start with a friendly one

Solve 3 · 2^x + 1 = 25. Subtract 1, divide by 3, and you get 2^x = 8. You may recognize that as 2 cubed, so x = 3 with no calculator needed.

A scientific-looking version works the same way. In 5 · 10^(2x) = 50,000, the power equals 10,000, so 2x = 4 and x = 2.

### Irrational answers

Most values of q are not neat powers of the base. The solution of e^x = 10 is ln 10, approximately 2.30. For 2^x = 10, divide ln 10 by ln 2 to get about 3.32. A base-10 or base-2 logarithm gives the same quotient, as long as you use one kind on top and bottom.

### Negative solutions

Nothing forbids x from being negative. In 2 · 0.5^x = 16, the power is 8, and because one half must be flipped to grow, x = -3. In -2 · 3^(-x) + 20 = 2, dividing by the negative coefficient still leaves a positive 9. The exponent -x equals 2, so x = -2.

If the isolated power is exactly 1, as in 6 · 4^(3x) = 6, the only solution is x = 0.

### Dead ends

A positive base raised to any real power stays positive. So 4 · 3^x + 7 = 7, which demands 3^x = 0, has no real solution. Neither does 2 · 5^x + 10 = 4, which would require 5^x = -3. Stop there rather than trying to take the logarithm.

### Scope of this solver

It handles a single exponential term with x appearing once. Equations with different bases on both sides, with x both inside and outside an exponent, or that turn into quadratics after a substitution need other methods. The base should be positive and different from 1, and neither a nor k can be zero.
