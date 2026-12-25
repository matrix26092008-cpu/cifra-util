---
tema: calc-transformer-turns-ratio-us
titulo: What the turns ratio says about voltage and current
h1: Transformer Turns Ratio Calculator for Voltage and Current
titulo_seo: Transformer Turns Ratio Calculator: Volts, Turns, Amps
descripcion: Calculate secondary voltage or required secondary turns from the turns ratio of an ideal transformer, along with primary current and transferred power.
entradilla: Designed for electronics classes: enter primary voltage, turns and load current to see how the other side behaves.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

In an AC circuit, a transformer trades voltage for current, and the exchange rate is the turns ratio, primary turns divided by secondary turns.

### Core relationships

**Vp ÷ Vs = Np ÷ Ns** and **Vp × Ip = Vs × Is**

Combined, they show that current follows the inverse of the voltage ratio. Both assume a lossless device.

### Solving for secondary turns

Say you have a 230 V primary with 920 turns and want 12 V at 3 A. The calculator returns 48 secondary turns. The load draws 36 W, and the primary carries about 0.16 A. Because the output voltage is lower than the input, this is a step-down design.

Ask instead for 9 V at 1 A from 1,000 primary turns, and the answer is 39.13 turns. You cannot wind a fraction like that in the usual sense, so round to a whole number and recompute the voltage you will really get.

### Reading the ratio

- A ratio of 4, such as 800 turns to 200, turns 400 V into 100 V.
- A ratio of 20 takes 230 V down to 11.50 V.
- Equal windings give a ratio of 1: voltage and current pass through unchanged.

### No load connected

Enter zero for the secondary current. The ideal model then shows zero primary current and zero power, while the secondary voltage is still present. A real unit would not be quite so perfect, so treat this as the textbook case.

### Limits for bench work

Actual transformers have winding resistance, core losses and leakage flux, so loaded output sags below the calculated value. Ratings for power, frequency and insulation also matter and are not checked here. A turns count alone does not tell you which wire gauge or core to use.

Treat line voltage with respect: do lab work only with the supplies and supervision your course provides, and confirm a winding with a meter before attaching a load.
