---
tema: calc-half-life-us
titulo: Reading a decay curve with one number, the half-life
h1: Half-life calculator for radioactive decay problems
titulo_seo: Half-Life Calculator: Amount Left, Time and Decay Rate
descripcion: Find how much of a radioactive sample remains after a given time, how long it takes to reach a target amount, and the decay constant, with worked problems.
entradilla: A half-life is the time it takes for half of a radioisotope to decay. Give the calculator a starting amount and it handles the rest.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
Graph the remaining amount of an isotope against time and you get a curve that drops fast at first and then flattens. It never follows a straight line, and it can be described completely once you know the half-life.

### Equations used

The amount left is N = N0·(1/2)^(t/T), where N0 is what you start with, t is elapsed time and T is the half-life. The decay constant is λ = ln 2 / T. Time and half-life must share a unit, whether that is seconds, days or years.

### Homework-style example

A lab starts with 800 grams of an isotope whose half-life is 8 days. What is left after 24 days?

Divide 24 by 8 to get 3 half-lives. Halving 800 that many times leaves 100 grams, which is 12.5% of the original sample. The other 700 grams have turned into something else, so the total matter in the container has not simply vanished.

Partial half-lives work too. With 100 units, a half-life of 10 and 5 units of time, 70.71 remain and 29.29 have decayed.

### Solving for time

Switch modes when you know the target instead. Going from 640 down to 40 with a half-life of 6 takes 4 half-lives, or 24. Some targets don't fall on a neat power of two: dropping from 100 to 10 when the half-life is 2 takes 6.64, and you need a logarithm to get there by hand.

### Very long half-lives

The calculator also copes with very long spans. Take a half-life of 5,730 years as an example: when half of the starting nuclei remain, exactly 5,730 years have passed. Just keep the elapsed time and the half-life in the same unit.

### Where the model stops

This is a statistical law. It predicts large populations of atoms very well and tiny ones poorly, since each nucleus decays at random. It tracks only the parent isotope, not daughter products that may be radioactive themselves. It also says nothing about radiation dose or safety, or about how quickly a living body clears a substance, which follows its own schedule.
