---
tema: calc-distribucion-poisson-en-gb
titulo: Poisson probabilities for A level Statistics
h1: Poisson probability calculator for A level statistics
titulo_seo: Poisson Probability Calculator for A Level Statistics
descripcion: Check A level homework on the Poisson model: find P(X = k), cumulative and upper-tail probabilities, the mean and variance from a single rate λ.
entradilla: Set λ and k to see the point probability alongside the tail values that exam questions tend to ask for.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

When a question says that something happens "randomly, at a constant average rate", it is usually inviting you to write X ~ Po(λ). This page evaluates that distribution so you can check your working.

### Point probability

**P(X = k) = e^(−λ) λ^k / k!**

Take λ = 5 and k = 5. The probability of exactly five occurrences is 0.18, even though five is the average, and the probability of five or fewer is 0.62.

### Turning words into inequalities

Set λ = 1 and k = 1 to see how four phrasings differ:

- exactly one, P(X = 1): 0.37
- at most one, P(X ≤ 1): 0.74
- at least one, P(X ≥ 1): 0.63
- more than one, P(X > 1): 0.26

Tables and many calculator functions give the cumulative form P(X ≤ k). To get an upper tail from them, subtract from 1, taking care over which value you stop at. For P(X ≥ k) you remove everything up to k − 1; for P(X > k) you remove everything up to k.

### Rare events

With a small rate such as 0.5, two events in one interval are unusual: the exact value is 0.08, and reaching two or more has probability 0.09. Seeing no more than two is almost certain, at 0.99.

### Mean, variance and the modelling assumptions

For this distribution E(X) = V(X) = λ. An exam may ask you to use that equality to judge whether the model suits a set of data: a sample mean and sample variance that are close support it, while a large gap counts against it.

You should also justify the conditions in context. Occurrences need to be independent and singly spaced, and the average rate must not drift during the period studied.

If the interval in the question differs from the one used to quote the rate, scale λ in proportion before entering it. The calculator cannot know whether your figure refers to a minute, a page or a mile, and it will not flag an unsuitable model. State your distribution and parameter in your answer, then quote the probability to the accuracy requested.
