---
tema: calc-conversor-velocidad-angular-de
titulo: Drehzahl und Winkelgeschwindigkeit ineinander umrechnen
h1: Drehzahl in rad/s umrechnen: Winkelgeschwindigkeit online
titulo_seo: Drehzahl in rad/s umrechnen: U/min, Grad pro s und Hz
descripcion: Rechnen Sie Drehzahlen zwischen Umdrehungen pro Minute, rad/s, Grad pro Sekunde und Hertz um. Mit Formeln, Beispielen und Hinweis zum Vorzeichen.
entradilla: Ein Wert genügt: Der Rechner zeigt dieselbe Drehbewegung in allen vier gebräuchlichen Angaben.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Auf Motoren steht meist die Drehzahl pro Minute, in Physikformeln braucht man dagegen die Winkelgeschwindigkeit ω in Radiant pro Sekunde. Beide beschreiben dieselbe Bewegung.

### Umweg über die Sekunde

Das Werkzeug rechnet jede Eingabe zuerst in Umdrehungen pro Sekunde um. Von dort aus gilt:

- 1/min = 60 · U/s
- rad/s = 2π · U/s
- °/s = 360 · U/s
- Hz = U/s

Eine volle Umdrehung entspricht 2π, also rund 6,28 Radiant.

### Von Hertz zur Drehzahl

Dreht sich eine Welle mit 50 Hz, sind das 3.000 Umdrehungen pro Minute. Die Winkelgeschwindigkeit beträgt 314,16 rad/s, in Gradmaß 18.000 °/s.

### Kleine Werte

Wer 1 rad/s eingibt, erhält 9,55 pro Minute, 57,30 °/s und 0,16 Hz. Bei 90 °/s, einer Vierteldrehung je Sekunde, sind es 15 Umdrehungen pro Minute oder 1,57 rad/s.

### Linkslauf und Stillstand

Negative Eingaben bleiben negativ und lassen sich als Drehung in Gegenrichtung deuten: −45 pro Minute ergeben −270 °/s, −4,71 rad/s und −0,75 Hz. Null bleibt in jeder Einheit null.

### Weiterrechnen mit ω

Die Bahngeschwindigkeit eines Punktes im Abstand r von der Achse ist v = ω · r. Setzen Sie r in Metern ein, erhalten Sie Meter pro Sekunde. Für diesen Schritt muss ω in rad/s vorliegen; mit der Drehzahl pro Minute käme ein viel zu großer Wert heraus.

### Faustzahl für den Überschlag

Weil 1 rad/s ungefähr 9,55 Umdrehungen pro Minute entspricht, können Sie im Kopf grob prüfen, ob ein Ergebnis stimmt: Die Zahl vor der Einheit rad/s ist immer deutlich kleiner als die Drehzahl pro Minute, nämlich grob ein Zehntel davon. Weicht Ihr Wert stark ab, wurde vermutlich die falsche Ausgangseinheit gewählt oder mit 360 statt mit 2π gerechnet.

### Einschränkungen

Vorausgesetzt ist eine gleichförmige Drehung. Beim Anlaufen oder Bremsen ändert sich ω ständig, und ein einzelner Zahlenwert beschreibt nur einen Augenblick. Schlupf zwischen Riemen, Rad und Untergrund berücksichtigt der Rechner ebenfalls nicht. Verwechseln Sie außerdem die Drehfrequenz einer Welle nicht mit der Netzfrequenz eines Elektromotors; beide können voneinander abweichen.
