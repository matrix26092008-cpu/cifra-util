---
tema: calc-percentil-bebe-us
titulo: How a baby growth percentile is worked out from weight and length
h1: Baby Growth Percentile Calculator: Weight and Length by Age
titulo_seo: Baby Growth Percentile Calculator by Weight and Length
descripcion: Enter sex, age in months, weight and length to get a percentile and z-score from the WHO Child Growth Standards, in lb and in or kg and cm, up to age 5.
entradilla: Type in your child's sex, age in months, weight and length, and the calculator places both measurements against the WHO reference for that sex and month. Pounds and inches work as well as kilos and centimeters.
periodo_datos: 2006
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

## What the two numbers mean

A percentile tells you where a measurement sits among a reference group of children of the same sex and age. A percentile of 50 means the child is right at the middle of that group. A z-score says the same thing in a different unit: how many standard deviations the measurement lies above or below the middle. A z-score of 0 is the middle, a positive one is above it, a negative one below it.

Neither number is a verdict on a child. A low or high value only describes a position on a curve, and what it means for a particular baby depends on history, feeding, family build and much more. Your pediatrician is the person to interpret it.

### The formula, step by step

The calculator uses the LMS method from the WHO Child Growth Standards. For every month of age, from birth to 60 months, and for each sex, the WHO publishes three table values: L (the skew of the distribution), M (the median) and S (the spread). For length or height, L is 1, so the z-score is simply (y − M) / (M·S), where y is the measurement. For weight, when L is not 0, the calculator uses z = ((y/M)^L − 1) / (L·S).

Very light or very heavy weights get an extra correction. Above a z-score of 3 or below −3, the WHO replaces the raw value with an adjusted one built from the SD3 and SD2 curves (or their negative counterparts), so that extreme values do not stretch out unrealistically. The percentile is then 100·Φ(z), where Φ is the standard normal curve.

### A worked example

Take a girl aged 12 months who weighs 8.9 kg and measures 74 cm. The calculator returns a weight z-score of -0.04, which is a weight percentile of 48.25. For length it gives a z-score of -0.01 and a percentile of 49.77. In plain terms, both measurements sit almost exactly at the middle of the reference for a girl of that age.

A second case shows the other end of the table: a boy aged 3 months, 4 kg and 55 cm, comes out with a weight z-score of -3.75 and a length z-score of -3.14. Those are far from the middle, and a number like that is a reason to talk to the doctor, not to draw conclusions at home.

### What the calculator cannot do

- It covers only ages from birth to 5 years, counted in whole months.
- It reports one weight and one length at a single moment. Growth is judged over time, so a single point says little about a trend.
- It does not correct for prematurity, illness or any medical condition.
- The WHO standards describe how children grow under good conditions, which is not the same as describing every child in a given country.
- Entering imperial units simply converts them to kilos and centimeters before the calculation.

