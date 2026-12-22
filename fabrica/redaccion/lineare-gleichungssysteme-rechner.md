---
tema: calc-sistema-ecuaciones-2x2-de
titulo: Zwei Unbekannte, ein Schnittpunkt: Gleichungssysteme lösen
h1: Lineare Gleichungssysteme: Rechner für zwei Unbekannte
titulo_seo: Lineares Gleichungssystem lösen: Rechner mit x und y
descripcion: Lösen Sie lineare Gleichungssysteme mit zwei Unbekannten oder eine lineare Gleichung. Der Rechner erkennt auch keine und unendlich viele Lösungen.
entradilla: Tragen Sie die Koeffizienten ein. Sie erhalten x und y oder den Hinweis, dass es keine oder unbegrenzt viele Lösungen gibt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Wer zwei Gleichungen mit x und y vor sich hat, sucht im Grunde den Punkt, an dem sich zwei Geraden treffen. Genau dieses Bild hilft, auch die Sonderfälle zu verstehen.

### Eingabe in Normalform

Bringen Sie beide Zeilen auf die Gestalt a1·x + b1·y = c1 beziehungsweise a2·x + b2·y = c2. Vorzeichen gehören zum Koeffizienten, und eine fehlende Variable bedeutet eine Null im entsprechenden Feld.

### Das Determinantenverfahren

Zuerst entsteht D = a1·b2 − a2·b1. Ist D ungleich null, folgen die Lösungen aus x = Dx/D und y = Dy/D.

Für x + y = 10 und x − y = 2 ergibt sich D = −2, außerdem Dx = −12 und Dy = −8. Also ist **x = 6** und **y = 4**.

Ein zweiter Fall mit unbequemeren Vorzeichen: 3x + 4y = 2 und 5x − 2y = 12. Hier beträgt D = −26, die Lösung lautet x = 2 und y = −1. Setzen Sie beide Werte in die Ausgangsgleichungen ein, um die Probe zu machen.

### Wenn D null ist

Dann verlaufen die Geraden in dieselbe Richtung, und es kommt auf ihre Lage an:

- **Parallel und getrennt:** x + y = 1 und 2x + 2y = 5 widersprechen sich. Die Lösungsmenge ist leer.
- **Deckungsgleich:** x + y = 1 und 2x + 2y = 2 beschreiben dieselbe Gerade. Jeder ihrer Punkte erfüllt das System.

Auch eine Zeile wie 0·x + 0·y = 3 kann niemals stimmen und macht das ganze System unlösbar.

### Nur eine Gleichung

Im zweiten Modus löst der Rechner a·x + b = c, etwa 2x + 3 = 11 mit x = 4. Ist a gleich null, hängt alles am Rest: Bei 0·x + 5 = 5 passt jede Zahl, bei 0·x + 5 = 7 keine.

### Grenzen

Quadratische Terme, Produkte wie x·y, Wurzeln aus der Unbekannten oder eine dritte Variable verarbeitet der Rechner nicht. Klammern und Brüche müssen Sie vorher auflösen. Außerdem zeigt er weder das Einsetzungs- noch das Additionsverfahren Schritt für Schritt. Für Hausaufgaben eignet er sich deshalb als Kontrolle, nachdem Sie selbst gerechnet haben. Bei fast parallelen Geraden reagiert der Schnittpunkt empfindlich: Schon leicht gerundete Koeffizienten können ihn deutlich verschieben.
