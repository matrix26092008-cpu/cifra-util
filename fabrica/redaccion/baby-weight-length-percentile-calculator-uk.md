---
tema: calc-percentil-bebe-gb
titulo: Reading your baby's weight and length percentiles
h1: Baby Weight and Length Percentile Calculator for the UK
titulo_seo: Baby Weight & Length Percentile Calculator (UK, WHO)
descripcion: Work out your baby's weight and length percentile and z-score from birth to 5 years, using the WHO Child Growth Standards, in kg and cm. Free and easy to use.
entradilla: Give your child's sex, age in months, weight in kilograms and length in centimetres, and the calculator shows where each measurement falls on the WHO growth standards. It is a way to read the numbers, not to judge them.
periodo_datos: 2006
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

## Percentile or z-score: which one are you looking at?

Both describe the same position in two different ways. A percentile compares your child with a reference group of the same sex and age: at the 50th percentile, half of the reference group is lighter and half is heavier. A z-score counts how many standard deviations a measurement lies from the median, so 0 is the median, and negative and positive values fall below and above it.

Neither figure is a diagnosis. A health visitor or GP looks at the whole picture, including birth history, feeding and the family's own build, and is the right person to explain what a result means for your baby.

### How the calculation works

The calculator follows the WHO LMS method. For each sex and each month of age from 0 to 60, the WHO provides three values: L, which captures the skew of the distribution, M, the median, and S, the spread. Length uses L = 1, which reduces the z-score to (y − M) / (M·S). Weight uses z = ((y/M)^L − 1) / (L·S) whenever L is not 0.

At the extremes the WHO applies a correction to weight. Beyond a z-score of 3 in either direction, the measurement is re-expressed using the SD3 and SD2 values (or their negative equivalents) so the tails behave sensibly. The percentile is finally 100·Φ(z), with Φ the standard normal distribution.

### Worked example

Consider a boy aged 6 months who weighs 6.5 kg and measures 66 cm. His weight z-score is -1.8, which corresponds to a weight percentile of 3.62. His length z-score is -0.76, a length percentile of 22.4. The two numbers are noticeably different: this boy sits lower for weight than for length, and a single reading cannot say whether that matters. Only repeated measurements, plotted over several months, show a pattern.

### Limits worth knowing

- The calculator works in metric units only: kilograms and centimetres. If you only know your baby's weight in stones and pounds, convert it first.
- It accepts ages from birth up to 5 years, in whole months.
- Results depend on the exact age, so check the month you enter.
- It makes no allowance for prematurity or for any medical condition.
- The WHO standards describe growth under favourable conditions; they are a yardstick, not a target.

Bring the figures, and your baby's growth record, to your next appointment and ask your health visitor or GP to go through them with you.
