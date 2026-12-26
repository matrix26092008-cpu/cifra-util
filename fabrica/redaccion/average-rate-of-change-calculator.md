---
tema: calc-tasa-variacion-media-us
titulo: What the average rate of change tells you about a function
h1: Average rate of change calculator with secant line equation
titulo_seo: Average Rate of Change Calculator and Secant Line Equation
descripcion: Find the average rate of change of a polynomial between two x-values, see the secant line through both points, and follow a fully worked cubic example.
entradilla: Enter a polynomial and two inputs. You get the average change in output per unit of input, plus the line that joins the two points on the graph.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A curve can rise, dip and climb again inside one interval. The average rate of change ignores that detour and compares only where you started with where you finished: divide the change in f(x) by the change in x.

In symbols, the rate equals (f(x₂) − f(x₁)) divided by (x₂ − x₁). The two x-values must be different, because otherwise the denominator is zero and the quotient has no meaning.

### A cubic, step by step

Take f(x) = x³ − 3x + 2, typed as the coefficients 1 0 -3 2, on the interval from x = 0 to x = 2.

- At the left end, f(0) is 2.
- At the right end, f(2) is 4.
- The output grew by 2 while the input grew by 2.

So the average rate of change is **1**. The secant line has that slope and passes through both points; its y-intercept is 2, which gives y = x + 2.

### Reading the sign

A positive result means the function ended higher than it began, and a negative one means it ended lower. Zero deserves a second look. For −x² + 4x between 0 and 4 the answer is 0, yet the graph is certainly not flat: it goes up and comes back to the same height. A constant such as f(x) = 7 also returns 0, this time because nothing ever moves.

Order does not change the answer. If you enter a first x of 2 and a second of −1 for x³, both the numerator and the denominator switch sign, and the rate is still 3.

### Where it stops being useful

The figure describes the whole interval, not any single instant. Two very different curves that share the same endpoints produce the same number, so it cannot tell you where the function peaked or how steep it was at a particular point. For that kind of detail you would need a derivative, which this page does not compute.

The tool is built for polynomials given by their coefficients, listed from the highest power down. Remember to write a 0 for every missing power: 1 0 0 stands for x², while a shorter string means a different function. Units come from your problem, too. If x counts hours and f(x) counts miles, the result reads as miles per hour.
