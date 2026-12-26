---
tema: calc-posicion-relativa-rectas-en-gb
titulo: Where do two straight lines meet, if they meet at all?
h1: Straight line intersection calculator: crossing point and angle
titulo_seo: Straight Line Intersection Calculator with the Angle
descripcion: Find where two straight lines cross, or whether they are parallel or identical, from equations of the form ax + by + c = 0, with the angle between them.
entradilla: Type in a, b and c for each line. The calculator tells you how the two lines are arranged and, when they cross once, gives the point and the angle.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Finding the intersection of two lines is the same task as solving a pair of linear simultaneous equations. A sketch gives a rough idea; algebra gives the exact coordinates.

### Set the equations up first

Both lines need to be written as ax + by + c = 0. So y = x − 2 becomes x − y − 2 = 0, and the horizontal line y = 0 has a = 0, b = 1 and c = 0.

### Those two lines, worked through

The key quantity is **det = a₁b₂ − a₂b₁**. With y = 0 as the first line and x − y − 2 = 0 as the second, det equals −1.

Since it is not zero, there is exactly one crossing point, found from:

- x = (b₁c₂ − b₂c₁)/det
- y = (a₂c₁ − a₁c₂)/det

The result is x = 2 and y = 0: the sloping line meets the horizontal axis at 2. The angle between them follows from tan θ = |det|/|a₁a₂ + b₁b₂| and is 45°.

### When det is zero

A zero value means the two lines have the same gradient, or are both vertical. Two outcomes remain.

**Parallel:** x + 2y − 4 = 0 and 2x + 4y + 6 = 0. The x and y terms are in proportion, the constants are not, so the lines never touch.

**Identical:** x − 3y + 2 = 0 and −2x + 6y − 4 = 0. Every term of the second is −2 times the first, so you have one line written twice.

### Perpendicular pairs

If a₁a₂ + b₁b₂ comes to zero, the fraction for tan θ has no value, and that signals a right angle. The lines 3x − 4y + 5 = 0 and 4x + 3y − 10 = 0 are like this, crossing at (1, 2) at 90°.

### Limits worth knowing

Only straight lines in a flat plane are covered. Curves, such as a line meeting a parabola or a circle, need substitution and may have two solutions.

Each line must have a non-zero a or b. Watch your signs when moving terms across the equals sign, because one slip in c shifts the whole line while leaving its direction untouched. If you enter rounded decimals, a pair that is very nearly parallel may be reported with a crossing point far from the origin, or as not crossing.
