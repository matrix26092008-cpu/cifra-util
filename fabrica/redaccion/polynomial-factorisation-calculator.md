---
tema: calc-raices-polinomio-gb
titulo: Factorising cubics and quartics with the factor theorem
h1: Polynomial factorisation calculator for cubics and quartics
titulo_seo: Polynomial Factorisation Calculator: Cubics and Quartics
descripcion: Factorise a cubic or quartic with integer coefficients, list its rational roots and repeated factors, and check your factor theorem working for A level.
entradilla: Enter the coefficients from the highest power downwards to get the factorised form and any rational roots.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

The factor theorem says that (x − a) is a factor of f(x) exactly when f(a) = 0. That turns factorising into a hunt: find one value that gives zero, divide it out, and deal with the smaller polynomial that remains.

### Where to look first

With integer coefficients, a root written as a fraction r/q in lowest terms must have r dividing the constant term and q dividing the leading coefficient. The corresponding factor is (qx − r). The calculator tests only those candidates, so it never misses a rational root.

### A typical exam cubic

Type 1 -6 11 -6 for x³ − 6x² + 11x − 6. Testing x = 1 gives zero, so (x − 1) comes out. The quadratic left behind splits again, and the result is **(x − 1)(x − 2)(x − 3)**.

A non-monic example is 2 -3 -11 6. The roots are −2, 0.5 and 3, and the fractional one appears as the factor (2x − 1).

### Common factors come out first

For −2x³ + 2x² + 4x the calculator takes out −2 and then x, leaving a quadratic with roots −1 and 2. For 4x⁴ − 4x² it extracts 4, records x as a repeated factor and finishes with (x − 1)(x + 1).

A squared bracket behaves the same way. In x³ − 3x² + 4, the value 2 is found twice, giving (x + 1)(x − 2)².

### When it will not split all the way

- 3x³ − 24 becomes 3(x − 2)(x² + 2x + 4). The quadratic has a negative discriminant.
- x⁴ + 4 has no rational roots at all, yet it is the product (x² − 2x + 2)(x² + 2x + 2). Looking only for linear factors would miss this.
- x³ − 2 is returned unchanged. Its real root is a cube root, which is not rational.

### Before you rely on it

Include a 0 for every missing power, otherwise the degree is misread. Only whole-number coefficients are accepted, so clear any fractions first. Irrational and complex roots are not listed; if a quadratic factor remains, apply the quadratic formula to it yourself.

For full marks, show the value of f(a) that justifies your first factor and write out the algebraic division or comparison of coefficients. The calculator is best used afterwards, to confirm that nothing has been dropped, especially a constant multiplier at the front.
