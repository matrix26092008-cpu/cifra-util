---
tema: calc-principio-arquimedes-en-us
titulo: Why a submerged object seems lighter
h1: Buoyant force calculator using Archimedes’ principle
titulo_seo: Buoyant Force Calculator Based on Archimedes’ Principle
descripcion: Calculate buoyant force, true weight and apparent weight of an object in a fluid, and check whether it floats and how much of its volume stays submerged.
entradilla: Give the object's volume and density, the fluid density and gravity. You get the upward force in newtons and the verdict on sinking or floating.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Hang a metal block from a spring scale, lower it into a tank, and the reading drops. Nothing happened to its mass. The fluid is now pushing upward with a force equal to the weight of the fluid the block shoved aside.

### The equation behind it

**E = ρ_f · V_sum · g**

ρ_f is the fluid density, V_sum the volume below the surface and g the gravitational acceleration. Apparent weight is true weight minus E. The object's own density does not appear in the buoyant force for a fully submerged body; it matters for the weight and for deciding what the body does when released.

### Sinking example

A 1-liter object with a density of 2700 kg/m³ sits in a fluid of 1000 kg/m³, with g = 10 m/s².

| Quantity | Value |
| --- | --- |
| True weight | 27.00 N |
| Buoyant force | 10.00 N |
| Apparent weight | 17.00 N |

Since the object is denser than the fluid, all of it stays under and the scale still registers a load.

### Floating example

Now use 2 liters at 500 kg/m³ in the same fluid, with g set to standard gravity. The object rises until the displaced fluid weighs as much as it does: a force of 9.81 N, apparent weight 0.00 and exactly 50.00 percent submerged. Pushing the whole thing under would raise the force to 19.61 N.

That gives a quick test for floating bodies: the submerged fraction equals object density divided by fluid density.

### Limits of the model

The calculator treats a solid body, or uses its average density, in a fluid at rest. It ignores surface tension, drag while the object moves and any change in fluid density with depth. For a hollow shape, enter total mass over total enclosed volume. It also cannot tell you whether a floating object will stay upright or roll over, because stability depends on shape. Weights here are in newtons, not pounds-force, so convert afterward if your class or project uses customary units.
