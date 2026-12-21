---
tema: calc-ipf-gl-gb
titulo: IPF GL points: comparing lifters of different bodyweights
h1: IPF GL Points Calculator for Powerlifting Totals and Bench
titulo_seo: IPF GL Points Calculator: Powerlifting Score by Weight
descripcion: Work out IPF GL points from your total or bench press, bodyweight, sex and equipment, using the official 2020 coefficients of the federation.
entradilla: A 600 kg total means something different at 83 kg bodyweight than at a much heavier one. IPF GL points put every lifter on one scale so results can be compared.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Raw kilograms favour the heavy lifters. IPF GL points correct for that: the score multiplies what you lifted by a coefficient that depends on your bodyweight, so a light lifter and a super-heavyweight can be ranked on the same sheet.

### Inputs

- **Result in kg**: the full-power total, or the bench press on its own.
- **Bodyweight in kg**, as measured on the scales at weigh-in.
- **Sex**, **equipment** (classic or equipped) and **event** (total or bench only).

### The calculation

The coefficient is 100 divided by (A − B × e^(−C × bodyweight)). The three constants A, B and C come from table 1 of the International Powerlifting Federation paper on relative scoring, published in May 2020, and there is a separate set for each combination of sex, equipment and event. The coefficient is rounded to 6 decimal places and then multiplied by your result in kilograms.

The page shows the coefficient to two decimals for readability, but the points are worked out with the full six-decimal value. That is why you cannot always reproduce the points by multiplying the rounded coefficient yourself.

### Worked example

A man lifting classic raw weighs 83 kg and posts a 600 kg total. The coefficient, shown as 0.14, gives **83.06 points**.

Some other results the calculator produces:

- A woman at 57 kg, classic, with a 405 kg total: 95 points.
- A man at 105.5 kg, classic bench only, with 200 kg: 89.36 points, with a much larger coefficient of 0.45 because only one lift is scored.
- A woman at 46.15 kg, equipped, with 487.5 kg: 108.32 points.

### Reading the number

A higher score is better, and the scale is the same for both sexes because each has its own constants. Equipped and classic scores come from different curves, so compare like with like. Scores for the total and for bench only are not interchangeable either.

### Limits

- The tool applies the 2020 coefficients only; earlier or later formulae give different values.
- It does not check that your bodyweight sits inside a class, nor that the lifts were legal.
- Bodyweight must be typed in kilograms, not stones.
- Meet organisers may publish their own ranking rules, so check which scoring system a competition uses before relying on a figure.
