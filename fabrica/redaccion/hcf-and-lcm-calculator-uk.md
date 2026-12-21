---
tema: calc-mcd-mcm-gb
titulo: Working out the HCF and LCM of a pair of numbers
h1: HCF and LCM Calculator with Prime Factorisation
titulo_seo: HCF and LCM Calculator: Prime Factorisation Included
descripcion: Work out the highest common factor and lowest common multiple of two whole numbers using Euclid's algorithm, with the prime factorisation of each number.
entradilla: Type in two whole numbers to see their HCF, their LCM and the prime factorisation of each, plus the Euclidean steps used.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Cancelling down a fraction, sharing sweets equally between groups, or finding when two buses next leave the station together all lean on the same pair of ideas: the highest common factor and the lowest common multiple. This calculator finds both and breaks each number into primes so you can see why the answers come out as they do.

### Two definitions

The **HCF** is the biggest whole number that divides exactly into both of your numbers. The **LCM** is the smallest number that both of them go into. If the HCF is 1, the numbers are coprime.

### Method: Euclid's algorithm

Rather than listing every factor, the calculator repeats a division: HCF(a, b) = HCF(b, a mod b). Divide, take the remainder, carry on with the previous divisor and that remainder, and stop when the remainder is 0. The final divisor is the HCF. The LCM comes from LCM(a, b) = a·b / HCF(a, b).

### Worked example: 12 and 18

Dividing 18 by 12 gives 1 with a remainder of 6. Dividing 12 by 6 leaves 0, so the **HCF is 6**. Multiply 12 by 18, divide that product by 6, and the **LCM is 36**.

The prime factorisation agrees: 12 = 2² · 3 and 18 = 2 · 3². The HCF uses the lowest power of each shared prime (2 · 3 = 6); the LCM uses the highest (2² · 3² = 36).

### Other pairs to try

- 48 and 180: HCF 12, LCM 720.
- 100 and 75: HCF 25, LCM 300.
- 8 and 12: HCF 4, LCM 24.
- 7 and 13, both prime: HCF 1, LCM 91.
- 15 and 15: HCF and LCM both 15.
- 1 and 9: HCF 1, LCM 9.

### What the calculator will not do

It works with whole numbers from 1 to 1,000,000, so zero, negative numbers and decimals are rejected. Take 1,000,000 and 999,999: being neighbours, they share nothing, which gives an HCF of 1 and an LCM of 999,999,000,000.

For three or more numbers, find the HCF of the first two, then pair that answer with the next number, and so on.

Use the tool to mark your own homework rather than replace it. Examiners reward the working, and seeing each remainder will help you show it.
