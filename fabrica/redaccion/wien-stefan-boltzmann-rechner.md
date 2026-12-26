---
tema: calc-cuerpo-negro-de
titulo: Temperatur, Farbe und abgestrahlte Leistung eines Schwarzen Körpers
h1: Wien und Stefan-Boltzmann Rechner für den Schwarzen Körper
titulo_seo: Wien- und Stefan-Boltzmann-Rechner: Schwarzer Körper
descripcion: Berechnen Sie zu Temperatur oder Wellenlängenmaximum die Strahlung eines Schwarzen Körpers: Wiensches Verschiebungsgesetz und Stefan-Boltzmann-Gesetz.
entradilla: Geben Sie die Temperatur oder die Wellenlänge des Strahlungsmaximums an, dazu die Fläche. Sie erhalten die jeweils fehlende Größe und die Leistung.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

In der Astrophysik lässt sich aus dem Licht eines Sterns auf dessen Oberflächentemperatur schließen. Grundlage ist das Modell des Schwarzen Körpers, der alle Strahlung absorbiert und ein Spektrum aussendet, das nur von seiner Temperatur abhängt.

### Wo liegt das Maximum?

Das Wiensche Verschiebungsgesetz lautet **λmax = b/T**, mit b ≈ 2.897,77 µm·K. Je heißer der Körper, desto kurzwelliger ist das Maximum seines Spektrums.

### Wie viel wird abgestrahlt?

Nach Stefan und Boltzmann gilt **P/A = σT⁴**. Links steht die Leistung je Quadratmeter Oberfläche, σ ist die Stefan-Boltzmann-Konstante. Die Temperatur muss in Kelvin angegeben werden.

Die vierte Potenz hat große Folgen: Bei doppelter Temperatur strahlt jeder Quadratmeter das Sechzehnfache ab.

### Beispiel: 5.800 Kelvin

Für T = 5.800 K und eine Fläche von 2 m² ergibt sich:

- Maximum bei 499,62 nm,
- Abstrahlung je Fläche von 64.168.769,43 W/m²,
- Gesamtleistung von 128.337.538,87 W.

### Vergleich mit kühleren Körpern

| Temperatur | Maximum | Abstrahlung je m² |
|---|---|---|
| 300 K | 9.659,24 nm | 459,30 W |
| 1.000 K | 2.897,77 nm | 56.703,74 W |
| 3.000 K | 965,92 nm | 4.593.003,28 W |

### Rückwärts rechnen

Ist nur das Maximum bekannt, löst man nach T auf. Liegt es bei 10.000 nm, gehört dazu eine Temperatur von 289,78 K. Bei einer Fläche von 0,5 m² beträgt die Leistung dann 199,91 W.

### Was das Modell nicht abdeckt

Wirkliche Oberflächen strahlen weniger als ein idealer Schwarzer Körper. Um sie zu beschreiben, bräuchte man ihren Emissionsgrad, der hier nicht eingeht. Außerdem gibt der Rechner nur die abgegebene Strahlung an. Was ein Körper gleichzeitig aus seiner Umgebung aufnimmt, ziehen Sie gegebenenfalls selbst ab.

Das Wellenlängenmaximum ist zudem nicht mit der wahrgenommenen Farbe gleichzusetzen: Das Spektrum ist breit, und das Auge bewertet die Anteile unterschiedlich. Fläche und Temperatur sollten für den gesamten Körper einheitlich sein, sonst rechnen Sie Teilflächen getrennt und addieren die Leistungen.
