---
tema: calc-faradays-law-us
titulo: Changing flux, induced voltage: working the numbers
h1: Faraday's law calculator: induced emf and magnetic flux
titulo_seo: Faraday's Law Calculator: Induced EMF from Changing Flux
descripcion: Find the average induced emf in a coil from a change in magnetic field, loop area or flux over time. Includes the sign from Lenz's law and worked examples.
entradilla: Give the number of turns, the flux before and after, and the time it takes. The calculator returns the average voltage induced in the coil.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A loop of wire develops a voltage only while the magnetic flux through it is changing. A strong but steady field produces nothing, and that single idea explains most of the answers you will get here.

### Two equations

Flux through a flat area is Φ = B·A·cos θ, where θ is measured between the field and the line perpendicular to the loop. For a coil of N turns, the average emf over a time Δt is ε = −N·(Φ2 − Φ1)/Δt. The minus sign records Lenz's law: the induced effect opposes the change that caused it.

### Example: switching a field on

A coil has 100 turns and an area of 100 cm², facing the field head-on. The field rises from 0 to 0.5 T in 0.1 s. The change in flux linkage, N times ΔΦ, is 0.50 Wb. Dividing by the time gives a magnitude of 5 V, and because flux is increasing, the calculator reports -5.00 V.

### Ways the flux can change

The **field** can drop. With 200 turns, 0.05 m², a 60° tilt and a field falling from 0.8 T to 0.2 T in 20 ms, the result is 150.00 V, positive because the flux decreased.

The **area** can shrink. A 50-turn loop in a 400 mT field that collapses from 200 cm² to 50 cm² in half a second yields 0.60 V.

You may also enter **flux values directly**. One turn going from 3 mWb to 7 mWb in 2 ms gives -2.00 V.

### When the answer is zero

A 300-turn coil turned edge-on, at 90°, links no flux, so ramping the field to 1 T still gives 0.00 V. The same happens with 500 turns if the flux stays at 0.02 Wb throughout.

### What this does not model

The result is an average over the interval. If the flux changes unevenly, the instantaneous voltage can be higher or lower at particular moments. The calculator also leaves out coil resistance, self-inductance and the current that would flow in a closed circuit, and it assumes every turn sees the same uniform field. For a rotating generator, shorten the interval or use calculus to get the peak value. Check your area units too, since square centimeters and square meters are easy to confuse and very far apart in size.
