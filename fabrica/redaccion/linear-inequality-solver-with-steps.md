---
tema: calc-inecuacion-primer-grado-us
titulo: Solving for x when it appears on both sides
h1: Linear inequality solver with steps and interval notation
titulo_seo: Linear Inequality Solver with Steps: x on Both Sides
descripcion: Solve inequalities like 3x + 2 < x + 8 step by step, see when the sign flips, and get the answer as an interval, all real numbers or no solution at all.
entradilla: Type the four coefficients and choose the inequality symbol. The solver moves the x terms together, divides, and tells you whether the symbol reverses.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Algebra students usually handle equations comfortably and then stumble on one extra rule. An inequality is solved almost the same way, except that dividing by a negative number turns the symbol around.

### The general pattern

Start with ax + b < cx + d. Subtract cx and b from both sides to reach (a − c)x < d − b, then divide by a − c. If that number is positive, the symbol stays. If it is negative, it flips.

### Two walkthroughs

**No flip.** Solve 3x + 2 < x + 8. Moving terms gives 2x < 6. Divide by 2, which is positive, so x < 3. In interval notation that is (−∞, 3), with an open end because 3 itself is excluded.

**With a flip.** Solve x + 5 ≤ 4x − 1. Now the terms give -3x ≤ -6. Dividing by -3 reverses the symbol, and the answer becomes x ≥ 2, or [2, ∞). The bracket shows that 2 counts.

A quick test protects you here: pick a number inside your interval and substitute it into the original statement. Using 3 in the second problem gives 8 on the left and 11 on the right, and 8 ≤ 11 is true. Try 0 and you get 5 ≤ -1, which is false, as expected.

### When x disappears

If a equals c, the variable cancels and only a comparison of constants remains. For 2x + 1 < 2x + 5 you are left with 1 < 5, always true, so every real number works. For 2x + 5 < 2x + 1 the leftover claim 5 < 1 is false and the solution set is empty. Watch the symbol in borderline cases: x + 3 ≤ x + 3 holds for all x, while x + 3 < x + 3 never does.

### What to type

Decimals are fine. With 0.5x + 1 > 0.2x + 1.9 the result is x > 3. A missing x term is entered as zero, so 4 < 2x becomes a = 0, b = 4, c = 2, d = 0 and solves to x > 2.

The solver works with one linear variable only. Compound statements such as two conditions joined by "and" need to be solved one at a time and then intersected by hand. Expressions with parentheses should be expanded before you read off the coefficients, and anything containing x squared belongs to a different method.
