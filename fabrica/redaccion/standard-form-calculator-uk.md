---
tema: calc-notacion-cientifica-gb
titulo: Standard form made simple: A × 10 to the power n
h1: Standard Form Calculator for Large and Small Numbers
titulo_seo: Standard Form Calculator: Convert Numbers and Count Figures
descripcion: Write any number in standard form, or turn A times 10 to the power n back into an ordinary number, and see how many significant figures it contains.
entradilla: Type an ordinary number to see it in standard form, or give a value of A and a power of 10. The calculator also counts significant figures.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Standard form is the name used in UK classrooms for scientific notation. A number is written as A times 10 to the power n, where A is at least 1 but less than 10 and n is a whole number, positive or negative. The idea appears in key stage 3 and is used for calculation at key stage 4, so it is worth knowing well before GCSE.

### How the calculator finds A and n

The power n is the base-10 logarithm of the number (ignoring its sign), rounded down. A is then the number divided by 10 to the power n. Whatever digits remain in A are the significant figures, and the calculator reports how many there are.

### Examples from the calculator

- **45,000** becomes 4.5 times 10 to the power 4, with 2 significant figures.
- **300,000,000** becomes 3 times 10 to the power 8, with 1 significant figure.
- **7,000,000,000** becomes 7 times 10 to the power 9.
- **-602,200,000,000,000,000,000,000** becomes -6.02 times 10 to the power 23, with 4 significant figures.
- **9.99** needs no change in size: the power is 0, and all 3 figures count.
- **10** is 1 times 10 to the power 1, and **1** is 1 times 10 to the power 0.

### Converting back

Switch to the ordinary-number mode and enter A and n. An A outside the range is tidied automatically: 45 with a power of 3 gives 45,000.00, and it shows A as 4.5. Likewise 2.5 with a power of 0 stays 2.50, and -3.2 with a power of 5 returns -320,000.00. A small case such as 4.5 with a power of -4 gives a very small number which, with only two decimal places displayed, appears as 0.00; the power itself is still shown as -4.

### A tip for exam-style questions

When the question gives a value of A outside the range, such as 0.5 times 10 squared, adjust it. Here 0.5 times 10 squared equals 50, which is 5 times 10 to the power 1. The calculator does that move for you.

### Limits

- Zero cannot be written in standard form.
- Trailing zeros in a whole number are not treated as significant unless you put them in A.
- Numbers with a great many digits are stored only to a finite precision.
- This tool does not round to a requested number of significant figures; it simply reports the count.
