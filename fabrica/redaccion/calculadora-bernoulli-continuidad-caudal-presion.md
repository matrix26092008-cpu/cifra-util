---
tema: calc-continuidad-bernoulli
titulo: Caudal y presión cuando una tubería cambia de diámetro
h1: Calculadora de Bernoulli y continuidad: caudal y presión
titulo_seo: Calculadora de Bernoulli: caudal, velocidad y presión
descripcion: Calcula el caudal, la velocidad de salida y la presión de un fluido ideal en una tubería que se ensancha, se estrecha o cambia de altura, con ejemplo.
entradilla: Con los dos diámetros, la velocidad y la presión de entrada, la densidad y el desnivel obtienes las condiciones en la segunda sección.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

En un conducto lleno, lo que entra por un extremo tiene que salir por el otro. De ahí parte la ecuación de continuidad, que fija la velocidad en cada sección. Después, el teorema de Bernoulli dice cuánta presión queda.

### Primero la velocidad, luego la presión

El caudal es Q = v1·A1 = v2·A2. Como la sección circular crece con el cuadrado del diámetro, doblar el diámetro deja la velocidad en la cuarta parte.

Con v2 conocida se despeja p2 de:

p1 + ρ·v1²/2 = p2 + ρ·v2²/2 + ρ·g·(z2 − z1)

### Un ensanchamiento resuelto

Tomemos agua de 1.000 kg/m³ que circula a 8 m/s y 100 kPa por un tubo horizontal de 2 cm. El tubo pasa a tener 4 cm.

| Magnitud | Entrada | Salida |
|---|---|---|
| Diámetro | 2 cm | 4 cm |
| Velocidad | 8 m/s | 2 m/s |
| Presión | 100 kPa | 130 kPa |

El caudal es de 2,51 L/s en ambas secciones y la presión sube **30 kPa**. Puede parecer raro que aumente «cuesta abajo» del flujo, pero la energía que el agua pierde en movimiento reaparece como presión.

### El efecto Venturi es el caso contrario

Si la conducción se estrecha, el fluido se acelera y la presión baja. Los instrumentos que aprovechan este fenómeno relacionan esa caída con el caudal.

### Qué introducir

- Diámetros en centímetros.
- Velocidad de entrada en m/s y presión en kPa.
- Densidad del fluido en kg/m³.
- Desnivel z2 − z1 en metros, con signo negativo si la salida queda más baja.
- Valor de la gravedad.

### Cuándo no fiarse del resultado

El modelo es el de un fluido ideal: sin viscosidad, incompresible y en régimen estacionario. No resta las pérdidas por rozamiento en tramos largos, codos o llaves, ni añade la energía de una bomba. Tampoco sirve para gases a gran velocidad. En una instalación real la presión de salida suele ser inferior a la calculada, de modo que úsalo para entender el comportamiento o resolver ejercicios, no para dimensionar. Una presión absoluta negativa indica datos imposibles para un líquido continuo.
