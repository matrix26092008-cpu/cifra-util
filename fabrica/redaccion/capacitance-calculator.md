---
tema: calc-capacitance-us
titulo: Working from any two of capacitance, charge and voltage
h1: Capacitance Calculator: Charge, Voltage and Stored Energy
titulo_seo: Capacitance Calculator: Charge, Voltage and Energy
descripcion: Enter any two of capacitance, charge and voltage to get the third plus stored energy, or combine up to four capacitors in series or parallel.
entradilla: Give the tool the two quantities you already know. It returns the missing one, along with the energy the capacitor is holding.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

A capacitor stores charge on two conductors separated by an insulator. How much it holds for each volt across it is its capacitance, C = Q / V, measured in farads. Real parts are usually far smaller than one farad, so you will mostly type microfarads, nanofarads or millifarads.

### Pick what you know

The first selector offers three pairs: C and V, Q and V, or Q and C. Switching pairs changes which quantity gets solved, so check the units beside each box before reading the answer.

### Example: finding capacitance

A capacitor holds 4.7 mC when 10 V is applied. Dividing charge by voltage gives **470.00 µF**. The same charge can be written as 4,700.00 µC, and the energy stored is 23.50 mJ.

### Why voltage matters so much for energy

Energy follows E = ½·Q·V, which is the triangle under the charge-versus-voltage line on the chart. A 1 mF capacitor charged to 400 V carries 400,000.00 µC and 80,000.00 mJ. Compare that with 100 µF at 12 V, which holds 1,200.00 µC and just 7.20 mJ.

### Combining capacitors

For parts side by side (parallel), add the values: C = ΣCi. The total is larger than any single part, and every capacitor sees the same voltage.

For parts in a chain (series), add the reciprocals: 1/C = Σ1/Ci. The result comes out smaller than the smallest capacitor, and each one carries the same charge while the voltage splits between them. That is the reverse of how resistors behave, which trips up many students.

### What the answers leave out

This is an ideal, already charged capacitor. The tool ignores leakage, manufacturing tolerance, the voltage rating printed on the part and the time charging takes. It also does not cover capacitive reactance in AC circuits.

Treat hardware with care: a large capacitor can stay charged after the power is off and can deliver a dangerous shock. Use these figures to check homework or a design idea, then confirm limits on the component's datasheet before building anything.
