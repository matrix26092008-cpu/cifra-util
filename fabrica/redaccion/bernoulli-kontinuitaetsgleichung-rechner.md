---
tema: calc-continuidad-bernoulli-de
titulo: Rohrströmung mit Kontinuitätsgleichung und Bernoulli berechnen
h1: Bernoulli-Rechner mit Kontinuitätsgleichung für Rohre
titulo_seo: Bernoulli- und Kontinuitätsgleichung: Rechner für Rohre
descripcion: Volumenstrom, Austrittsgeschwindigkeit und Druck einer idealen Flüssigkeit im Rohr berechnen, auch bei anderem Durchmesser und Höhenunterschied.
entradilla: Aus zwei Durchmessern, Geschwindigkeit, Druck, Dichte und Höhendifferenz ergibt sich, was am zweiten Rohrquerschnitt passiert.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Wird ein vollständig gefülltes Rohr enger, muss die Flüssigkeit schneller werden. Das verlangt die Kontinuitätsgleichung. Wie sich dabei der Druck ändert, beschreibt das Gesetz von Bernoulli, hier ohne Reibung an der Rohrwandung.

### Die beiden Gleichungen

- Kontinuität: Q = v1·A1 = v2·A2
- Bernoulli: p1 + ρ·v1²/2 = p2 + ρ·v2²/2 + ρ·g·(z2 − z1)

Beim runden Rohr wächst die Fläche mit dem Quadrat des Durchmessers. Halbieren Sie den Durchmesser, strömt die Flüssigkeit viermal so schnell.

### Rechenbeispiel mit Gefälle

Eine Flüssigkeit mit der Dichte 800 kg/m³ fließt durch ein Rohr, das sich von 6 cm auf 3 cm verjüngt und dabei 2 m nach unten führt. Am Eintritt herrschen 1,5 m/s und 120 kPa, gerechnet wird mit g = 10 m/s².

1. Der Volumenstrom beträgt 4,24 l/s.
2. Die Geschwindigkeit steigt auf 6 m/s.
3. Am Austritt ergibt sich ein Druck von **122,50 kPa**.

Obwohl das Rohr enger wird, liegt der Druck um 2,50 kPa höher als am Anfang. Der Höhenverlust liefert etwas mehr Energie, als die Beschleunigung verbraucht.

### Sonderfall ruhende Flüssigkeit

Setzen Sie die Geschwindigkeit auf 0, fallen die kinetischen Terme weg. Liegt der zweite Punkt 1 m tiefer, steigt der Druck bei Wasser um 9,81 kPa, von 101,33 kPa auf 111,13 kPa. Das ist der hydrostatische Anteil der Gleichung.

### Vorzeichen und Einheiten

Durchmesser geben Sie in Zentimetern ein, Drücke in Kilopascal. Die Höhendifferenz zählt vom ersten zum zweiten Querschnitt: nach oben positiv, nach unten negativ. Verwenden Sie für beide Drücke denselben Bezug, also entweder absolut oder als Überdruck.

### Was nicht berücksichtigt wird

- Reibungsverluste in geraden Stücken, Krümmern und Ventilen
- Pumpen oder Turbinen zwischen den Querschnitten
- kompressible Strömungen, etwa schnelle Gase
- zeitlich veränderliche Vorgänge wie das Anfahren einer Anlage

In einer echten Leitung fällt der Druck deshalb meist stärker ab als berechnet. Für Physikaufgaben und eine erste Abschätzung passt das Modell; für die Auslegung einer Anlage braucht es eine Verlustrechnung.
