---
tema: calc-plano-inclinado-rozamiento-en-us
titulo: Will the block slide? Forces on a ramp, step by step
h1: Inclined plane calculator with friction and acceleration
titulo_seo: Inclined Plane Calculator with Friction and Acceleration
descripcion: Enter mass, angle and both friction coefficients to get weight components, normal force, whether the block slides and how fast it reaches the bottom.
entradilla: A block is released from rest on a ramp. The calculator first decides whether it moves, then works out the acceleration and the trip down.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Ramp problems are two questions stacked on top of each other. Does the block break loose? Only if it does is there any motion to describe. Skipping the first question is how students end up with a box that accelerates uphill on its own.

### Split the weight

Tilt your axes to match the slope. Gravity then has one part along the surface, m·g·sin θ, and one pressing into it, m·g·cos θ. The second equals the normal force, since nothing moves perpendicular to the ramp.

### The static check

Compare tan θ with the static coefficient. If the tangent is not larger, friction matches the downhill pull and the acceleration is zero. Otherwise the block slides, the kinetic coefficient takes over and

a = g (sin θ − μk cos θ)

### One ramp, two surfaces

Take a 10 kg block on a 30 degree incline with g = 10 m/s². The downhill component is 50 N and the normal force 86.60 N.

On the slick surface (static 0.5, kinetic 0.2) it slides. Kinetic friction is 17.32 N, acceleration **3.27 m/s²**, and over a 2 meter ramp it arrives after 1.11 seconds at 3.62 m/s.

On the grippy surface (static 0.8, kinetic 0.6) friction could supply up to 69.28 N, more than the 50 N required. It supplies only 50 N, and the block **stays put**. Note that static friction is not automatically at its maximum.

### Useful limiting cases

With both coefficients at zero, the same 30 degree ramp gives 5 m/s², exactly half of g here, and a 10 meter run ends after 2 seconds at 10 m/s. On a flat surface, angle zero, the normal force is the full 100 N and friction is zero because nothing is trying to move the block.

### Scope

The model assumes a rigid block, a straight ramp of constant angle and coefficients that stay fixed with speed. It starts from rest, so a block already given a push, uphill or down, is outside what it solves. It treats sliding only, so rolling balls or cylinders are outside it. Forces from ropes, motors or a person pushing are not included. Enter mass in kilograms; if a homework problem gives pounds, convert before typing.
