---
tema: calc-binomio-newton-us
titulo: Expanding (ax + b)^n with the Binomial Theorem and Pascal
h1: Binomial expansion calculator using Pascal’s triangle
titulo_seo: Binomial Expansion Calculator with Pascal’s Triangle
descripcion: Expand (ax + b) to the power n, read every coefficient and pick out a single term. See how Pascal’s triangle and powers of a and b build each number.
entradilla: Type a, b, the exponent n and the power k you care about. The calculator returns that coefficient and the rest of the expanded polynomial.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Multiplying a binomial by itself over and over gets tedious fast, and one dropped sign ruins the whole line. The Binomial Theorem writes down every term directly: the coefficient of x^k is C(n,k) times a^k times b^(n−k), with k running from 0 to n.

### Where C(n,k) comes from

C(n,k) is entry k of row n in Pascal’s triangle, counting both rows and entries from zero. Row 4 reads 1, 4, 6, 4, 1. Each inside number is the sum of the two above it.

With a = 1 and b = 1 those row entries are the answer: (x + 1)^4 has five terms, the x² coefficient is **6**, and all coefficients add to 16.

### Negative b changes the signs

Now expand (x − 2)^5 and ask for k = 3. The Pascal entry is 10, and b appears squared, so the coefficient is **40**. Other terms come out negative: the constant is −32 and the coefficient of x^4 is −10. Adding all of them gives −1, a handy check, because it is what you get by setting x = 1 in the original expression.

### When a is not 1

Students often forget to raise a to the power. In (2x + 3)^3 the row entry for x² is only 3, but the actual coefficient is **36**, since the 2 is squared and the 3 is kept once. The full sum of coefficients there is 125.

In (3x − 1)^4 the leading coefficient is 81, while the x³ term carries −108.

### Edge cases and limits

An exponent of 0 leaves the single term 1, whatever a and b are, as in (5x + 7)^0. If a = 0, no x survives: (0x + 2)^3 is just the constant 8.

The theorem as used here needs n to be a whole number that is zero or positive. Fractional and negative exponents lead to infinite series, which this page does not handle. It also expands expressions of the form ax + b only, so something like (x² + y)^n has to be rewritten or done by hand. Choose a k between 0 and n; there is no term outside that range to report.
