---
tema: calc-distancia-punto-recta-gb
titulo: Shortest distance from a point to a straight line
h1: Point to line distance calculator with foot of perpendicular
titulo_seo: Perpendicular distance from a point to a line calculator
descripcion: Find the perpendicular distance from a point to the line ax + by + c = 0 and the coordinates of the foot of the perpendicular, with a clear worked example.
entradilla: Type in the line and the point to see how far apart they are and where the perpendicular meets the line.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Of all the segments you could draw from a point to a straight line, the shortest one meets it at a right angle. Its length is what A level further mathematics calls the perpendicular distance.

### What to enter

Put the line in the form ax + by + c = 0, then give the point as (x0, y0). The calculator uses:

**d = |a·x0 + b·y0 + c| / √(a² + b²)**

It also locates the foot of the perpendicular, H = (x0 − a·t, y0 − b·t), where t is the same expression divided by a² + b², without the modulus sign.

### A tidy example

Take the line 3x + 4y − 5 = 0 and the point (4, 7).

1. Substituting the point gives 35.
2. The length of the normal vector (3, 4) is 5.
3. So d = 35 ÷ 5 = **7.00 units**.
4. Here t equals 1.40, which places the foot at (−0.20, 1.40).

A useful check is that H must satisfy the original equation and that the segment to it runs parallel to the normal.

### When the answer is a surd

For x − y = 0 and the point (0, 2), substitution gives −2 and the normal has length about 1.41. The distance is 1.41 to two decimal places, and the foot is (1, 1). In an exam you would normally leave this as √2 rather than round it.

### Rearranging first

An equation given as y = mx + k must be moved onto one side before you read off a, b and c. Keep the signs with their numbers: in x − y = 0, b is −1, not 1. Multiplying the whole equation by a constant changes the substituted value and the normal length together, so the distance stays the same.

### Scope

The tool works in two dimensions with equal scales on both axes. It does not handle a point and a line in three dimensions, the distance to a plane, or the gap between skew lines, all of which need vector methods. At least one of a and b must be non-zero. If the result is 0.00, check whether your point actually lies on the line: (1, 2) does so for 2x + y − 4 = 0.
