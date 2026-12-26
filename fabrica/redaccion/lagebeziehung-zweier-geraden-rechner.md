---
tema: calc-posicion-relativa-rectas-de
titulo: Schneiden, parallel oder identisch? So entscheidet die Determinante
h1: Lagebeziehung zweier Geraden berechnen: Schnittpunkt und Winkel
titulo_seo: Lagebeziehung zweier Geraden: Rechner mit Schnittwinkel
descripcion: Prüfen Sie, ob zwei Geraden in der Ebene sich schneiden, parallel oder identisch sind. Mit Determinante, Schnittpunkt, Winkel und durchgerechnetem Beispiel.
entradilla: Geben Sie die Koeffizienten beider Geraden in der Form ax + by + c = 0 ein. Sie erfahren die Lage und gegebenenfalls Schnittpunkt und Schnittwinkel.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Zwei Geraden in der Ebene können sich nur auf drei Arten zueinander verhalten: Sie haben genau einen gemeinsamen Punkt, gar keinen oder unendlich viele. Welcher Fall vorliegt, lässt sich ohne Zeichnung ausrechnen.

### Erst die Determinante

Bilden Sie **det = a₁b₂ − a₂b₁**. Ist der Wert nicht null, schneiden sich die Geraden, und es gilt:

- x = (b₁c₂ − b₂c₁)/det
- y = (a₂c₁ − a₁c₂)/det

Ist det = 0, verlaufen die Richtungen gleich. Dann entscheidet der konstante Term: Sind alle drei Koeffizienten der einen Gleichung ein Vielfaches der anderen, handelt es sich um dieselbe Gerade, sonst um echte Parallelen.

### Ein Paar mit rechtem Winkel

Gesucht ist die Lage von 3x − 4y + 5 = 0 und 4x + 3y − 10 = 0.

Die Determinante beträgt 25, also gibt es einen Schnittpunkt. Einsetzen in die Formeln liefert x = 1 und y = 2. Der Schnittwinkel ist 90°. Das sehen Sie auch daran, dass a₁a₂ + b₁b₂ verschwindet: In tan θ = |det|/|a₁a₂ + b₁b₂| steht dann eine Null im Nenner, und der Winkel wird direkt als rechter Winkel angegeben.

### Die Fälle ohne Schnittpunkt

Bei x + 2y − 4 = 0 und 2x + 4y + 6 = 0 ist die Determinante null. Die linken Seiten passen mit dem Faktor 2 zueinander, die Konstanten aber nicht: Die Geraden sind parallel.

Anders bei x − 3y + 2 = 0 und −2x + 6y − 4 = 0. Hier lässt sich die zweite Gleichung vollständig durch Multiplikation der ersten mit −2 erzeugen. Beide beschreiben eine einzige Gerade.

### Vor der Eingabe beachten

Liegt eine Gleichung als y = mx + n vor, bringen Sie zuerst alles auf eine Seite und achten Sie auf die Vorzeichen. In jeder Geradengleichung darf höchstens einer der Koeffizienten a und b null sein, sonst beschreibt sie keine Gerade. Senkrechte Geraden wie x − 4 = 0 sind in dieser Form problemlos möglich.

Der Rechner arbeitet ausschließlich in der Ebene. Windschiefe Geraden im Raum, die weder parallel sind noch sich treffen, gehören nicht dazu und verlangen eine Vektorrechnung mit drei Koordinaten. Gerundete Koeffizienten können außerdem aus zwei fast parallelen Geraden rechnerisch parallele machen.
