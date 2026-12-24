---
tema: calc-matrices-uk
titulo: Singular or non-singular? Matrices for Further Maths
h1: Matrix Inverse and Determinant Calculator (2×2 and 3×3)
titulo_seo: Matrix Inverse and Determinant Calculator for A Level
descripcion: Work out determinants and inverses of 2×2 and 3×3 matrices. A quick way to check A level further maths answers and to spot singular matrices at once.
entradilla: Enter the elements of a square matrix to see its determinant and, provided it is non-singular, its inverse.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

A level further mathematics asks students to calculate determinants of 2×2 and 3×3 matrices and to use the inverses of non-singular ones. Both jobs are mechanical, which is exactly why a stray minus sign can ruin an otherwise sound answer. Use this page to check your arithmetic once you have had a go yourself.

### Two by two

With top row a11, a12 and bottom row a21, a22, the determinant is a11·a22 − a12·a21. If it is zero, the matrix is **singular** and you can stop there. Otherwise, exchange a11 with a22, negate the other two elements and divide by the determinant.

For the matrix with rows (1, 2) and (3, 4), the determinant is −2.00 and the inverse has rows (−2, 1) and (1.50, −0.50).

### Three by three

Here you need minors and cofactors. Delete the row and column of an element, evaluate what is left as a small determinant, then attach the alternating sign. Once all nine cofactors are written down, transpose them and divide by det(A).

Consider rows (2, 1, 1), (1, 3, 2) and (1, 0, 0). Expanding along the bottom row is sensible, since two of its entries vanish. The determinant is −1.00, and the inverse reads (0, 0, 1), (−2, 1, 3), (3, −1, −5), row by row.

### A geometric way to read the answer

The absolute value of a determinant is the factor by which the transformation scales area (for 2×2) or volume (for 3×3). A negative sign tells you that orientation has been reversed. A value of zero means space has been flattened, so there is no way back and therefore no inverse.

The rows 1, 2, 3, then 4, 5, 6, then 7, 8, 9 show this well: the determinant is 0.00 because the three rows are linearly dependent.

### Where it stops

Only sizes 2 and 3 are covered. The tool does not find eigenvalues, solve simultaneous equations line by line or accept an unknown constant such as k, a favourite in exam questions. For those, set the determinant equal to zero on paper and solve for the constant yourself. Displayed values are rounded to two decimal places, whereas mark schemes often expect exact fractions, so write your final inverse as one over the determinant multiplied by an integer matrix where you can.
