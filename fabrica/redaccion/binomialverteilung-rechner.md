---
tema: calc-distribucion-binomial-de
titulo: Bernoulli-Ketten durchrechnen und richtig ablesen
h1: Binomialverteilung-Rechner: einzeln und kumuliert
titulo_seo: Binomialverteilung-Rechner mit kumulierten Werten online
descripcion: Binomialverteilung berechnen: P(X = k), höchstens k und mindestens k, dazu Erwartungswert, Varianz und Standardabweichung samt Säulendiagramm für die Oberstufe.
entradilla: Für eine Bernoulli-Kette mit n Versuchen und Trefferwahrscheinlichkeit p liefert der Rechner die Einzelwahrscheinlichkeit, beide Summen und die Kenngrößen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-22
---

In der Oberstufe begegnet Ihnen die Binomialverteilung immer dann, wenn derselbe Zufallsversuch mit zwei Ausgängen mehrfach wiederholt wird: Treffer oder Niete, defekt oder in Ordnung. Entscheidend ist, dass die Trefferwahrscheinlichkeit konstant bleibt und die Durchgänge einander nicht beeinflussen.

### Die Bernoulli-Formel

P(X = k) = C(n, k)·p^k·(1 − p)^(n − k)

Der Binomialkoeffizient C(n, k) gibt an, wie viele Pfade im Baumdiagramm genau k Treffer enthalten. Der Rest ist die Wahrscheinlichkeit eines einzelnen solchen Pfades. Dazu kommen zwei Kenngrößen: der Erwartungswert E(X) = n·p und die Varianz V(X) = n·p·(1 − p). Die Wurzel aus der Varianz ist die Standardabweichung.

### Beispiel mit zwei Versuchen

Ein Glücksrad zeigt mit der Wahrscheinlichkeit 0,3 ein Gewinnfeld. Sie drehen zweimal. Wie wahrscheinlich sind zwei Gewinne?

Geben Sie n = 2, p = 0,3 und k = 2 ein. Das Ergebnis lautet 0,09: Beide Drehungen müssen gelingen, und es gibt dafür nur einen Pfad. Der Erwartungswert liegt bei 0,60 Gewinnen, die Varianz bei 0,42 und die Standardabweichung bei etwa 0,65.

Zum Vergleich ein größerer Fall: Bei zehn Münzwürfen (p = 0,5) beträgt die Wahrscheinlichkeit für genau fünfmal Kopf rund 0,25, für höchstens fünfmal rund 0,62.

### Höchstens, mindestens, genau

Die Aufgabenformulierung bestimmt, welche Zeile Sie brauchen:

- „genau k“: die Einzelwahrscheinlichkeit
- „höchstens k“: die Summe von null bis k
- „mindestens k“: die Summe von k bis n
- „weniger als k“: höchstens-Wert für k − 1
- „mehr als k“: mindestens-Wert für k + 1

Eine Falle: Höchstens und mindestens ergeben zusammen nicht 1, weil der Wert k in beiden Summen steckt.

### Wo das Modell endet

Ziehen ohne Zurücklegen aus einer kleinen Menge ist keine Bernoulli-Kette, denn p ändert sich von Zug zu Zug. Auch mehr als zwei Ausgänge passen erst, wenn Sie sie zu „Treffer“ und „kein Treffer“ zusammenfassen. Die Zahl der Versuche muss eine positive ganze Zahl sein, p liegt zwischen 0 und 1 und k darf n nicht übersteigen. Einen Hypothesentest führt die Seite nicht durch. Sehr kleine Werte erscheinen in Exponentialschreibweise, und das Säulendiagramm zeigt bei langen Ketten nur den Bereich rund um den Erwartungswert und Ihr k.
