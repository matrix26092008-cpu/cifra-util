---
tema: calc-binomio-newton-uk
titulo: A level binomial expansion: finding one term without the rest
h1: Binomial expansion calculator for A level (ax + b)ⁿ
titulo_seo: Binomial Expansion Calculator for A Level Maths Revision
descripcion: Check A level binomial expansions for positive whole n: find the coefficient of any power of x, see the whole polynomial and avoid the usual sign slips.
entradilla: A revision aid for positive integer powers. Give the two constants, the exponent and the power of x you want, then compare with your own working.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Exam questions rarely ask for every term. More often they want the coefficient of x³, say, or the first few terms of a bracket raised to a large power. The quickest route is to build just the term you need.

For (ax + b)ⁿ, that term is nCk · (ax)^k · b^(n−k). The factor nCr on your calculator, also written n! / (r!(n−r)!), counts how many ways the chosen power can arise.

### Worked case: the x² term of (2x + 3)³

1. Choose k = 2, so nCk = 3.
2. Square the whole of 2x, giving a factor of 4 on x².
3. Keep one copy of 3.
4. Multiply together to reach **36x²**.

The other coefficients are 8, 54 and 27, and the four of them total 125. That total is what the bracket equals when x is 1, which makes a fast self-check in the margin.

### Signs that alternate

Take (3x − 1)⁴. The leading coefficient is 81, followed by −108, 54, −12 and 1. A negative b must be raised inside its own brackets: an even power turns positive, an odd one stays negative. Losing those brackets is an easy way to drop marks on an otherwise sound expansion.

### A larger power

For (1 + x)¹⁰, written here with a = 1 and b = 1, the middle coefficient is **252**. There are 11 terms and their sum is 1,024. Listing Pascal’s triangle that far is possible, but nCr gets there in one step.

### What is outside its scope

The calculator covers positive integer exponents, plus the trivial case n = 0. It does not produce the infinite expansion used when n is negative or fractional, nor does it say for which values of x such a series would be valid. The specification writes the bracket as (a + bx)ⁿ, whereas this form is (ax + b)ⁿ: before typing, make sure the number multiplying x goes into the box for a and the constant goes into b. Swapping them reverses the order of the coefficients and gives a confident but wrong answer.
