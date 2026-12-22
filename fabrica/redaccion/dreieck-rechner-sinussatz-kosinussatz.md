---
tema: calc-resolver-triangulo-de
titulo: Sinus, Kosinus oder Tangens? Dreiecke sicher berechnen
h1: Dreieck-Rechner: Seiten und Winkel mit Sinussatz und Kosinussatz
titulo_seo: Dreieck berechnen: Sinussatz, Kosinussatz und Fläche
descripcion: Dreieck berechnen mit Sinussatz, Kosinussatz und Tangens: Geben Sie bekannte Seiten und Winkel ein und erhalten Sie fehlende Werte, Umfang und Fläche.
entradilla: Sie nennen die bekannten Größen, der Rechner ergänzt die übrigen Seiten und Winkel samt Umfang und Fläche.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Die erste Frage lautet immer: Hat das Dreieck einen rechten Winkel? Davon hängt ab, wie viel Aufwand die Rechnung macht.

### Mit rechtem Winkel

Dann genügen die Seitenverhältnisse. Der Sinus setzt die Gegenkathete zur Hypotenuse ins Verhältnis, der Kosinus die Ankathete zur Hypotenuse, der Tangens die Gegenkathete zur Ankathete.

Ein Beispiel: Die Hypotenuse ist 10 lang, der Winkel α beträgt 30°. Daraus folgen die Gegenkathete a = 5,00, die Ankathete b = 8,66, der zweite spitze Winkel β = 60,00° und eine Fläche von **21,65**. Kennen Sie stattdessen eine Kathete von 5 und α = 45°, ist die andere Kathete ebenfalls 5,00, die Hypotenuse 7,07 und die Fläche 12,50.

### Ohne rechten Winkel

Jetzt braucht man die allgemeinen Sätze. Die Seite a liegt jeweils dem Winkel α gegenüber, b dem Winkel β, c dem Winkel γ.

- **Sinussatz:** a/sin α = b/sin β = c/sin γ. Er passt, sobald ein Paar aus Seite und Gegenwinkel bekannt ist.
- **Kosinussatz:** c² = a² + b² − 2ab·cos γ. Er ist das Mittel der Wahl bei drei Seiten oder bei zwei Seiten mit eingeschlossenem Winkel.
- **Fläche:** A = ½·a·b·sin γ, ganz ohne Höhe.

Bei a = 1, α = 30° und β = 90° liefert der Sinussatz b = 2,00 und c = 1,73; für γ bleiben 60,00°, die Fläche ist 0,87.

### Vorsicht bei der Konstellation SsW und sSw

Sind zwei Seiten und ein nicht eingeschlossener Winkel vorgegeben, entscheidet die Lage des Winkels. Liegt er der längeren Seite gegenüber, ist das Dreieck eindeutig. Liegt er der kürzeren gegenüber, kann es zwei Lösungen geben oder gar keine. Der Rechner zeigt in diesem Fall beide Varianten nebeneinander.

### Was Sie beachten sollten

Winkel werden in Grad eingegeben, nicht im Bogenmaß. Alle Längen müssen dieselbe Einheit haben, die Fläche erscheint dann im entsprechenden Quadratmaß. Drei Strecken, bei denen die längste mindestens so lang ist wie die beiden anderen zusammen, ergeben kein Dreieck und werden abgewiesen. Gerundet wird nur die Anzeige; wer mit den gezeigten Werten weiterrechnet, sollte kleine Abweichungen einkalkulieren. Für Bau und Vermessung zählt außerdem die Messgenauigkeit, die kein Rechner verbessern kann.
