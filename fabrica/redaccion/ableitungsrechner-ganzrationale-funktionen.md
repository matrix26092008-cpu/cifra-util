---
tema: calc-derivada-polinomio-de
titulo: Vom Koeffizienten zur Tangentengleichung
h1: Ableitungsrechner für ganzrationale Funktionen mit Tangente
titulo_seo: Ableitungsrechner: ganzrationale Funktion und Tangente
descripcion: Geben Sie die Koeffizienten und eine Stelle x ein: Sie erhalten die erste Ableitung, die Steigung und die Tangentengleichung samt Graph der Funktion.
entradilla: Koeffizienten eintippen, Stelle wählen, Tangente ablesen. So lässt sich eine Hausaufgabe zur Differentialrechnung Schritt für Schritt nachprüfen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### Was hinter der Rechnung steckt

Eine ganzrationale Funktion ist eine Summe von Potenzen mit Vorfaktoren. Beim Ableiten wandert jeder Exponent als Faktor nach vorn und sinkt anschließend um eins. Aus c·xᵏ wird also k·c·xᵏ⁻¹, und das konstante Glied fällt ganz weg. Weil Summen gliedweise abgeleitet werden dürfen, genügt diese eine Regel zusammen mit der Faktorregel.

Für die Tangente an der Stelle a brauchen Sie zwei Werte: die Steigung m = P′(a) und den Funktionswert P(a). Der y-Achsenabschnitt ergibt sich dann aus n = P(a) − m·a.

### Durchgerechnet: P(x) = x³ − 3x + 2

In das Eingabefeld gehört „1 0 -3 2“. Die Null steht für das fehlende quadratische Glied; wer sie vergisst, rechnet mit einer anderen Funktion.

- Ableitung: P′(x) = 3x² − 3
- Stelle: a = 2
- Funktionswert: P(2) = 4
- Steigung: P′(2) = 9
- Achsenabschnitt: 4 − 9·2 = −14

Die Tangente lautet damit **y = 9x − 14**. Zur Probe setzen Sie x = 2 ein und erhalten wieder 4, die Gerade berührt den Graphen also am richtigen Punkt.

### Zwei Sonderfälle zum Testen

Bei der konstanten Funktion P(x) = 7 ist die Ableitung überall 0; die Tangente fällt mit dem Graphen zusammen und heißt y = 7. Auch eine lineare Funktion wie 2x − 5 ist ihre eigene Tangente, gleichgültig, welche Stelle Sie wählen.

### Grenzen des Werkzeugs

Sie können höchstens 7 Koeffizienten angeben, das reicht bis zum Grad 6. Brüche, Wurzeln, Exponential- oder Winkelfunktionen versteht das Feld nicht, ebenso wenig die Produkt- oder Kettenregel in unausmultiplizierter Form. Multiplizieren Sie Klammern daher vorher selbst aus. Ausgegeben wird die erste Ableitung; Extremstellen und Wendepunkte müssen Sie daraus selbst bestimmen. In einer Klausur zählt außerdem der Rechenweg, den Sie deshalb mitschreiben sollten.

Ein letzter Tipp zur Kontrolle: Der Graph zeigt Funktion und Gerade gemeinsam. Schneidet die Gerade die Kurve an der gewählten Stelle sichtbar schräg, statt sich anzuschmiegen, stimmt vermutlich die Reihenfolge Ihrer Koeffizienten nicht. Vergleichen Sie dann Eingabe und Funktionsterm Glied für Glied.
