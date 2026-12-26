---
tema: calc-tercera-ley-kepler-us
titulo: How orbit size and orbital period depend on each other
h1: Kepler's third law calculator for period, distance and mass
titulo_seo: Kepler's Third Law Calculator: Period, Orbit and Mass
descripcion: Solve for orbital period, semi-major axis or central mass, or compare two orbits around the same body. Includes worked numbers and the model's limits.
entradilla: Predict how the period changes when the orbital distance changes, or work backward to the mass of the body being orbited.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A wider orbit takes longer, and not only because the path is longer: the object also moves more slowly. Kepler's third law puts a number on that relationship:

**T² = 4π²·a³ / (G·M)**

T is the period, a the semi-major axis, M the central mass and G the gravitational constant. Distances go in kilometers and periods come out in days.

### Predict, then check

The most instructive mode compares two orbits around one body, where G and M cancel out:

**T₁² / a₁³ = T₂² / a₂³**

Start with an orbit of 1,000,000 km that takes 10 days. Move out to 4,000,000 km, 4 times as far. The distance ratio is cubed and then square-rooted, so the period grows by a factor of 8.00, to **80.00 days**. At 9,000,000 km the factor is 27.00 and the period is 270.00 days. Try guessing before you press the button; most people expect the period to scale directly with distance.

### Solving for one unknown

With a single orbit you can find:

- **Period**: a distance of 384,400 km with a mass entry of 5.97 gives 27.45 days at about 1.02 km/s.
- **Mass**: the same distance with a period of 27.32 days gives 6.03 in the calculator's mass unit.
- **Semi-major axis**: supply mass and period and the distance is returned.

### When the law needs care

The formula treats the orbiting object as tiny next to the central one. If the two masses are comparable, their sum belongs in the equation, and this tool does not add it for you.

It also ignores tugs from other bodies, atmospheric drag, the bulge of a spinning planet and relativistic effects. For an elongated orbit, enter the semi-major axis, not the closest or farthest distance. The speed shown is an average based on a circle of radius a, so an object on an eccentric path will be faster near one end and slower near the other.
