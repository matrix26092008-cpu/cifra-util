---
tema: calc-conversor-velocidad-angular-en-gb
titulo: Revs per minute, radians per second and hertz
h1: Angular velocity converter: rpm, rad/s, °/s and Hz
titulo_seo: Angular Velocity Converter: rpm, rad/s, °/s and Hz
descripcion: Convert rotation speed between rpm, rad/s, degrees per second and hertz. Useful for engineering and physics questions on motors, wheels and turntables.
entradilla: Type a speed of rotation in one unit and read it in the other three, including negative values for reverse spin.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Rotation speeds are often quoted in revolutions per minute, while equations of rotational motion want radians per second. Moving between them is simple once everything is routed through revolutions per second.

### The four units

- **rpm** = 60 × rev/s
- **rad/s** = 2π × rev/s
- **°/s** = 360 × rev/s
- **Hz** = rev/s

One full turn is 2π radians, about 6.28, so a shaft doing 60 rpm turns once a second: 1 Hz, 6.28 rad/s or 360 degrees each second.

### A typical motor speed

At 3,000 rpm the shaft completes 50 revolutions every second. That is 314.16 rad/s, or 18,000 °/s. Use the radian figure in expressions such as v = ωr for the linear speed at the rim.

### Going the other way

An angular velocity of 1 rad/s equals 9.55 rpm, 57.30 °/s or 0.16 Hz. The first of these is a handy mental factor: multiply a value in rad/s by roughly 9.55 to estimate the rpm.

You may also meet degrees per second. A reading of 90 °/s is a quarter turn each second, which is 15 rpm or 1.57 rad/s.

### Direction of rotation

A minus sign is kept, so it can stand for the opposite sense of rotation. Entering −45 rpm returns −270 °/s, −4.71 rad/s and −0.75 Hz. Which way counts as positive is your choice; state it and stick with it throughout a calculation.

### Things to watch

The converter treats the speed as steady. During start-up or braking the value changes, and you would need the angular acceleration to describe that. It also converts only rotation: turning a wheel's speed into miles or kilometres per hour requires the radius of the tyre, and takes no account of slip.

Finally, Hz here means complete revolutions per second. The electrical supply frequency of a motor need not equal its shaft frequency.
