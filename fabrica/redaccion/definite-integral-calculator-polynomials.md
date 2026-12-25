---
tema: calc-integral-definida-polinomio-us
titulo: Signed area versus total area under a polynomial
h1: Definite Integral Calculator for Polynomials with Total Area
titulo_seo: Definite Integral Calculator for Polynomials and Area
descripcion: Evaluate the definite integral of a polynomial from a to b and see the total area between the curve and the x-axis, split wherever the function changes sign.
entradilla: Calculus classes ask two different questions that look alike. This tool answers both for any polynomial you type in.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Enter the coefficients from the highest power down to the constant, then the lower limit a and the upper limit b. Missing powers still need a zero, so x² is typed as "1 0 0".

### How the value is found

The calculator builds an antiderivative F by raising each exponent by one and dividing by the new exponent. The definite integral is then F(b) − F(a), which is the Fundamental Theorem of Calculus at work.

Area is handled differently. The interval is cut at every point where the polynomial changes sign, and the absolute value of F(v) − F(u) is added for each piece.

### A cubic that cancels itself out

Try x³ − 6x² + 11x − 6 on the interval from 0 to 4. It crosses the axis at x = 1, x = 2, and x = 3, creating four separate regions.

The integral comes out to **0**. That does not mean nothing is there. Pieces below the axis subtract exactly as much as pieces above it add, and the total area is **5**.

On a test, read the wording closely. "Evaluate the integral" wants the signed result, while "find the area of the region" wants the unsigned one.

### Reversing the limits

Swapping a and b flips the sign of the integral. The integral of x² from 0 to 3 is 9; from 3 to 0 it is −9. The area stays 9 either way, because a region has no direction. If both limits are equal, you get 0 for both outputs.

### Checking your homework

Work the antiderivative by hand first, then compare. If your number differs only in sign, look at the order of subtraction. If your area is smaller than expected, you probably missed a zero of the function inside the interval.

### What it does not cover

Only polynomials are accepted. Rational functions, roots, exponentials, and trigonometric expressions need techniques such as substitution that a list of coefficients cannot describe.

The area reported is measured against the x-axis. For the region between two curves, subtract one polynomial from the other yourself and enter the difference. Improper integrals with infinite limits are not supported either, and answers are rounded to two decimal places, so write exact fractions in your own work when your teacher asks for them.
