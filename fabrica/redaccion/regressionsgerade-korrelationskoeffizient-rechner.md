---
tema: calc-regresion-lineal-de
titulo: Ausgleichsgerade und Korrelation aus Wertepaaren
h1: Regressionsgerade und Korrelationskoeffizient berechnen
titulo_seo: Regressionsgerade berechnen: Rechner mit Korrelation r
descripcion: Wertepaare eingeben und Steigung, Achsenabschnitt, Korrelationskoeffizient r sowie einen Schätzwert erhalten, erklärt nach der Methode kleinster Quadrate.
entradilla: Aus Ihren Messpaaren entsteht die Gerade, die am besten passt, zusammen mit einem Maß dafür, wie eng die Punkte ihr folgen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Messwerte aus einem Versuch liegen selten exakt auf einer Linie. Die Methode der kleinsten Quadrate sucht diejenige Gerade, bei der die quadrierten senkrechten Abstände aller Punkte in der Summe möglichst klein werden.

### Der Rechenweg

Nach den Mittelwerten x̄ und ȳ bildet man drei Summen: Sxx aus den quadrierten Abweichungen in x, Syy entsprechend in y und Sxy aus den Produkten beider Abweichungen. Dann gilt für die Steigung b = Sxy/Sxx, für den Achsenabschnitt a = ȳ − b·x̄ und für den Korrelationskoeffizienten r = Sxy/√(Sxx·Syy). Die Gerade lautet y = a + b·x.

### Ein fallender Zusammenhang

Nehmen Sie die Paare (1 | 10), (2 | 8), (3 | 6) und (4 | 4). Von Schritt zu Schritt sinkt y gleichmäßig, deshalb liefert der Rechner die Steigung −2 und den Achsenabschnitt 12, also y = 12 − 2x. Der Koeffizient beträgt −1: Alle Punkte liegen genau auf der fallenden Geraden. Das Bestimmtheitsmaß r² ist folglich 1.

Echte Daten streuen. Bei (1 | 1), (2 | 3) und (3 | 2) ergeben sich eine Steigung von 0,5 und r = 0,5, wobei r² nur 0,25 erreicht. Die Gerade erklärt also bloß einen kleinen Teil der Schwankung.

### Deutung mit Vorsicht

Ein Wert von r nahe null heißt nicht zwingend, dass kein Zusammenhang besteht. Die Punkte (−1 | 1), (0 | 0) und (1 | 1) bilden ein deutliches Muster, trotzdem ist r = 0, denn linear ist dieses Muster nicht. Umgekehrt beweist ein hoher Betrag keine Ursache: Zwei Größen können gemeinsam von einer dritten abhängen.

### Praktische Grenzen

Zeichnen Sie die Punkte immer auch auf, bevor Sie der Zahl vertrauen, denn ein einziger Ausreißer kann die Gerade stark kippen. Schätzwerte weit außerhalb Ihres Messbereichs sind unsicher. Sind alle x-Werte gleich, existiert keine Steigung; sind alle y-Werte gleich, verläuft die Gerade waagerecht und r ist nicht definiert. Signifikanztests und nichtlineare Modelle bietet dieses Werkzeug nicht.
