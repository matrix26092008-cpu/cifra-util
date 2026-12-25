---
tema: calc-muelle-oscilador
titulo: Cuánto tarda en oscilar una masa colgada de un muelle
h1: Periodo de un muelle: calculadora del sistema masa-resorte
titulo_seo: Calculadora del periodo de un muelle: sistema masa-resorte
descripcion: Calcula periodo, frecuencia y pulsación de un oscilador masa-muelle, o despeja la masa o la constante elástica. Fórmula, ejemplos y condiciones de validez.
entradilla: Con la masa y la constante del muelle sale el periodo; y si mides el periodo, puedes averiguar la masa o la rigidez que desconoces.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Tira de una masa sujeta a un resorte y suéltala: irá y vendrá con un ritmo propio. El tiempo de una ida y vuelta completa es el periodo, T = 2π·√(m/k), con m en kilogramos y k en newtons por metro.

### Qué influye y qué no

Más masa significa más inercia y oscilaciones lentas. Un muelle más rígido, con k mayor, tira con más fuerza y acorta el ciclo. La amplitud, en cambio, no aparece en la fórmula: mientras el muelle obedezca la ley de Hooke, estirarlo un poco más no altera el periodo.

La raíz cuadrada tiene consecuencias. Para duplicar T no basta con duplicar la masa; hay que multiplicarla por 4.

### Tres valores para comparar

- 0,5 kg con 200 N/m: 0,31 s, 3,18 Hz y una pulsación de 20,00 rad/s.
- 1 kg con 100 N/m: 0,63 s.
- 2 kg con 50 N/m: **1,26 s**.

Del primero al último la masa crece y la rigidez baja, y ambas cosas empujan en la misma dirección.

### Despejar las incógnitas

Para la masa, m = k·T²/(4π²). Si un muelle de 10 N/m tarda 2 s en cada ciclo, lleva colgados 1,01 kg y su frecuencia es 0,50 Hz.

Para la constante, k = 4π²·m/T². Una masa de 0,25 kg con periodo de 0,5 s implica 39,48 N/m y 2,00 Hz.

En el laboratorio es habitual cronometrar 10 oscilaciones seguidas y dividir: el error de reacción al pulsar el cronómetro se reparte entre todas.

### Condiciones de validez

Se supone un muelle sin masa, sin rozamiento y sin superar su límite elástico. Un resorte pesado añade inercia y alarga el periodo medido; el aire y las pérdidas internas van reduciendo la amplitud. Colgado en vertical, el peso solo desplaza la posición de equilibrio, sin cambiar T. No confundas este sistema con el péndulo simple, cuyo periodo depende de la longitud y de la gravedad, y no de la masa. Si tu medida se aleja mucho del cálculo, revisa primero las unidades: los gramos deben pasarse a kilogramos.
