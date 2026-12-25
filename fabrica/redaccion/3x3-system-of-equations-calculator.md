---
tema: calc-sistema-ecuaciones-3x3-us
titulo: Three equations, three unknowns, three possible endings
h1: 3x3 system of equations calculator with solution type
titulo_seo: 3x3 System of Equations Calculator: Solve for x, y, z
descripcion: Solve a 3x3 linear system with Gauss-Jordan elimination and see whether it has one solution, no solution or infinitely many, with a worked example for x, y, z.
entradilla: Type the twelve numbers of your system. You get x, y and z when they are uniquely determined, and a clear verdict when they are not.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### What goes into the boxes

Each row is one equation written as ax + by + cz = d. If a variable is missing from an equation, its coefficient is 0, not a blank you can skip. Move every constant to the right side before typing, and keep the signs attached to their terms.

### How elimination decides

The calculator runs Gauss-Jordan elimination: it swaps, scales and combines rows until the coefficient side is as simple as it can get. Along the way it compares two ranks, the rank of the coefficient matrix A and the rank of the augmented matrix that also includes the constants.

- Both ranks equal 3: exactly one solution.
- The augmented rank is larger: the equations contradict each other, so there is no solution.
- The ranks match but stay below 3: infinitely many solutions.

### A system worked by hand

Take x + y + z = 6, then 2x − y + z = 3, and x + 2y − z = 2. Subtract twice the first row from the second to get −3y − z = −9. Subtract the first from the third to get y − 2z = −4. The latter says y = 2z − 4; substituting it into the former leaves z = 3. Back up one step and y = 2, and the first equation then gives x = 1. Plugging all three into the original rows is the quickest way to confirm the answer.

### When there is no single answer

Consider x + y + z = 1 next to x + y + z = 2. The same left side cannot equal two different totals, so no choice of values works, whatever the third equation says.

The opposite case happens when an equation adds no new information. If your second and third rows are just the first one multiplied by 2 and by 3, the rank drops to 1 and two variables are free. The calculator then writes the solutions in terms of those free parameters instead of picking one at random.

### Limits to keep in mind

The tool handles linear systems of this size only. Terms such as xy, squares or roots are outside its reach. With decimal coefficients, a system that looks solvable may turn out to be dependent: rows built from 0.1, 0.2 and 0.3 can hide an exact relationship. If your coefficients come from rounded measurements, treat a nearly dependent system with caution, since a small change in the input can move x, y and z a lot.
