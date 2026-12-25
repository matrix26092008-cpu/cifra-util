---
tema: calc-integral-definida-polinomio-gb
titulo: Area under a curve: why the integral alone can mislead
h1: A Level Integration Calculator: Polynomials and Area Under a Curve
titulo_seo: Polynomial Integral Calculator with Area Under a Curve
descripcion: Work out a definite integral of a polynomial between two limits and the true area under the curve, including parts below the x-axis, for A level revision.
entradilla: A quick way to check integration answers at A level, with the signed integral and the enclosed area shown separately.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

The Department for Education content for A level maths expects students to evaluate definite integrals and to use them to find areas. Those are related skills, not identical ones.

### The method in brief

Integrate term by term: add one to the power, then divide by the new power. Substitute the upper limit, substitute the lower limit, and subtract. In symbols, ∫ab P(x) dx = F(b) − F(a).

Where the graph dips below the x-axis, that stretch counts as negative. To obtain an area, find the roots inside the limits, integrate each section on its own and add the sizes of the results.

### Worked example with an odd power

Take x⁵ between −1 and 2, entered as "1 0 0 0 0 0". The curve passes through the origin, so it is negative to the left and positive to the right.

The calculator returns an integral of **10.50**, but an area of **10.83**. The small gap between them is the region left of zero, which the integral takes away and the area puts back. A sketch before you start makes this obvious and often earns method marks.

### A perfect square

Now consider x² − 2x + 1 from 0 to 2. It touches the axis at x = 1 without crossing it, so there is no sign change at all. Integral and area agree at 0.67, which you would normally leave as a fraction in an exam script.

### Limits the other way round

If you type a larger lower limit than upper limit, the sign of the integral reverses. For x², running from 3 to 0 gives −9, while the area is still 9.

### Where the tool stops

It deals with polynomials only. Negative or fractional powers, which also appear in the specification, cannot be entered as a coefficient list. Neither can exponential or logarithmic functions.

It measures the space between one curve and the horizontal axis. For the area enclosed by two graphs, first subtract one expression from the other and find where they meet, then use those points as your limits. There is no constant of integration to worry about here, but remember it whenever a question asks for an indefinite integral instead.
