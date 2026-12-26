---
tema: calc-raices-polinomio-us
titulo: Rational zeros, factors and a quick sketch of the graph
h1: Rational roots calculator for degree 3 and 4 polynomials
titulo_seo: Rational Roots Calculator: Zeros and Factored Form
descripcion: Find every rational zero of a cubic or quartic with integer coefficients, see it in factored form, and use multiplicities to rough out the graph.
entradilla: List the coefficients in descending order and get the zeros that can be written as fractions, plus the matching factors.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Zeros are where the graph meets the x-axis, so finding them is the first move in sketching a polynomial by hand. The Rational Root Theorem narrows the search: if p/q is a zero in lowest terms, p is a divisor of the constant term and q is a divisor of the leading coefficient.

### How to enter a polynomial

Separate the coefficients with spaces. A missing term counts as zero and must be typed: x⁴ + 4 is entered as 1 0 0 0 4. Use degree 3 or 4 with integers only.

### Reading the zeros as graph features

The input 1 -3 0 4 stands for x³ − 3x² + 4. The calculator reports **−1, 2 and 2**, that is, two distinct zeros. Because 2 occurs twice, the curve touches the axis there and turns back; at −1 it passes straight through. The leading coefficient is positive, so the left end falls and the right end rises.

With 4 0 -4 0 0, or 4x⁴ − 4x², the zeros are −1, 0 (twice) and 1. The factored form is 4x²(x − 1)(x + 1).

Try -2 2 4 0 as well. After pulling out −2, the zeros are −1, 0 and 2, and the negative sign means the ends point the opposite way from a positive cubic.

### A fraction among the answers

For 2x³ − 3x² − 11x + 6 the candidates include halves. The zeros are −2, 0.5 and 3, and the factor belonging to 0.5 is written (2x − 1) to keep integer coefficients.

### Fewer zeros than the degree

| Polynomial | Rational zeros | What is left |
|---|---|---|
| 3x³ − 24 | 2 | a quadratic with no real zeros |
| x⁴ + 4 | none | two quadratic factors |
| x³ − 2 | none | stays as it is |

The last row is a useful warning. A cubic with real coefficients must cross the axis somewhere, and x³ − 2 does, at an irrational number that no fraction can express. An empty list therefore says nothing about whether real zeros exist.

### Checking by substitution

Plug any reported zero back into the original expression; you should get exactly 0. When a quadratic factor survives, finish with the quadratic formula to find irrational or complex solutions, which this tool deliberately leaves out.
