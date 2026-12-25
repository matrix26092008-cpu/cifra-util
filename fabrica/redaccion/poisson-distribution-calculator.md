---
tema: calc-distribucion-poisson-en-us
titulo: Counting random events with one number, lambda
h1: Poisson Distribution Calculator: Exact and Cumulative Odds
titulo_seo: Poisson Distribution Calculator with Cumulative Values
descripcion: Enter the average rate and a count to get the Poisson probability of exactly, at most, at least or more than k events, plus mean and standard deviation.
entradilla: If events arrive at a steady average rate, this tool tells you how likely each count is in one interval.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Calls reaching a help desk in an hour, typos on a page, flaws along a roll of fabric: each is a count of events inside a fixed window. The Poisson model describes such counts using a single input, the average number λ.

### The formula

**P(X = k) = e^(−λ) × λ^k ÷ k!**

The variable k is the count you are asking about. Both the mean and the variance equal λ, so the standard deviation is its square root.

### Reading the four answers

Suppose a shop averages 2 returns per day and you want to know about 3.

- **Exactly 3:** 0.18.
- **3 or fewer:** 0.86.
- **3 or more:** 0.32.
- **Standard deviation:** 1.41 returns.

Notice that the second and third figures add to more than 1. That is not a mistake: both include the case of exactly 3. Choosing the wrong inequality is the most common slip with these problems, so translate the wording first. "No more than" means at most; "at least" includes the value itself; "more than" excludes it.

### Zero and its complement

With an average of 4, the chance of seeing nothing at all is only 0.02, while the chance of more than zero is 0.98. Asking for "at least one" event is often easiest to solve this way, by subtracting the empty case from 1.

### Larger averages

The spread grows more slowly than the mean. At λ = 100, the standard deviation is 10, and the probability of hitting exactly 100 is just 0.04, because the total probability is shared among many nearby counts.

### Before you trust the result

The model assumes events occur independently, at a constant rate, and not in bunches. A restaurant with a lunch rush breaks the constant-rate condition across a whole day, although a single narrow time slot may fit better. If your data show a variance far from the mean, consider a different distribution.

Make sure λ and k refer to the same interval. A weekly average cannot answer a question about one day until you rescale it.
