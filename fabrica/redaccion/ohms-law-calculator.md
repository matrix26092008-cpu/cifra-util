---
tema: calc-ley-ohm-us
titulo: Two known values give you the rest of a circuit
h1: Ohm's law calculator: volts, amps, ohms and watts
titulo_seo: Ohm's Law Calculator for Volts, Amps, Ohms and Watts
descripcion: Enter any two of voltage, current, resistance and power to get the other two with V = IR and P = VI. Includes a speaker example and notes on limits.
entradilla: Pick the pair of quantities you already have, and the calculator fills in the other two for a resistive circuit.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Every basic circuit problem revolves around four quantities: potential difference in volts, current in amperes, resistance in ohms and power in watts. Two short relationships tie them together, V = I·R and P = V·I, so knowing any two is enough to pin down the others.

### Which pair do you have?

There are six combinations: voltage with current, voltage with resistance, current with resistance, voltage with power, current with power, and resistance with power. The last one is the only case here that needs a square root, since V is the root of P times R.

### Example: an 8 ohm speaker

Suppose an amplifier delivers 50 W into a load of 8 Ω. Multiply 50 by 8 and take the square root to get 20 V. Dividing that voltage by the resistance gives 2.5 A. As a check, 20 volts times 2.5 amps brings you back to 50 watts.

A speaker is really an AC load whose impedance shifts with frequency, so treat this as a textbook approximation using RMS values.

### Series and parallel circuits

The calculator deals with one equivalent element at a time. For resistors in series, add their values first. In parallel, add the reciprocals and flip the result. Then enter that equivalent resistance. To find what a single resistor dissipates, use the current through it, which is shared in series, or the voltage across it, which is shared in parallel.

### A note on small values

Results are shown with two decimals. A 1.5 V cell driving 1 mA implies 1,500 Ω, but the power is so tiny that it displays as 0.00 W. It is not zero; it is simply below the last decimal place. Converting to milliwatts by hand makes it visible.

### Where Ohm's law stops

The relationship holds for components whose resistance stays roughly constant. A lamp filament changes resistance as it heats, and diodes and LEDs do not follow a straight line at all. Capacitors, coils and motors introduce phase shifts in AC circuits, so simple multiplication of volts and amps no longer gives real power. Before building anything, check component power ratings, and leave household wiring to a licensed electrician.
