---
tema: calc-notacion-cientifica-us
titulo: Writing very large and very small numbers in scientific notation
h1: Scientific Notation Calculator: Convert Both Directions
titulo_seo: Scientific Notation Calculator: Convert and Count Digits
descripcion: Convert a decimal number to scientific notation or turn a coefficient and power of 10 back into an ordinary number, with the significant digits counted for you.
entradilla: Enter a number to get its coefficient and exponent, or enter a coefficient and an exponent to get the plain number. Significant digits are reported either way.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Scientific notation exists so that a number with a long run of zeros can be read at a glance. Instead of counting zeros, you read two small pieces: a coefficient between 1 and 10, and a power of 10 that says where the decimal point belongs. This calculator works in both directions and tells you how many significant digits the coefficient carries.

### The rule

A number x is written as m times 10 to the k, where m is at least 1 and under 10 (ignoring its sign), and k is a whole number. The exponent k is found by taking the base-10 logarithm of the absolute value of x and rounding down. The coefficient m is then x divided by 10 to the k. The digits left in m are the significant digits.

### Worked examples

- **45,000.** The exponent is 4 and the coefficient is 4.5, so it reads 4.5 times 10 to the 4. There are 2 significant digits, namely 4 and 5.
- **300,000,000.** The exponent is 8 and the coefficient is 3, with 1 significant digit.
- **7,000,000,000.** The exponent is 9, the coefficient 7.
- **-602,200,000,000,000,000,000,000.** The exponent is 23 and the coefficient is -6.02. This has 4 significant digits, since the digits 6, 0, 2 and 2 all count.
- **9.99.** No shifting is needed: the exponent is 0 and all 3 digits are significant.
- **10.** The coefficient is 1 and the exponent is 1.
- **1.** The exponent is 0.

### Going the other way

Choose the second mode and supply a coefficient and an exponent. With 45 and an exponent of 3 you get 45,000.00, normalised to 4.5 times 10 to the 4. With 4.5 and an exponent of -4 you get a small decimal that displays as 0.00 because only two decimals are shown, even though the exponent line reads -4. A coefficient of -3.2 with an exponent of 5 gives -320,000.00. Even a coefficient of 0.5 with an exponent of 2 is accepted and returns 50.00, written properly as 5 times 10 to the 1.

### Limits

- Trailing zeros in a plain whole number such as 45,000 are not counted as significant. If those zeros were measured, write the number with its coefficient instead.
- Zero cannot be put into the form, because it has no logarithm.
- Very large inputs lose precision beyond what a computer stores, so the leading digits are reliable but the last digits of a number with dozens of places may not be.
- The tool does not round measurements for you or carry error bars.
