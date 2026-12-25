---
tema: calc-redondeo-us
titulo: Decimal places, significant figures and the error you accept
h1: Rounding calculator for significant figures and decimal places
titulo_seo: Rounding Calculator: Significant Figures and Decimals
descripcion: Round any number to decimal places or significant figures and see the absolute and relative error, including tricky cases with leading and trailing zeros.
entradilla: Every rounded number trades a little accuracy for readability. This page shows exactly how much you traded.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
Pick a mode first. **Decimal places** counts positions after the point. **Significant figures** counts digits starting from the first one that is not zero. Then enter how many you want to keep.

### The rule

Look at the first digit being dropped. If it is 5 or more, the kept digit moves up in absolute value; otherwise it stays. The calculator then reports the absolute error, which is the size of the difference from your input, and the relative error, which divides that difference by the original.

### Large numbers

Take twelve thousand three hundred forty-five and keep 2 significant figures. The result is 12,000, and in scientific notation the power of ten has exponent 4. The absolute error is 345, about 0.03 in relative terms, and the largest error this rounding could ever produce is 500.

Keeping 1 figure for a value just under fifteen hundred gives 1,000, with an error of about 500. Coarse rounding can hide a lot.

### Zeros that matter

Rounding slightly less than ten to 3 figures yields 10.0. That trailing zero is intentional: it says the tenths place was measured or computed. Likewise, 5.0300 held to 4 figures is written 5.030, and its value, 5.03, has not changed at all.

For small numbers, leading zeros are only placeholders. A value in the thousandths rounded to 3 figures keeps three meaningful digits behind a power of ten with exponent −3, even though a two-decimal display would show 0.00.

### Negative values and zero

Halfway cases round away from zero, so negative two and a half becomes −3 at zero decimal places, with an error of 0.5. Rounding 0 returns 0; its relative error cannot be calculated, since that would mean dividing by zero.

### Good practice

Round once, at the end. Rounding intermediate steps lets small discrepancies pile up. Also note that a calculator cannot know how precise your measurement was: it applies the number of figures you ask for, so choose it based on your instrument or your class rules.
