---
tema: calc-factores-primos-us
titulo: Breaking a whole number into primes, divisors and neighbors
h1: Prime Factorization Calculator with Divisors and Nearby Primes
titulo_seo: Prime Factorization Calculator: Factors, Divisors, Primes
descripcion: Enter a whole number to see its prime factorization, whether it is prime, how many divisors it has, their sum and the nearest primes on either side.
entradilla: Type a whole number and get its prime factors, the full list of divisors, the count and sum of those divisors, and the primes just before and after it.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Every whole number above 1 is either prime or can be built by multiplying primes together, and there is only one way to do it. This calculator finds that product for you. It then uses the result to work out several other facts at once: how many divisors the number has, what they add up to, and which primes sit just below and just above it.

### How the result is built

Write the number as p1 to the e1, times p2 to the e2, and so on, where each p is prime. Two quick formulas follow from that. The number of divisors is (e1 + 1) times (e2 + 1) and so on. The sum of divisors multiplies together 1 + p + p squared + ... up to p to the e for every prime in the product. A number is prime when it is at least 2 and its only divisors are 1 and itself.

### Worked example: 360

The calculator writes 360 as 2 × 2 × 2 × 3 × 3 × 5. That is 6 prime factors counted with repeats and 3 different primes. The exponents are 3, 2 and 1, so the number of divisors is 4 × 3 × 2, which is 24. The divisors add up to 1,170. The primes on either side are 359 and 367.

You can view the divisors yourself: 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 60, 72, 90, 120, 180 and 360.

### More cases to try

- **24** has 8 divisors adding up to 60. The neighboring primes are 23 and 29.
- **60** has 12 divisors with a sum of 168, and it sits between the primes 59 and 61.
- **97** is prime. Its divisors are just 1 and 97, which add up to 98, and the nearest primes are 89 and 101.
- **1001** is 7 × 11 × 13, with 8 divisors that sum to 1,344. The primes beside it are 997 and 1,009.
- **2** is the smallest prime, so there is no prime before it; the one after is 3.
- **1** is not prime. It has no prime factors, only itself as a divisor, so the sum is 1.

### Limits

- Only whole numbers are accepted, and 0 has no factorization.
- Very large inputs take longer, and beyond the range of exact whole-number arithmetic results cannot be trusted.
- The tool factors; it does not check whether a number is useful for any particular purpose, such as security.
- School standards in California ask students to tell prime from composite numbers and to write small numbers as products of primes. This page is for checking that kind of work.
