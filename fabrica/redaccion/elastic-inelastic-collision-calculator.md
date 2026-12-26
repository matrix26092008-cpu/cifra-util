---
tema: calc-collision-1d-us
titulo: Bounce or stick: checking momentum conservation
h1: Elastic and inelastic collision calculator (1D)
titulo_seo: Elastic and Inelastic Collision Calculator: 1D Momentum
descripcion: Find final velocities for elastic or perfectly inelastic collisions between two objects, plus total momentum and kinetic energy before and after impact.
entradilla: A quick way to test your HS-PS2-2 homework: momentum should match on both sides of the impact, even when kinetic energy does not.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

When no net force acts on a system, its total momentum stays put. This tool applies that idea to two objects moving along one straight track and reports what each one does after they meet.

### What you type in

Pick the collision type, then give a mass and a starting velocity for each object. Use kilograms and meters per second so momentum comes out in kg·m/s and energy in joules. If your data is in pounds, convert it to kilograms first. Positive means one way along the track; negative means the other.

### Two sets of math

A perfectly inelastic hit leaves one combined object, so there is a single unknown: v = (m1 u1 + m2 u2) / (m1 + m2).

An elastic hit has two unknowns. The extra condition that kinetic energy is unchanged leads to v1 = ((m1 − m2) u1 + 2 m2 u2) / (m1 + m2) and v2 = ((m2 − m1) u2 + 2 m1 u1) / (m1 + m2).

### Example: a heavy cart catches opposing traffic

Cart A has 3 kg and rolls at 4 m/s. Cart B has 1 kg and comes toward it at −4 m/s. They latch on contact. The momentum is 8.00 kg·m/s and the shared final velocity is 2.00 m/s, still in Cart A's direction. Kinetic energy falls from 32.00 J to 8.00 J, a loss of 24.00 J.

### Example: a light object chasing a heavier one

Now a 1 kg puck at 6 m/s reaches a 3 kg puck gliding at 2 m/s, and they collide elastically. The light puck ends at 0.00 m/s while the heavy one speeds up to 4.00 m/s. Momentum reads 12.00 kg·m/s and energy stays at 24.00 J.

### Reading your results

- Matching momentum before and after is the test of your setup.
- The energy loss is zero for elastic cases and can be large for sticky ones.
- A final velocity of zero is a legitimate answer, not a glitch.

### Where it stops

Real collisions often land somewhere between these two ideals, and no coefficient of restitution is available here. Friction, ramps, spinning objects and two-dimensional deflections are also left out. The formulas return numbers for any inputs, so it is on you to confirm that the two objects are actually closing in on each other. For a lab report, compare measured speeds with these predictions and explain the gap with your setup's friction and timing uncertainty.
