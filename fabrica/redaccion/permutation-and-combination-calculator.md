---
tema: calc-combinatoria-us
titulo: nPr vs. nCr: picking the right counting formula
h1: Permutation and Combination Calculator (nPr and nCr)
titulo_seo: Permutation and Combination Calculator: nPr, nCr, n!
descripcion: Find factorials, permutations and combinations, with or without repetition. See worked examples with cards and race finishes, plus when to use nPr or nCr.
entradilla: Enter n and k, pick what you want to count, and get the exact total along with the factorial expression behind it.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-21
---

Probability homework, fantasy drafts and password questions all start with the same job: counting how many outcomes are possible. This tool does the arithmetic. Your part is deciding what kind of outcome you are counting.

### Ask whether order matters

If swapping two picks creates a different result, you want a **permutation**. If it leaves you with the same group, you want a **combination**. The notation you see in class, nPr and nCr, matches these two:

- nPr = n!/(n − k)!, with the calculator's k playing the role of r
- nCr = n!/(k!·(n − k)!)

### Worked example: a poker hand

A standard deck has 52 cards and you are dealt 5. The order of the deal does not change your hand, and no card can show up twice, so choose "combinations" and enter n = 52 and k = 5. The answer is 2,598,960 possible hands. The chance of one particular hand is 1 over that number, which the page also displays.

Now switch to a race with 10 runners and three trophies. First, second and third are different prizes, so order counts: 10P3 = 720.

### When items can repeat

Some situations let you use the same choice again. A string of 8 switches, each either on or off, has 2^8 = 256 settings. That is a permutation with repetition, written n^k. Ordering 3 scoops from 4 flavors, where doubles are fine and stacking order is ignored, is a combination with repetition: (n + k − 1)!/(k!·(n − 1)!) gives 20.

### Factorials on their own

Choose "permutations" to get n!, the number of ways to line up every item. Five items can be arranged 120 ways. By definition 0! equals 1, which keeps the other formulas working at their edges.

### What you get on screen

Along with the total, you will see the expression that produced it, the number of digits, and a side-by-side table of all five counting methods for your n and k. That table is handy for checking a textbook answer: if your number matches a different row, you probably misread the question.

### Limits

Inputs must be whole numbers, zero or higher. Without repetition, k cannot exceed n. With repetition, n has to be at least 1. Very large inputs are rejected, and long results switch to scientific notation. The calculator does not handle extra conditions, such as two friends refusing to sit together. Break those problems into cases, count each one, then add or multiply as the situation requires.
