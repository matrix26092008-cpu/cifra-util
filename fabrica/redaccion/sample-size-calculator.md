---
tema: calc-tamano-muestra-en-us
titulo: How many responses does your survey need?
h1: Sample Size Calculator for Proportions and Means
titulo_seo: Sample Size Calculator for Surveys: Margin of Error
descripcion: Set the confidence level and margin of error to find the sample size for a proportion or a mean, with the finite population correction when N is known.
entradilla: Choose how precise your estimate must be, and see how many observations that takes.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Before collecting data, decide two things: how confident you want to be and how wide an error you can live with. Those choices, plus a guess about variability, set the sample size.

### Two starting formulas

- For a proportion: **n₀ = z² × p(1 − p) ÷ e²**
- For a mean: **n₀ = z² × σ² ÷ e²**

The z value reflects confidence; it is about 1.96 at 95% and 2.58 at 99%. The result is rounded up to a whole person or item.

### Shrinking for a small population

When the group you sample from has a known size N, apply

**n = n₀ ÷ (1 + (n₀ − 1) ÷ N)**

Take a poll at 95% confidence, p = 50% and a margin of 5 points. An unlimited population calls for 385 answers. In a town group of 1,000, the requirement drops to 278. With only 10 members, you simply need all 10.

### Averages instead of percentages

To estimate a mean with σ = 15 and a margin of 2 units at 99% confidence, you need 374 observations, or 315 if the population holds 2,000. A looser goal is far cheaper: σ = 20 with a margin of 10 at 95% needs only 16.

### Picking inputs

If you have no prior idea of the proportion, enter 50%. The product p(1 − p) peaks there, so the sample errs on the safe side. For σ, use a pilot study or earlier records. Remember that the margin is squared in the denominator: cutting it in half roughly quadruples the sample.

### What the number cannot fix

The formulas assume a simple random sample. A large batch of volunteers from your own social feed can still be badly skewed. The count also refers to completed responses, so invite more people than that to cover refusals and dropouts.

Subgroups deserve their own planning. A total that works for the whole population may leave only a handful of people in one age band, too few to support conclusions about that band.
