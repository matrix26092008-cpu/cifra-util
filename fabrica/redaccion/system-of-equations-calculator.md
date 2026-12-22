---
tema: calc-sistema-ecuaciones-2x2-us
titulo: Solving two equations at once: one answer, none or endless
h1: System of Equations Calculator: Two Variables, x and y
titulo_seo: System of Equations Calculator: Solve for x and y Fast
descripcion: Solve a system of two linear equations in two variables, or a single linear equation. See x and y, and learn when there is no solution or infinitely many.
entradilla: Type in the coefficients to get x and y, or a clear notice that the system has no solution or infinitely many of them.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

A solution to a system is an ordered pair that makes both equations true together. Graph the two lines and it is simply the point where they cross, which is why some systems have no answer at all.

### Get into standard form first

The calculator expects a1·x + b1·y = c1 and a2·x + b2·y = c2. If your homework gives slope-intercept form, move the x term to the left side before typing. A variable that does not appear gets a coefficient of zero.

### Cramer's rule in brief

Compute the determinant D = a1·b2 − a2·b1. When D is not zero, x = Dx/D and y = Dy/D.

Here is a run with 3x + 4y = 2 and 5x − 2y = 12. The determinant is 3·(−2) − 5·4 = **−26**. Swapping the constants into the x column gives Dx = −52; putting them in the y column gives Dy = 26. Dividing each by D yields **x = 2** and **y = −1**.

To check, plug the pair into both originals. An answer that works in only one equation is not a solution of the system.

### A zero determinant

Cramer's rule cannot divide by zero, so the tool looks at the constants to decide which of two things is happening:

- **Inconsistent system:** x + y = 1 and 2x + 2y = 5 are parallel lines that never meet, so there is no solution.
- **Dependent system:** x + y = 1 and 2x + 2y = 2 are one line written twice, so every point on it works.

### Single linear equations

Switch modes to solve a·x + b = c. For 2x + 3 = 11, x = 4. If a is zero, the variable drops out: 0x + 5 = 5 holds for every number, while 0x + 5 = 7 holds for none.

### What it will not do

- Handle squared terms, products such as xy, or three variables.
- Simplify parentheses for you; distribute and combine like terms beforehand.
- Show substitution or elimination steps, which many classes require in writing.
- Keep repeating decimals exact. Entering a rounded value gives a rounded pair.

A practical tip for word problems, such as mixing two grades of coffee priced per pound: define what x and y stand for before writing anything, and make sure both equations use matching units. A negative number of pounds means the setup needs another look.
