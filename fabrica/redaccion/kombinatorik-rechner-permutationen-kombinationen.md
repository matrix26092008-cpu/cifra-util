---
tema: calc-combinatoria-de
titulo: Urnenmodell verstehen: Welche Abzählformel passt zur Aufgabe?
h1: Kombinatorik-Rechner für Permutationen und Kombinationen
titulo_seo: Kombinatorik-Rechner: Permutationen und Kombinationen
descripcion: Fakultät, Permutationen, Variationen und Kombinationen mit und ohne Wiederholung berechnen. Mit Urnenmodell, gelösten Beispielen und Hinweisen zu Grenzen.
entradilla: Wählen Sie die Art der Zählung, geben Sie n und k ein und erhalten Sie die exakte Anzahl samt Rechenweg.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-21
---

Eine Urne enthält n unterscheidbare Kugeln, und Sie ziehen k davon. Aus diesem einfachen Bild lassen sich die meisten Zählaufgaben der Schule ableiten. Entscheidend sind nur zwei Festlegungen: Wird die gezogene Kugel zurückgelegt, und spielt die Reihenfolge eine Rolle?

### Die Fälle im Überblick

- Reihenfolge wichtig, mit Zurücklegen: n^k
- Reihenfolge wichtig, ohne Zurücklegen: n!/(n − k)!
- Reihenfolge egal, ohne Zurücklegen: der Binomialkoeffizient n!/(k!·(n − k)!)
- Reihenfolge egal, mit Zurücklegen: (n + k − 1)!/(k!·(n − 1)!)

Hinzu kommt die Permutation n!, also das Anordnen sämtlicher Elemente.

### Beispiel: Geheimzahl und Zweierteam

Wie viele Geheimzahlen mit 4 Stellen gibt es? An jeder Stelle darf eine der 10 Ziffern stehen, auch mehrfach, und 1 2 ist etwas anderes als 2 1. Das ist die Variation mit Wiederholung: 10^4 ergibt 10.000 Möglichkeiten.

Ganz anders beim Zweierteam aus 5 Personen. Niemand kann doppelt gewählt werden, und wer zuerst genannt wird, ist gleichgültig. Der Binomialkoeffizient liefert 10. Würden die beiden Plätze dagegen verschiedene Ämter bedeuten, müssten Sie zur Variation ohne Wiederholung wechseln.

### Randfälle, die oft verwirren

Null Elemente lassen sich auf genau eine Weise anordnen, deshalb gilt 0! = 1. Ebenso gibt es nur eine Art, aus 7 Dingen keines auszuwählen. Sind alle 5 von 5 Plätzen zu besetzen, stimmt die Variation mit der Permutation überein und beträgt 120.

### Was der Rechner anzeigt

Neben der Anzahl sehen Sie den eingesetzten Term, die Stellenzahl des Ergebnisses und eine Tabelle, die alle fünf Zählarten für dieselben Werte nebeneinanderstellt. So fällt schnell auf, wie stark sich eine falsche Annahme auswirkt.

### Grenzen

Zulässig sind nur ganze Zahlen ab 0. Ohne Wiederholung darf k nicht größer als n sein, mit Wiederholung muss n mindestens 1 betragen. Sehr große Eingaben werden abgelehnt, und überlange Ergebnisse erscheinen in wissenschaftlicher Schreibweise. Aufgaben mit Zusatzbedingungen, etwa zwei Gäste, die nebeneinandersitzen sollen, löst das Werkzeug nicht direkt. Zerlegen Sie solche Probleme in Teilschritte und verknüpfen Sie die Anzahlen nach der Produkt- oder Summenregel. Ob alle Ergebnisse gleich wahrscheinlich sind, müssen Sie außerdem selbst prüfen.
