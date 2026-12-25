---
tema: calc-progresiones-gb
titulo: Sequences and series for A level: nth term and sum to n
h1: Arithmetic and geometric series calculator (A level)
titulo_seo: Arithmetic and Geometric Series Calculator for A Level
descripcion: Work out the nth term and the sum to n terms of an arithmetic or geometric sequence, with the A level formulae explained and examples you can check by hand.
entradilla: Useful for checking homework and revision questions: enter a, the common difference or ratio, and n, then compare the answer with your own working.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Sequence versus series

A sequence is the ordered list of terms; a series is what you get when you add them. Exam questions often ask for both, and mixing them up is an easy way to lose marks: "the 10th term" and "the sum of the first 10 terms" are very different quantities.

### Formulae being applied

- Arithmetic: u(n) = a + (n − 1)d and S(n) = n(a + l)/2, where l is the last term included.
- Geometric: u(n) = ar^(n − 1) and S(n) = a(r^n − 1)/(r − 1). If r = 1, every term is a, so S(n) = na.

### A linear example

Take a = 3 and d = 5. Nine jumps of five take you from 3 to the tenth term, 48. Pairing that with the first term gives S(10) = 10 × (3 + 48)/2 = 255. A common slip is to use n rather than n − 1 in the term formula, which would overshoot by one whole step.

### A geometric example

With a = 2, r = 3 and n = 6, the sixth term is 2 × 3^5 = 486. The sum to six terms is 2(3^6 − 1)/2, which equals 728.

### Watch the sign and size of r

When r is 0.5 and a is 800, the terms halve, the fifth being 50 and the running total 1,550. When r is −2 and a is 1, the signs alternate; after five terms the last one is 16 while the sum is only 11, because positive and negative entries partly cancel. Keep brackets around a negative ratio on your own calculator, otherwise the power may be evaluated wrongly.

### Where the tool stops

It gives finite sums only, so a sum to infinity for a convergent series is not shown, although you can raise n and watch the total settle. It also works forwards: if a question supplies the sum and asks for n, you would need to solve the equation yourself, often with logarithms in the geometric case. Sigma notation that starts at a value other than the first term needs converting before you type it in, for instance by subtracting one partial sum from another. Finally, a correct number is not a full solution, since method marks depend on the steps you write down.
