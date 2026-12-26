---
tema: calc-campo-magnetico-hilo-solenoide-us
titulo: Three current geometries, three different field formulas
h1: Magnetic field calculator: wire, loop and solenoid
titulo_seo: Magnetic Field Calculator for Wire, Loop and Solenoid
descripcion: Find the magnetic field near a long straight wire, at the center of a circular loop or inside a solenoid, with worked physics examples in microteslas.
entradilla: Pick the shape of the conductor, type the current and dimensions, and read the field strength in microteslas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A current always surrounds itself with a magnetic field, but how strong it is at a given spot depends on how the wire is bent. This tool handles the three shapes that show up in a high school or introductory college physics course.

### Which equation applies

- **Long straight wire:** B = μ0·I / (2π·d), where d is the perpendicular distance from the wire.
- **Circular loop, at its center:** B = μ0·N·I / (2R), for N turns of radius R.
- **Solenoid, inside:** B = μ0·μr·N·I / L, with N turns spread over a length L and a core of relative permeability μr.

Here I is the current in amperes and μ0 is the permeability of free space. Lengths are entered in centimeters and converted to meters before the arithmetic.

### From one wire to a coil

Put 5 A through a straight wire and measure 10 cm away: the field is **10.00 µT**. Curl a wire carrying the same 5 A into a single loop of radius 10 cm and the center reads 31.42 µT, larger by a factor of pi.

Now stack turns. A loop of 50 turns, radius 5 cm, fed with 2 A, gives 1,256.64 µT.

A solenoid goes further still. With 500 turns over 25 cm and 2 A, the turn density is 2,000.00 per meter and the field comes to 5,026.55 µT, or 5.03 mT. Notice that a second coil with 1,000 turns over 50 cm has the same density; running it at 1 A, half the current, produces 2,513.27 µT, exactly the proportion you would predict.

### What an iron-like core changes

The permeability box multiplies the solenoid result. A coil of 100 turns, 20 cm long, carrying 0.5 A with μr equal to 200 reaches 62,831.85 µT (62.83 mT). Real ferromagnetic materials do not keep a constant permeability: it shifts with the field and eventually saturates, so treat that figure as a textbook value.

### Where the formulas stop being good

The wire equation assumes a conductor much longer than the distance d, with the return path far away. The loop equation is valid only at the center point, not elsewhere along the axis or off to the side. The solenoid equation describes the middle of a long, tightly wound coil; near the two ends the field drops noticeably, and a short, fat coil will not match it well. The tool also reports magnitude only. For direction, point your right thumb along the current and let your fingers curl with the field lines.
