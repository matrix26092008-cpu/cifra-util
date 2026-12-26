---
tema: calc-continuidad-bernoulli-en-us
titulo: Continuity and Bernoulli for a pipe that changes size
h1: Bernoulli equation calculator with continuity for pipe flow
titulo_seo: Bernoulli and continuity equation calculator for pipes
descripcion: Calculate flow rate, outlet velocity and downstream pressure for an ideal fluid in a pipe, including changes in diameter and height, with a worked example.
entradilla: Enter two pipe diameters, the inlet velocity and pressure, the fluid density and the height change to get the conditions downstream.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Two conservation laws settle what happens between two sections of a full pipe. Mass cannot pile up, so the volume passing each section per second is the same. Energy along the flow is also conserved if friction is ignored, which links pressure, speed and elevation.

### Step one: continuity

The flow rate is Q = v1·A1 = v2·A2. For a round pipe the area grows with the square of the diameter, so halving the diameter leaves a quarter of the area and makes the fluid move four times faster.

### Step two: Bernoulli

p1 + ρ·v1²/2 = p2 + ρ·v2²/2 + ρ·g·(z2 − z1)

Solve it for p2. A faster stream or a higher outlet uses up pressure; a slower stream or a lower outlet gives some back.

### Example: water through a reducer

A horizontal line narrows from 4 cm to 2 cm. Water (1000 kg/m³) arrives at 2 m/s with a pressure of 200 kPa.

- Flow rate: 2.51 L/s
- Outlet velocity: 8 m/s
- Outlet pressure: **170 kPa**
- Pressure change: −30 kPa

The entire drop pays for the added speed, because the height does not change.

### Adding elevation

Keep the diameter at 5 cm, start at 300 kPa and 3 m/s, and raise the outlet by 10 m using g = 10 m/s². The velocity stays at 3 m/s, so the 100 kPa loss comes purely from lifting the water, and you arrive with 200 kPa.

### Entering your numbers

Diameters go in centimeters, speed in meters per second, pressure in kilopascals and height in meters. The height change is outlet minus inlet, so a downhill run takes a negative value. If your pipe size is in inches or your pressure in psi, convert before typing.

### Where the model stops

- No wall friction, fittings or valves: a real line usually delivers less pressure than shown.
- No pump or turbine between the two sections.
- The fluid must be incompressible, so gases at high speed are not covered.
- Flow is assumed steady and the velocity uniform across each section.
- A negative absolute pressure in the output means the inputs describe a flow that cannot exist as a continuous liquid.

Treat the answer as the ideal case. It suits homework and first estimates, not the final sizing of equipment.
