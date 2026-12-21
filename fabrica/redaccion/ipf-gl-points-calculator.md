---
tema: calc-ipf-gl-us
titulo: What IPF GL points tell you about a powerlifting result
h1: IPF GL Points Calculator: Score Your Lifts by Bodyweight
titulo_seo: IPF GL Points Calculator for Powerlifting Results Online
descripcion: Convert a powerlifting total or bench press into IPF GL points with the official coefficients, based on sex, bodyweight and classic or equipped lifting.
entradilla: Enter your lift in kilograms, your bodyweight, your sex and the equipment category, and get the IPF GL points that let lifters of any size be compared.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Powerlifting is split into weight classes, but sometimes you need one ranking across all of them: a best-lifter award, a team score, or simply a way to see how your training compares with someone far lighter or heavier. That is the job of **IPF GL points**.

### How the score is built

The International Powerlifting Federation publishes a formula in its May 2020 paper on relative scoring. For each lifter it computes a coefficient:

coefficient = 100 / (A − B · e^(−C · bodyweight))

Constants A, B and C come from table 1 of the paper. There is one row for every pairing of sex, equipment (classic or equipped) and event (full total or bench press only). The coefficient is rounded to 6 decimals, then multiplied by the weight you lifted in kilograms. The result is the point score.

### Walkthrough with real inputs

Take a woman who weighs 70.5 kg and benches 122.5 kg in classic competition. The calculator picks the classic women's bench constants, finds a coefficient shown as 0.79 and returns **96.78 points**.

Compare that with a man at 200 kg bodyweight who bench presses 350 kg in equipped lifting: his coefficient is only 0.27, and his score is 93.29. A far bigger lift, a similar score, which is precisely the point of the system.

Two more examples to try:

- A woman at 68 kg with a 497.5 kg equipped total scores 86.17 points.
- A man at 92.04 kg with a 1,035 kg equipped total scores 112.86 points.

### Things to keep in mind

- **Kilograms only.** Enter your weights in kilograms, even if your gym plates are in pounds.
- **Match the category.** A classic bench and an equipped total are scored on different curves, so a figure from one cannot be set beside the other.
- **Bodyweight changes the answer.** Weighing a little more or less at the meet changes your coefficient, and so your score.
- **Rounding.** The page displays two decimals for the coefficient but calculates with the unrounded six-decimal one.

### What the calculator does not do

It does not decide whether your lifts were good, judge your technique or place you in a federation class. It does not apply any formula other than the 2020 coefficients. For official results, rely on the meet organizer's published scoring.
