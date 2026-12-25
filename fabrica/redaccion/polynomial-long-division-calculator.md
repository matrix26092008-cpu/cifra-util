---
tema: calc-division-polinomios-us
titulo: Long division of polynomials, checked in seconds
h1: Polynomial long division calculator with remainder
titulo_seo: Polynomial Long Division Calculator: q(x) and r(x) Fast
descripcion: Rewrite a(x)/b(x) as q(x) plus r(x)/b(x). Type the coefficients to see the quotient, the remainder and the polynomial's value at any point you pick.
entradilla: Built for Algebra 2 homework: list each coefficient, separated by spaces, and compare the result with your own work.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### From a fraction to a quotient plus a leftover

A rational expression a(x)/b(x) can be rewritten as q(x) + r(x)/b(x), where the degree of r(x) is less than the degree of b(x). Multiply through by b(x) and you get the check every solution has to pass: a(x) = b(x)·q(x) + r(x).

The form is useful because it separates the part that behaves like a polynomial from the part that fades as x grows.

### An example with a quadratic divisor

Suppose you need (2x³ + 3x² − 4x + 5)/(x² + 1). Enter the top as 2 3 -4 5 and the bottom as 1 0 1. Notice the 0 holding the place of the missing x term.

1. Divide the leading term 2x³ by x² to get 2x.
2. Subtract 2x³ + 2x, leaving 3x² − 6x + 5.
3. The next quotient term is 3.
4. Subtract 3x² + 3, leaving −6x + 2.

So q(x) = 2x + 3 and r(x) = −6x + 2. Setting the evaluation box to 1 returns 6, the value of the original numerator at that point.

### Special cases worth testing

**Numerator of lower degree.** For 3x + 2 over x² + 4, nothing can be divided: q(x) is 0 and the whole numerator stays as the remainder.

**Constant divisor.** Dividing 4x² − 2x + 6 by 2 gives 2x² − x + 3 with no remainder.

**Decimals.** With 0.5 1 over 2 1, the quotient is 0.25 and the remainder 0.75. Use a period for the decimal point and a space between coefficients.

### Limits of this tool

You can enter up to seven coefficients per polynomial, so degree six is the ceiling. Everything must be a number: there is no way to type a parameter, a second variable or a square root written as a symbol. The divisor cannot be zero. Very long decimals are computed approximately and shown rounded, so a remainder you expect to be a tidy fraction will appear in decimal form.

It also will not show each subtraction line. If your answer disagrees, rebuild b(x)·q(x) + r(x) with your quotient; the first coefficient that fails to match the numerator points to the step where the error started.
