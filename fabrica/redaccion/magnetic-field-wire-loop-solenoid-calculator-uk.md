---
tema: calc-campo-magnetico-hilo-solenoide-gb
titulo: Magnetic induction around wires and coils
h1: Magnetic induction calculator for wires, coils and solenoids
titulo_seo: Magnetic Induction Calculator: Wire, Coil and Solenoid
descripcion: Calculate magnetic induction at a distance from a straight current-carrying wire, at the centre of a flat coil, or inside a solenoid, using SI units.
entradilla: Useful for checking Advanced Higher style problems on the field produced by a current, with answers given in microtesla.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Suppose a question gives you a current and a distance and asks for the magnetic induction. For a long straight conductor the relationship is

**B = μ0·I / (2πr)**

where r is the perpendicular distance from the wire (the calculator labels it d). Double the current and B doubles; double the distance and B halves. That is an inverse relationship, not an inverse square one, which is a common slip in exam answers.

### A worked pair

A wire carries 5 A. At 10 centimetres the calculator returns 10.00 µT, which it also shows as 0.01 mT. Raise the current to 20 A and move in to 2 centimetres, and the value climbs to **200.00 µT**. Four times the current and a fifth of the distance multiply the original answer by twenty.

### Bending the wire into shape

Two further arrangements are available in the menu.

At the centre of a flat circular coil, B = μ0·N·I / (2R). One turn of radius 10 centimetres carrying 5 A produces 31.42 µT. Fifty turns of radius 5 centimetres with 2 A produce 1,256.64 µT.

Inside a solenoid, B = μ0·μr·N·I / l, where l is the length of the winding and μr describes the core. With air (μr = 1), 500 turns along 25 centimetres at 2 A give 5,026.55 µT. Filling a 20 centimetre, 100 turn solenoid with a core of μr = 200 and passing just 0.5 A yields 62,831.85 µT, about 62.83 mT.

### Reading your answer critically

Each expression rests on an idealisation. The straight wire is taken to be far longer than your measuring distance. The coil result holds at its centre point and nowhere else. The solenoid is assumed long compared with its width, and the figure applies well inside it, away from the ends.

Core materials deserve particular caution. A single number for μr hides the fact that iron saturates and that its behaviour depends on what has happened to it before, so a practical electromagnet may fall well short of the prediction.

Nearby sources are ignored too, so any other field present will add to or subtract from a measured value. Note as well that the result is a magnitude; use the right-hand grip rule to decide which way the field circulates.
