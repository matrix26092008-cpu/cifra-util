---
tema: calc-distribucion-binomial-us
titulo: Coin flips, free throws and other yes-or-no trials
h1: Binomial Probability Calculator with Cumulative Results
titulo_seo: Binomial Probability Calculator: Exact and Cumulative
descripcion: Binomial probability calculator for AP Statistics and homework: get P(X = k), at most k, at least k, the mean, variance and standard deviation with a bar chart.
entradilla: Type the number of trials, the chance of success on each one and the count you care about. You get the exact probability plus both running totals.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-22
---

How likely is it to land exactly five heads in ten tosses of a fair coin? Many people guess "half the time," since five is the expected count. The real answer is about **0.25**. This calculator is built to catch that kind of gap between intuition and arithmetic.

### When the model fits

Check four things before you trust the output:

- The number of trials, n, is set in advance.
- Each trial ends in success or failure, nothing in between.
- The probability of success, p, stays the same throughout.
- One trial has no influence on the next.

### The formula in plain words

P(X = k) = C(n, k)·p^k·(1 − p)^(n − k). The first factor, read "n choose k," counts the different orders in which the successes can show up. The other two give the probability of any single one of those orders. Multiply, and you have the chance of exactly k.

The expected value is n·p. The variance is n·p·(1 − p), and its square root is the standard deviation.

### The coin example, start to finish

Enter n = 10, p = 0.5 and k = 5. The exact probability comes back near 0.25. "At most 5" is about 0.62, and so is "at least 5," because a fair coin makes the distribution symmetric. The mean is 5.00, the variance 2.50 and the standard deviation about 1.58.

Notice that the two cumulative figures add up to more than 1. That is not an error: both include the outcome k = 5. For "fewer than 5," enter k = 4 and read the "at most" line. For "more than 5," enter k = 6 and read "at least."

### Reading the chart

Each bar is one possible number of successes, with your k highlighted. A tall highlighted bar means a common outcome; a sliver out in the tail means something you would rarely see. When n is large, the chart narrows to the region around the mean so the bars stay readable.

### Limits

Trials must be a whole number and k cannot exceed n. Enter p as a decimal between 0 and 1, not as a percentage; three chances in ten goes in as 0.3. Drawing cards without replacement breaks the fixed-probability rule, and a shooter who gets hot or cold breaks independence. In those cases the numbers will look precise and still describe the wrong experiment. Very small probabilities appear in scientific notation instead of a long string of zeros.
