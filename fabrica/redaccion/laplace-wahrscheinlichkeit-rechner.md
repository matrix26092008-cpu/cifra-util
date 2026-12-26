---
tema: calc-probabilidad-laplace-de
titulo: Zwei Laplace-Versuche, die einander nicht beeinflussen
h1: Laplace-Wahrscheinlichkeit für zwei unabhängige Ereignisse
titulo_seo: Laplace-Wahrscheinlichkeit berechnen: Schnitt, Vereinigung
descripcion: Günstige durch mögliche Ergebnisse, dazu Gegenereignis, Schnitt und Vereinigung zweier unabhängiger Ereignisse, erklärt an Würfel und Münze mit Zahlen.
entradilla: Geben Sie für A und B jeweils günstige und mögliche Ergebnisse ein und lesen Sie ab, wie wahrscheinlich „und“, „oder“ und „keines von beiden“ sind.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Bei einem Laplace-Experiment ist jedes Ergebnis gleich wahrscheinlich. Dann genügt ein Bruch: Anzahl der günstigen Ergebnisse geteilt durch die Anzahl der möglichen. Genau diese beiden Zahlen fragt der Rechner für jedes Ereignis ab.

### Würfel und Münze

A bedeute „der Würfel zeigt 5 oder 6“, also 2 von 6. B sei „Kopf“ bei einer Münze, 1 von 2. Daraus folgt:

- P(A) = 33,33 % und P(B) = 50,00 %
- beide treten ein: 16,67 %
- mindestens eines tritt ein: **66,67 %**
- keines tritt ein: 33,33 %
- genau eines tritt ein: 50,00 %

### Die Regeln dahinter

Das Gegenereignis erhält man durch 1 − P(A). Für den Schnitt werden bei Unabhängigkeit die Einzelwerte multipliziert: P(A∩B) = P(A) · P(B).

Für die Vereinigung reicht bloßes Addieren nicht. Der Fall, in dem beide eintreten, steckte sonst doppelt in der Summe. Deshalb gilt P(A∪B) = P(A) + P(B) − P(A∩B).

Am Kartenspiel sieht man den Unterschied gut: Mit 13 von 52 und 4 von 52 liefert „und“ nur 1,92 %, während „oder“ auf 30,77 % kommt. Gemeint sind hier zwei getrennte Ziehungen mit Zurücklegen oder aus zwei Decks.

### Wann der Rechner nicht passt

Die Formel für den Schnitt setzt Unabhängigkeit voraus. Ziehen Sie zwei Karten nacheinander ohne Zurücklegen, ändert die erste Ziehung die Ausgangslage für die zweite, und das Produkt der Einzelwerte ist falsch. Gleiches gilt, wenn A und B Eigenschaften desselben Wurfs sind.

Auch die Gleichwahrscheinlichkeit müssen Sie selbst prüfen. Bei einem gezinkten Würfel oder einer Reißzwecke führt das Abzählen nicht zum Ziel, dort helfen nur Versuchsreihen mit relativen Häufigkeiten.

Ein Tipp zur Kontrolle: Die Wahrscheinlichkeit für „keines von beiden“ und die für „mindestens eines“ müssen sich immer zu hundert Prozent ergänzen. Passt Ihre Handrechnung nicht dazu, steckt meist eine doppelt gezählte Schnittmenge dahinter.

Die Ränder verhalten sich wie erwartet: Ein sicheres Ereignis, etwa 6 von 6, macht die Vereinigung zu 100,00 %.
