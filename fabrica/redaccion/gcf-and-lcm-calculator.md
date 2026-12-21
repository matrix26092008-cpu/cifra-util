---
tema: calc-mcd-mcm-us
titulo: GCF and LCM of two whole numbers, step by step
h1: GCF and LCM Calculator: Common Factor and Common Multiple
titulo_seo: GCF and LCM Calculator with Prime Factorization Steps
descripcion: Find the greatest common factor and least common multiple of two whole numbers with Euclid's algorithm, and see the prime factorization of each number.
entradilla: Enter two whole numbers and get their GCF, their LCM and the prime factors of each, along with the Euclidean steps behind the answer.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

If you have ever simplified a fraction, split a pile of items into equal teams, or tried to figure out when two repeating schedules line up, you were already using the greatest common factor and the least common multiple. This calculator gives you both at once, and it shows what each number is made of.

### What the two answers mean

The **GCF** is the largest whole number that divides both inputs with nothing left over. The **LCM** is the smallest positive number that both inputs divide into evenly. When the GCF equals 1, the numbers are called relatively prime.

### How the tool finds the answer

Listing every factor works for small numbers but gets slow fast. Instead, the tool runs Euclid's algorithm: GCF(a, b) = GCF(b, a mod b). Divide, keep the remainder, swap, and repeat until the remainder is 0. The last divisor is the GCF. The LCM then follows from LCM(a, b) = a·b / GCF(a, b).

### Worked example: 48 and 180

Divide 180 by 48 and you get 3 with a remainder of 36. Next, 48 divided by 36 leaves 12. Then 36 divided by 12 leaves 0, so the **GCF is 12**. Multiply 48 by 180, divide by 12, and the **LCM is 720**.

Prime factors tell the same story: 48 = 2⁴ · 3 and 180 = 2² · 3² · 5. Take each prime at its lowest power for the GCF (2² · 3 = 12) and at its highest power for the LCM (2⁴ · 3² · 5 = 720).

### More pairs worth trying

- 12 and 18: GCF 6, LCM 36.
- 8 and 12: GCF 4, LCM 24.
- 100 and 75: GCF 25, LCM 300.
- 7 and 13: both prime, so GCF 1 and LCM 91.
- 15 and 15: both answers are 15.
- 1 and 9: GCF 1, LCM 9.

### Limits to keep in mind

The calculator accepts whole numbers from 1 up to 1,000,000. Zero, negatives and decimals are not allowed. The two largest allowed neighbors, 1,000,000 and 999,999, share no factor, so their GCF is 1 and their LCM reaches 999,999,000,000.

It also works on two numbers at a time. For three, take the GCF of the first pair, then use that result with the third number.

If you are practicing for a class, try the problem by hand first and use the tool to check your work. Seeing where your steps differ from Euclid's is where most of the learning happens.
