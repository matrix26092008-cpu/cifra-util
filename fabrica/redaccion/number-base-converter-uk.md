---
tema: calc-conversor-bases-numericas-en-gb
titulo: How computers count, and how to show your working
h1: Binary to decimal converter with octal and hexadecimal working
titulo_seo: Binary, Decimal, Octal and Hex Converter with Working
descripcion: A KS3 friendly converter for binary, decimal, octal and hexadecimal that sets out each column value and remainder so you can copy the method, not the answer.
entradilla: Turn a whole number from one base into another and see the working that a computing teacher would expect to find on your page.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Computers work in ones and zeros, so pupils at key stage 3 learn to translate between that binary form and the decimal numbers used in daily life. This page also covers octal and hexadecimal.

### Column headings are the key

In decimal the columns are units, tens, hundreds. Binary columns double instead: from the right they are 1, 2, 4, 8, and so on. Put a binary number under those headings and add up every column that holds a 1.

Take four bits reading one, one, zero, one. The headings from the left are 8, 4, 2 and 1. Adding 8, 4 and 1 gives **13**. In hexadecimal that is the single symbol D, and in octal it is written 15.

### Going the other way

Divide by 2, note the remainder, and carry on with the quotient until nothing is left. Then write the remainders starting with the final one. Forgetting to reverse them is probably the easiest mistake to make, so check by converting back.

The same routine works with 8 or 16. For 156, dividing by 16 gives 9 with 12 left over. Since 12 is written C, the hexadecimal form is 9C.

### Letters as digits

Base 16 needs sixteen symbols: 0 to 9, followed by A, B, C, D, E and F. FF is therefore 15 lots of 16 plus 15, or 255, the largest value that eight bits can hold.

Larger values need more rounds. For 493, dividing by 16 leaves 13 first, then 14, then 1, which reads backwards as 1ED.

### Limits of the tool

Only whole numbers are accepted, starting at zero and ending at 4,294,967,295. At that ceiling the binary form is a run of ones, and the hexadecimal form is FFFFFFFF. There is no support for minus signs, decimal points or binary arithmetic such as adding two patterns or shifting bits. Choose the starting base carefully: the digits 11 mean quite different values in binary, decimal and hexadecimal, and the converter can only follow the base you select. When revising, try each sum on paper first, then use the steps shown to find exactly where your answer parted company.
