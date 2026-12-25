---
tema: calc-conversor-aceleracion-en-us
titulo: From g-force to ft/s²: how the acceleration math works
h1: Acceleration converter: m/s², g, ft/s², km/h/s and Gal
titulo_seo: Acceleration Converter: m/s², g-Force, ft/s² and Gal
descripcion: Convert acceleration between m/s², standard gravity (g), ft/s², km/h per second and Gal. See the pivot formula, a worked example and what it cannot do.
entradilla: Type a value, pick the unit you have and the unit you want. Behind the screen, every conversion takes a short detour through meters per second squared.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Acceleration tells you how fast a velocity changes. A physics class in the United States usually writes it in m/s² or ft/s², a car review may talk about g's, and a geophysics report can use the Gal. The converter lets you move among those five units without hunting for a table.

### One pivot unit

Instead of storing a separate factor for every possible pair, the calculator first rewrites your number in m/s² and then divides by the size of the target unit:

**result = value × factor of the source ÷ factor of the target**

Each factor is simply how many m/s² fit in one of that unit. The Gal equals one hundredth of a m/s². Standard gravity is a fixed, agreed value of about 9.81 m/s², the foot is defined exactly in terms of the meter, and km/h per second is a m/s² divided by about 3.6.

### Worked example: 10 ft/s²

Suppose a homework problem states that a cart speeds up at 10 ft/s². Converted to metric, that is **3.05 m/s²**. The same motion can also be described as:

- 10.97 km/h gained every second
- 0.31 g
- 304.80 Gal

Read the second line this way: after one second, the cart is moving almost 11 km/h faster than it was.

### Negative values

A minus sign is accepted and carried through. Enter -5 m/s² and you get -18.00 km/h/s, which is -0.51 g or -16.40 ft/s². The sign only reflects the direction you chose as positive; in a braking problem it normally means the speed is dropping.

### What the number does not tell you

- It converts a single acceleration value. It does not work out acceleration from speeds, distances or times.
- "g" here is the standard value, not the gravity measured at your town or altitude.
- A g-force quoted for a ride or a crash may be a peak or an average. The conversion cannot tell which one you typed.
- Results are shown with two decimals, so a very small acceleration can appear as 0.00 in a large unit. Switching to Gal usually makes it readable.

For a quick sanity check, remember that 1 g comes out as 32.17 ft/s². If your converted figure is far from what that ratio suggests, look again at which unit you selected on each side.
