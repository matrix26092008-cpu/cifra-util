---
tema: calc-capacitor-uk
titulo: Charge, potential difference and energy at A level
h1: Capacitor Charge and Energy Calculator for A Level Physics
titulo_seo: Capacitor Charge Calculator: p.d., Capacitance and Energy
descripcion: Find the charge, capacitance or potential difference of a capacitor and the energy it stores, or work out series and parallel combinations of up to four.
entradilla: A quick check for physics questions built on Q = CV, including the energy stored and the equivalent capacitance of a small network.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Capacitance tells you how much charge a capacitor stores per volt of potential difference across its plates. Written as C = Q/V, it rearranges to Q = CV and V = Q/C, so two known values always fix the third.

### Sorting out the prefixes

Most lost marks come from powers of ten rather than physics. A capacitor labelled 470 nF is the same as 0.47 µF. Connected to 5 V, it stores **2.35 µC**, and the energy involved is only about 0.01 mJ. Pick the unit from the drop-down instead of converting in your head.

### Working back to the p.d.

Suppose a 220 µF capacitor carries 660 µC. Dividing charge by capacitance gives 3.00 V, with 0.99 mJ stored. A second case: 3 mC on a 1 mF capacitor also gives 3.00 V, yet the energy is 4.50 mJ, because there is far more charge sitting at that same voltage.

### Where the half comes from

The first bit of charge arrives when the p.d. is almost zero, and the last bit arrives at the full V. On average the charge is moved through half the final value, so E = ½QV. On a graph of Q against V this is the area of a triangle, which the calculator shades for you. Swapping in Q = CV gives ½CV², a handy form when charge is not known.

### Series and parallel

Choose one of the network modes and enter up to four values.

- **Parallel:** capacitances add. Each branch has the full supply p.d., and the charges differ.
- **Series:** reciprocals add, so 1/C = 1/C1 + 1/C2 and so on. The same charge sits on every capacitor, and the p.d. divides, with the smallest capacitance taking the biggest share.

A quick sense check: a series total must be below the lowest value you typed, while a parallel total must be above the highest.

### Limits of the model

The figures describe an ideal capacitor that is already charged. There is no time constant here, so questions about charging or discharging through a resistor need the exponential equations instead. Leakage, tolerance and maximum working voltage are also ignored. In a practical lesson, discharge components safely and never exceed the rating marked on them.
