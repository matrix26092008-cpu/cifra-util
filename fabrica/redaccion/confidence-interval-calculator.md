---
tema: calc-intervalo-confianza-us
titulo: How wide is your estimate? Intervals for means and proportions
h1: Confidence interval calculator for a mean or a proportion
titulo_seo: Confidence Interval Calculator for Means and Proportions
descripcion: Find the margin of error and confidence interval for a mean with known sigma or for a sample proportion, comparing Wald and Wilson methods with examples.
entradilla: A sample gives one number; a confidence interval shows the range of values that number could reasonably stand for.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### The recipe

Every interval here is built as estimate plus or minus margin. For a mean with a known population standard deviation σ, the margin is z × σ/√n. For a proportion, the basic Wald margin is z × √(p̂(1 − p̂)/n). The multiplier z grows with the confidence level, so asking for more certainty costs you width.

### A mean, worked through

Suppose a sample of 100 has an average of 50 and σ is 10. At 95% confidence the z value is 1.96, the standard error is 1, and the margin is **1.96**. The interval runs from 48.04 to 51.96.

With 36 observations, mean 100, σ of 15 and 90% confidence, the margin is 4.11, giving 95.89 to 104.11.

### A poll or a success rate

If 540 out of 1,000 respondents say yes, the Wald method gives a margin of about 0.03 and an interval from 0.51 to 0.57.

### When Wald breaks down

Zero successes in 10 trials exposes a weakness: the Wald formula returns an interval from 0.00 to 0.00, as if the matter were settled. The Wilson method, which the calculator also offers, gives 0.00 to 0.28. Prefer Wilson for small samples or proportions close to 0 or 1.

### Reading the result correctly

A 95% level describes the method: over many repeated samples, about that share of the intervals would capture the true value. It is not the probability that this particular interval contains it, and it says nothing about where individual data points fall.

### What the formulas assume

The sample should be random and the observations independent. The mean version treats σ as known; if you only have the sample standard deviation, a t interval is usually the right tool, and this page does not compute it. No formula repairs a biased sample, a leading question or people who chose not to answer.
