---
tema: calc-matrices-us
titulo: Does your matrix have an inverse? Check the determinant
h1: Matrix Determinant and Inverse Calculator for 2×2 and 3×3
titulo_seo: Matrix Determinant and Inverse Calculator: 2×2 and 3×3
descripcion: Find the determinant and inverse of a 2×2 or 3×3 matrix. Check algebra and precalculus homework, and see right away when a matrix cannot be inverted.
entradilla: Pick a size, fill in the entries, and get the determinant. When it is not zero, the inverse appears entry by entry.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

California's Common Core math standards tie two ideas together: a square matrix has a multiplicative inverse exactly when its determinant is nonzero. That single test saves a lot of wasted algebra, and it is the first thing this tool reports.

### The 2×2 shortcut

For rows (a11, a12) and (a21, a22):

**det(A) = a11·a22 − a12·a21**

To invert, swap the two entries on the main diagonal, flip the signs of the other two, and divide everything by the determinant.

Take rows (4, 7) and (2, 6). The determinant is 10.00. The inverse has rows (0.60, −0.70) and (−0.20, 0.40). You can confirm it by multiplying the original by the answer, which should give ones on the diagonal and zeros elsewhere.

### Scaling up to 3×3

The shortcut no longer works. Instead, build a cofactor for each position: cross out its row and column, take the 2×2 determinant that remains, and apply the checkerboard sign. Transpose that grid of cofactors to get the adjugate, then divide:

A⁻¹ = adj(A) / det(A)

Try rows (1, 2, 3), (0, 1, 4), and (5, 6, 0). The determinant comes out to 1.00, so dividing changes nothing. The inverse rows are (−24, 18, 5), (20, −15, −4), and (−5, 4, 1).

### A matrix that refuses

Enter rows (2, 4) and (1, 2). The first row is just double the second, so the determinant is 0.00 and no inverse exists. In a system of equations, that means you will not get a single unique solution: there may be none, or there may be infinitely many.

### Habits that catch mistakes

- Watch the order of subtraction; reversing it flips the sign of the determinant.
- Do not forget the transpose step on 3×3 problems.
- Keep fractions until the very end when working on paper.

### What the calculator leaves out

It handles only square matrices of size 2 or 3. It will not row reduce, multiply two different matrices, find eigenvalues, or show each intermediate step, so your teacher's "show your work" still applies. Answers are rounded to two decimal places. A repeating decimal will look approximate, and a determinant extremely close to zero deserves a second look by hand, because a small entry change can produce a wildly different inverse.
