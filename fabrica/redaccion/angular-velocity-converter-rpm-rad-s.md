---
tema: calc-conversor-velocidad-angular-en-us
titulo: How to move between rpm, rad/s, deg/s and hertz
h1: RPM to rad/s converter, with degrees per second and Hz
titulo_seo: RPM to Rad/s Converter: Degrees per Second and Hertz
descripcion: Convert rpm to rad/s, degrees per second or revolutions per second. See the single pivot unit behind every result, a worked 3,000 rpm case and the limits.
entradilla: Enter one rotation speed, pick its unit and the unit you want. The same spin is then expressed on whichever scale your datasheet or homework uses.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

A motor nameplate talks in revolutions per minute, a physics problem in radians per second, and a sensor log may report degrees per second. All of them describe how fast something turns; only the yardstick changes.

### One pivot for every conversion

The converter does not keep a separate factor for each pair of units. It first turns your input into revolutions per second, then turns that figure into the unit you asked for:

- **rpm** = 60 times the revolutions per second
- **rad/s** = 2π times the revolutions per second
- **deg/s** = 360 times the revolutions per second
- **Hz** = the revolutions per second themselves

The factor 2π is the number of radians in a full turn, just as 360 is the number of degrees. The factor 60 comes only from swapping minutes for seconds.

### Worked case: a shaft at 3,000 rpm

Divide 3,000 by 60 and the shaft completes 50.00 revolutions every second, which is the value in hertz. Multiply those revolutions by 2π and you get **314.16 rad/s**. Multiply them by 360 instead and the same shaft sweeps 18,000.00 degrees each second.

Running the path backward works too. An input of 50 Hz returns 3,000.00 rpm, along with 314.16 rad/s.

### Small inputs that make good sanity checks

One radian per second equals 9.55 rpm, or 57.30 degrees per second. It is a handy mental anchor: a speed quoted in rad/s will look roughly ten times larger once written in rpm.

A speed of 90 degrees per second is a quarter turn each second, so the tool reports 0.25 Hz, 15.00 rpm and 1.57 rad/s.

### Negative values and direction

A minus sign is carried through every unit. Entering -45 rpm gives -270.00 deg/s, -4.71 rad/s and -0.75 Hz. The converter does not decide which way counts as positive; that is a convention you set, so keep it consistent across your calculation. Zero stays zero everywhere.

### What it does not tell you

The result is a unit change for a single speed. It says nothing about angular acceleration, torque or power, and it cannot find the linear speed at a rim because that needs a radius, which is not an input here. If your speed varies during a cycle, convert the instantaneous or the average value and label which one you used.

Rounding happens on display, to two decimal places. For a long chain of calculations, keep π in symbolic form until the final step, or your rounded intermediate values will drift slightly from the exact answer.
