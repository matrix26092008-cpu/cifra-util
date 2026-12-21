---
tema: calc-imc-infantil-gb
titulo: Reading a child's BMI centile and z-score with WHO data
h1: Child BMI Centile Calculator for Ages 0 to 19 Using WHO Tables
titulo_seo: Child BMI Centile Calculator: WHO Data, Birth to 19
descripcion: Enter a child's sex, age in months, weight in kilograms and height in centimetres to see their BMI-for-age centile and z-score from the WHO growth tables.
entradilla: Fill in sex, age in months, weight and height, and the calculator shows where the child's BMI sits against WHO values for the same sex and age. It informs a conversation; it does not give a verdict.
periodo_datos: 2006-2007
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

A child's body mass index cannot be judged against a single adult-style figure, because what is typical shifts month by month as they grow. This calculator therefore reports two measures of position. The **centile** says what share of children of the same sex and age have a lower BMI. The **z-score** says how many standard deviations the child lies from the median, so 0 is the median, negative values are below it and positive values above.

### Method in brief

BMI is weight in kilograms divided by height in metres, squared. For each sex and each month of age the WHO publishes three parameters, L, M and S, and the page feeds them into the LMS formula to obtain the z-score. The centile follows from the normal curve. Where the z-score goes beyond 3 or below −3, the value is adjusted using the WHO's own procedure so that the tails stay sensible.

Two datasets are involved. Up to 60 months the page uses the WHO Child Growth Standards from 2006; from 61 months up to 228 months, which is 19 years, it uses the 2007 Growth Reference.

### Worked examples

A girl of 228 months, weighing 60 kg and measuring 165 cm, has a BMI of 22.04. That gives a z-score of 0.19 and a centile of **57.65**, a little above the middle.

To see why the z-score matters, imagine four boys, each aged 120 months and exactly 100 cm tall, with rising weights:

- BMI 18.48: z-score 1, centile 84.14
- BMI 21.4: z-score 2, centile 97.73
- BMI 26.07: z-score 3, centile 99.86
- BMI 30.75: z-score 4, centile 100

The centile barely changes at the top, yet the z-score keeps climbing in clear steps. Anything near the extremes is easier to read on the z-score.

### What the result cannot do

- **It is not a diagnosis.** There is no label such as underweight or overweight here. Your GP, school nurse or health visitor can weigh up the number with build, puberty and family history.
- **It captures a single moment.** Trends across several measurements say far more than one reading.
- **Inputs matter.** An age that is a month out, or a height typed in the wrong unit, changes the answer.
- **The WHO data are a reference.** They describe a reference population, not an ideal for any one child.

If a result worries you, take the figures along to an appointment rather than acting on them alone.
