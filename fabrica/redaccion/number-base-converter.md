---
tema: calc-conversor-bases-numericas-en-us
titulo: Binary, octal, decimal and hex with the work shown
h1: Number base converter: binary, octal, decimal and hexadecimal
titulo_seo: Number Base Converter: Binary, Octal, Decimal and Hex
descripcion: Convert whole numbers among base 2, 8, 10 and 16 and read every step: place values on the way in, repeated division and remainders on the way out.
entradilla: Type a whole number, say which base it is written in and which one you want. The converter shows the arithmetic, not just the answer.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Computer science classes expect you to move between number systems by hand. All of them are positional: each digit is worth itself times a power of the base, counting positions from the right starting at zero.

### Reading a number in any base

To find the value, multiply and add. In hexadecimal, FF means fifteen sixteens plus fifteen ones, which is 255. The letters A through F stand for the values ten through fifteen, so one column can hold more than a single decimal digit could.

### Writing a number in another base

Divide repeatedly by the target base and keep each remainder. When the quotient reaches zero, read the remainders from last to first.

Convert hex 2A to decimal and you get 42. Now send 42 to base 2: the successive remainders are 0, 1, 0, 1, 0, 1, and reading them backward gives the pattern that starts with 1 and alternates down to 0.

### From octal to hex

There is no need for a special rule. Suppose an octal entry works out to 493 in decimal. Dividing 493 by 16 gives 30 with 13 left over (D). Then 30 gives 1 with 14 left over (E), and the last 1 is its own remainder, so the hex result is 1ED. Passing through ordinary decimal value like this works for any pair.

A shortcut exists because 8 and 16 are powers of 2: each octal digit matches three bits and each hex digit matches four. It is a handy way to check a long division.

### Quick reference points

- Decimal 156 is 9C in hex and needs eight bits in binary.
- Decimal 255 fills exactly eight bits, all ones.
- Zero is written 0 in all four systems.
- Lowercase input such as 2a is read the same as uppercase.

### Range and restrictions

The converter accepts whole numbers from 0 to 4,294,967,295. The top value is FFFFFFFF in hex, eight letters that show why programmers like the notation for long bit strings. Negative numbers, fractions and decimals with a point are not handled, and neither are two's complement or floating point encodings. Bases other than 2, 8, 10 and 16 are not offered. If a digit does not belong to the base you picked, for instance an 8 in an octal entry, check the source base selector first.
