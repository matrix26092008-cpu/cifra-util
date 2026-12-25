---
tema: calc-sistema-ecuaciones-3x3-uk
titulo: Three equations, three unknowns: one, none or many
h1: Simultaneous equations calculator for x, y and z
titulo_seo: 3 Simultaneous Equations Calculator: Solve x, y and z
descripcion: Enter the coefficients of three linear equations to find x, y and z, or learn that there is no solution or infinitely many, using exact fractions.
entradilla: A companion for Further Mathematics: type each equation as a x + b y + c z = d and see which of three outcomes you have.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Setting up

Rearrange each equation so the unknowns are on the left and the constant on the right. A term that is absent gets a coefficient of 0, and a minus sign belongs to the number that follows it.

The calculator reduces the augmented matrix by Gauss-Jordan elimination and compares two ranks: that of the coefficients and that of the whole augmented matrix.

### A system with one solution

Take 2x + y − z = 8, −3x − y + 2z = −11 and −2x + y + 2z = −3. The determinant is −1, not zero, so exactly one point satisfies all three: x = 2, y = 3, z = −1. Geometrically, three planes meet at a single point.

Substituting back into the first equation gives 4 + 3 + 1 = 8, a check worth doing by hand.

### When the planes never share a point

With x + y + z = 1, x + y + z = 2 and x − y = 0, the first two planes are parallel. The ranks are 2 and 3, and the unequal values signal an inconsistent system.

### When there are infinitely many

Consider x + y + z = 3, x − y + z = 1 and 2x + 2z = 4. The third equation is just the sum of the other two. The rank is 2, leaving one free parameter, so the solutions lie on a line.

If all three equations are multiples of x + y + z = 1, the rank drops to 1 and two parameters are needed: the solutions fill a plane.

### Accuracy and scope

Decimals are converted into exact fractions before elimination, which matters for near-dependent systems. Coefficients from 0.1 up to 0.9 in a regular pattern, with constants 0.6, 1.5 and 2.4, are correctly reported as having infinitely many solutions rather than a misleading single one.

Type fractions such as a third as accurately as you can, or better, multiply the equation through first, because a shortened decimal is not the same number. The tool is limited to three linear equations in three unknowns; products like xy or squared terms are outside its reach.
