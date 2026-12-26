---
tema: calc-esperanza-matematica-de
titulo: Vom Wahrscheinlichkeitsmodell zu Mittelwert und Streuung
h1: Erwartungswert und Varianz berechnen (diskrete Zufallsgröße)
titulo_seo: Erwartungswert und Varianz berechnen mit Standardabweichung
descripcion: Werte und Wahrscheinlichkeiten eingeben und Erwartungswert, Varianz und Standardabweichung berechnen. Mit Beispiel zum Deuten der Ergebnisse fürs Abitur.
entradilla: Tragen Sie zu jedem Wert der Zufallsgröße seine Wahrscheinlichkeit ein. Der Rechner fasst die Verteilung in drei Kennzahlen zusammen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Eine Wahrscheinlichkeitsverteilung listet auf, welche Werte eine Zufallsgröße annehmen kann und wie oft damit auf lange Sicht zu rechnen ist. Der Erwartungswert beschreibt ihren Schwerpunkt, Varianz und Standardabweichung zeigen, wie weit die Werte darum streuen.

### Die drei Rechenschritte

1. Jeden Wert mit seiner Wahrscheinlichkeit malnehmen und alles addieren: E(X) = Σ x·p.
2. Von jedem Wert den Erwartungswert abziehen, quadrieren, gewichten und summieren: V(X) = Σ (x − E(X))²·p.
3. Aus der Varianz die Wurzel ziehen: σ = √V(X).

### Beispiel: drei Münzwürfe

Gezählt wird, wie oft „Zahl“ fällt. Die Werte 0, 1, 2 und 3 haben die Wahrscheinlichkeiten 1/8, 3/8, 3/8 und 1/8. Daraus folgt ein Erwartungswert von 1,50, eine Varianz von 0,75 und eine Standardabweichung von 0,87. Der Mittelwert 1,50 ist selbst kein mögliches Ergebnis. Er besagt, dass sich der Durchschnitt vieler Versuchsreihen dorthin bewegt.

### Ergebnisse deuten

Beim fairen Würfel liegt E(X) bei 3,50 und σ bei 1,71. Nimmt eine Zufallsgröße die Werte 10, 20 und 30 mit den Wahrscheinlichkeiten 0,2, 0,5 und 0,3 an, erhalten Sie 21,00 als Erwartungswert, 49,00 als Varianz und 7,00 als Standardabweichung. Anders als die Varianz hat σ dieselbe Einheit wie die Werte selbst und lässt sich deshalb direkt neben den Erwartungswert stellen.

Bei Glücksspielen ist das Vorzeichen aufschlussreich. Wer mit einer Wahrscheinlichkeit von rund 0,97 einen Euro verliert und mit rund 0,03 das 35-Fache gewinnt, hat einen Erwartungswert von -0,03 € pro Runde bei einer Varianz von 34,08. Im Mittel verliert man also, obwohl einzelne Runden stark nach oben ausschlagen.

### Worauf Sie achten sollten

- Die Wahrscheinlichkeiten müssen zusammen 1 ergeben und dürfen nicht negativ sein.
- Zu jedem Wert gehört genau eine Wahrscheinlichkeit in derselben Reihenfolge.
- Stetige Verteilungen, etwa die Normalverteilung, lassen sich mit dieser Summenformel nicht behandeln.

Ein Sonderfall zur Kontrolle: Tritt der Wert 7 sicher ein, ist der Erwartungswert 7,00 und die Streuung 0,00. Haben Sie dagegen Häufigkeiten aus einer Erhebung, teilen Sie diese zuerst durch die Gesamtzahl.
