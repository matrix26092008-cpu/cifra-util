---
tema: calc-posicion-relativa-rectas-en-us
titulo: Do the lines cross, run parallel, or overlap?
h1: Intersection of two lines calculator with angle
titulo_seo: Intersection of Two Lines Calculator: Point and Angle
descripcion: Enter two lines as ax + by + c = 0 to learn if they cross, are parallel or coincide, and get the intersection point and the angle formed between them.
entradilla: One determinant settles the first question; a few more products locate the point.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A pair of linear equations can have one solution, none, or endlessly many. On a graph, those cases look like crossing lines, parallel lines, and one line drawn on top of itself.

### Set up the equations

Write both as ax + by + c = 0. Watch the constant: x + y = 5 becomes x + y − 5 = 0, so c is −5, not 5.

### The formulas

- det = a₁b₂ − a₂b₁
- x = (b₁c₂ − b₂c₁) / det
- y = (a₂c₁ − a₁c₂) / det
- tan θ = |det| / |a₁a₂ + b₁b₂|

A nonzero determinant guarantees a single crossing. If it is zero, the lines have the same direction, and the constants decide whether they are distinct or identical.

### Worked case

Take 2x − y − 1 = 0 and x + y − 5 = 0. The determinant is 3.00, so there is one solution: x = 2.00 and y = 3.00. The lines meet at an angle of 71.57 degrees. Plug the point back into both equations to confirm that each side equals zero.

### Perpendicular pairs

For 3x − 4y + 5 = 0 and 4x + 3y − 10 = 0, the determinant is 25.00, the point is (1.00, 2.00), and the angle is 90.00 degrees. The sum a₁a₂ + b₁b₂ equals zero there, which is why the tangent has no defined value and the angle is taken as a right angle.

### No single point

The lines x + 2y − 4 = 0 and 2x + 4y + 6 = 0 never touch: det is 0.00 and the constants do not scale the same way. By contrast, x − 3y + 2 = 0 and −2x + 6y − 4 = 0 are one line, since the second equation is the first multiplied by −2. Both situations show an angle of 0.00, so read the position verdict, not just the number.

### Limits

The tool handles two straight lines in a plane. It does not solve three-equation systems, curves, or segments with endpoints, so a crossing it reports may fall beyond the piece you actually drew. An equation with a and b both zero does not describe a line at all. Very nearly parallel lines can intersect far from the origin, where small rounding in your coefficients shifts the point noticeably. Keep exact fractions in your handwritten work whenever you can.
