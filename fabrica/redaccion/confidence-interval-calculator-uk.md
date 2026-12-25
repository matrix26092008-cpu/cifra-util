---
tema: calc-intervalo-confianza-uk
titulo: Confidence intervals for A level statistics, step by step
h1: Confidence interval calculator: A level statistics checker
titulo_seo: Confidence Interval Calculator: A Level Statistics Check
descripcion: Check A level statistics work: z intervals for a mean with known variance and Wald or Wilson intervals for a proportion, with limits clearly explained.
entradilla: Enter your summary statistics and confidence level to see the half-width and both ends of the interval.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### What you need to type in

For a mean: the sample mean, the population standard deviation σ, the sample size n and the level. For a proportion: the number of successes, the number of trials, the level and the method. Note that σ is the standard deviation, so take the square root first if a question quotes the variance.

### A negative mean at 99%

Four readings average −3 and σ equals 2. The standard error is 2/√4 = 1, so the half-width is simply the z value: **2.58**. The limits are −5.58 and −0.42. Both are below zero, which in a two-tailed setting suggests that zero is not a plausible value for the population mean at this level.

### Sample size and width

The half-width shrinks with √n, not with n. Collecting four times as much data only halves it. That is worth remembering when a question asks how large a sample must be to reach a given precision: rearrange the margin formula for n and round upwards.

### Proportions

With 50 successes from 100 trials, the Wilson method gives an interval from 0.40 to 0.60. With no successes in 10 trials it gives 0.00 to 0.28, while the Wald approximation collapses to a single point at zero. The latter is plainly unhelpful and shows why a normal approximation needs enough successes and failures.

### Wording for full marks

Say that you are, for instance, 95% confident that the interval contains the population mean, in the sense that the procedure succeeds that often in the long run. Avoid saying that the parameter moves around or that 95% of the data lie inside.

### Boundaries of the tool

It does not produce t intervals for an unknown variance with a small normal sample, nor intervals for a difference between two groups. It assumes a random sample with independent observations. For a mean, either the population should be roughly normal or n should be large enough for the central limit theorem to apply.
