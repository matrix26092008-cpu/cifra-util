---
tema: calc-probabilidad-laplace-us
titulo: And, or, neither: combining two independent events
h1: Probability calculator for two independent events
titulo_seo: Two-Event Probability Calculator: A and B, A or B, Not A
descripcion: Enter favorable and possible outcomes for two independent events and get complements, the chance of both and the chance of either, with worked cases.
entradilla: Type the favorable and possible outcomes for A and for B to see the chance of both, at least one, or neither.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

When all outcomes are equally likely, the probability of an event is a simple count: favorable outcomes divided by possible outcomes. Do that twice, once for each event, and a few rules give you everything else.

### The rules the tool applies

- **Complement**: P(not A) = 1 − P(A).
- **Intersection**: P(A and B) = P(A) × P(B), valid for independent events.
- **Union**: P(A or B) = P(A) + P(B) − P(A and B).

The subtraction in the union rule matters. Outcomes where both happen are counted once inside P(A) and again inside P(B), so one copy has to come out.

### Example with two dice

Roll two number cubes. Let A be "the first shows a 4" and B "the second shows a 4". Each has 1 favorable outcome out of 6. Choosing "or" gives **30.56%**, while the chance of both is only 2.78%.

Notice that 30.56% is a bit less than the sum of the two single chances. The gap is exactly that overlap.

### Another case: marbles in two bags

Suppose bag one has 4 red marbles among 40 and bag two has 10 blue among 40. The chance of drawing at least one of the wanted colors, one draw per bag, is 32.50%. Both together happen 2.50% of the time, and missing red in the first bag has a 90.00% chance.

### Check the assumption first

Independence means that knowing whether A happened does not change the odds of B. Drawing two cards from one deck without putting the first back breaks it, and so do two traits read from the same single draw. In those cases you need a conditional probability, which this calculator does not compute.

The inputs are counts, so they only make sense when every outcome has the same chance. A weighted spinner or a bent coin does not qualify.

Impossible and certain events behave sensibly: with 0 favorable outcomes for A, the union is just P(B), for example 50.00% when B is 3 out of 6.
