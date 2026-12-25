---
tema: calc-progresiones-us
titulo: Arithmetic or geometric? Find the term and the running total
h1: Arithmetic and geometric sequence calculator
titulo_seo: Arithmetic and Geometric Sequence Calculator with Sum
descripcion: Find the nth term and the sum of the first n terms of an arithmetic or geometric sequence, using a first term, a common difference or ratio, and a count.
entradilla: Choose the sequence type, enter the starting value, the step and how many terms you want. The calculator returns the last term and the total.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### One question first: add or multiply?

A list of numbers is arithmetic when you get from each entry to the next by adding the same amount, called the common difference d. It is geometric when you multiply by the same amount, the common ratio r. Check two or three consecutive pairs before choosing: 3, 8, 13 climbs by 5 each time, while 2, 6, 18 triples.

### The explicit rules

For the arithmetic case, the term in position n is a1 + (n − 1)d, and the sum is n(a1 + an)/2, which is simply the average of the ends multiplied by the count.

For the geometric case, the term is a1 · r^(n − 1) and the sum is a1(r^n − 1)/(r − 1). When r equals 1 that fraction would divide by zero, so the total is just n times a1.

### Two runs side by side

Start at 3 with a difference of 5 and ask for 10 terms. The tenth is 48, and all ten add up to 255.

Now start at 2 with a ratio of 3 and ask for 6 terms. The sixth term is 486 and the total is 728. Notice that the last term alone makes up well over half of that sum, a typical sign of geometric growth.

### Steps that go downward

Negative differences work exactly the same way. A sequence opening at 100 and dropping by 7 reaches −33 at position 20, with a sum of 670. A ratio between 0 and 1 shrinks the terms: 800 halved repeatedly gives 50 in fifth place and 1,550 in total. A negative ratio flips the sign at every step, so starting at 1 with r = −2 the fifth term is 16 and the sum is 11.

### What it will not do

The position n has to be a whole number of at least one. The tool does not sum an infinite series, find the ratio from two distant terms, or handle rules like the Fibonacci recursion, where each entry depends on the two before it. Large ratios with many terms produce huge values whose final digits may be rounded. If your data only roughly follow a pattern, the formulas describe an idealized sequence, not your measurements.
