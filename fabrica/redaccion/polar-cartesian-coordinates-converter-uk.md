---
tema: calc-coordenadas-polares-gb
titulo: Polar and Cartesian form for A level further maths
h1: Polar and Cartesian coordinates converter for A level
titulo_seo: Polar and Cartesian Coordinates Converter for A Level
descripcion: Convert Cartesian points to polar coordinates and polar points back again, with angles in degrees or radians, to check A level further maths working.
entradilla: Check your r and θ, or your x and y, and see the angle expressed in more than one way.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A point can be pinned down by how far along and how far up it is, or by how far from the pole it lies and in which direction. Further mathematics students need to swap between the two descriptions without losing a sign along the way.

### The relationships

From Cartesian to polar: r = √(x² + y²) and θ = atan2(y, x).

From polar to Cartesian: x = r cos θ and y = r sin θ.

The function atan2 matters. Simply typing inverse tan of y/x into a calculator cannot tell opposite quadrants apart, because the two signs cancel in the division.

### Quadrant check

Take the point (−1, 1). The quotient y/x is −1, and inverse tan would suggest −45 degrees, which points into the fourth quadrant. The point is actually in the second, and the converter gives r = 1.41 with θ = **135.00 degrees**, or 2.36 radians.

The familiar (3, 4) sits in the first quadrant: r = 5.00, θ = 53.13 degrees, about 0.93 radians.

### How the angle is reported

The principal value runs from just above −180 up to and including 180 degrees. A second figure gives the same direction measured anticlockwise from 0, staying short of a full turn. For (0, −2) you will see −90.00 and also 270.00. For (−5, 0) the principal angle is 180.00, not its negative.

If your mark scheme expects 0 ≤ θ < 2π, use the second figure; if it expects −π < θ ≤ π, use the first.

### Going back to x and y

Enter r and θ and pick the angle unit. With r = 2 and θ = 60 degrees you get x = 1.00 and y = 1.73. With r = 10 and θ = −45 degrees you get x = 7.07 and y = −7.07. In radian mode, r = 4 with θ equal to pi lands on x = −4.00, y = 0.00.

### Limits to keep in mind

The pole itself has no defined direction. The tool shows 0 for θ at the origin as a convention and flags the case. It also requires r to be zero or positive; some textbooks plot negative r in the opposite direction, so add half a turn to θ yourself before entering such a point.

Answers are rounded decimals. Where a question asks for an exact value, such as a surd for r or a multiple of pi for θ, use the output only to confirm your own exact working.
