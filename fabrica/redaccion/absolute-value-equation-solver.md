---
tema: calc-valor-absoluto-us
titulo: Reading |ax + b| as a distance on the number line
h1: Absolute value equation and inequality solver
titulo_seo: Absolute Value Equation and Inequality Solver with Steps
descripcion: Solve |ax + b| = c, |ax + b| < c or |ax + b| > c. See the two cases, the center and radius, the interval form, and what a negative right side means.
entradilla: Enter a, b, and c, pick the sign, and get the solution set of an absolute value equation or inequality.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---
An absolute value measures how far a quantity is from zero, so it never goes negative. That single idea explains every answer this tool returns. When you write |ax + b| = c, you are asking which inputs put ax + b exactly c units away from zero, on either side.

### Split it into two cases

For c greater than or equal to 0, the equation becomes two ordinary linear ones: ax + b = c or ax + b = −c. Inequalities split in their own way:

- |ax + b| < c means −c < ax + b < c, one connected segment.
- |ax + b| > c means ax + b < −c **or** ax + b > c, two rays pointing away from each other.

There is also a shortcut through geometry. The solutions are arranged around the center −b/a, and the radius is c/|a|.

### Worked example: |2x − 3| = 5

The first case, 2x − 3 = 5, gives x = 4. The second, 2x − 3 = −5, gives x = −1. The center sits at 1.5 and the radius is 2.5, so you can check both answers by stepping that far left and right from the middle.

Switch the sign to ≤ and the same numbers describe the closed interval from −1 to 4, endpoints included. Those two points solved the equation, which is why the brackets are square.

### When a is negative

Try |−3x + 6| > 9. The solver returns x < −1 or x > 5, with both endpoints left out. Dividing by a negative coefficient flips the direction of an inequality, and that step is where hand work most often goes wrong.

### Cases that look odd

A negative c changes everything. |2x + 1| < −2 has no solution, since a distance cannot fall below a negative number. |2x + 1| > −2, on the other hand, is true for every real number.

Zero on the right side is special too. |4x − 2| = 0 has just one solution, 0.5. For |x − 3| > 0 the answer is every real number except 3, while |x − 3| < 0 is empty.

### What it does not cover

The tool handles one absolute value of a linear expression compared with a constant. It will not solve equations with two absolute values, a variable on the right side, or a squared term inside the bars. For those, you need to break the number line into regions yourself and test each one.
