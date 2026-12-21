---
tema: calc-descuento-y-recargo-precio-de
titulo: Mehrere Rabatte und Aufschläge nacheinander richtig verrechnen
h1: Rabattrechner für mehrere Rabatte und Aufschläge hintereinander
titulo_seo: Rabattrechner für mehrere Rabatte und Aufschläge online
descripcion: Berechnen Sie den Endpreis nach bis zu vier Rabatten oder Aufschlägen, sehen Sie jeden Rechenschritt und den Fehler, wenn man die Prozente einfach addiert.
entradilla: 20 % Rabatt und dann noch 10 % sind nicht 30 %. Der Rechner führt jeden Schritt einzeln aus und zeigt, was beim bloßen Addieren schiefgeht.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

„20 % und noch einmal 10 % extra“ klingt nach 30 % Nachlass. Tatsächlich rechnet jeder Prozentsatz vom **bereits veränderten** Preis weiter, und genau das bildet dieser Rechner ab. Steuern sind nicht enthalten.

### Eingaben

Der **Ausgangspreis** und bis zu vier Schritte. Bei jedem Schritt wählen Sie, ob es ein **Rabatt** oder ein **Aufschlag** ist, und geben den Prozentsatz an.

### Die Rechnung

- Rabatt: Preis neu = Preis vorher · (1 − p/100)
- Aufschlag: Preis neu = Preis vorher · (1 + p/100)
- Gesamtveränderung in Prozent = (Endpreis / Ausgangspreis − 1) · 100

Diese Berechnung der Veränderungsrate entspricht dem, was das Statistische Bundesamt in seinem eLearning-Modul beschreibt: Differenz zum alten Wert, geteilt durch den alten Wert, mal 100. Der Bezug ist immer der ursprüngliche Wert im Nenner.

### Ein Beispiel Schritt für Schritt

Ein Artikel kostet 200 €, es gibt erst 20 % und dann 10 % Rabatt. Nach dem ersten Schritt sind es 160 €, nach dem zweiten **144 €**. Der Preis ist um 56 € gesunken, das sind 28 %. Wer 20 und 10 zu 30 addiert, kommt auf 140 € und liegt damit 4 € daneben.

### Wenn Rabatt und Aufschlag sich begegnen

- **Erst 10 % drauf, dann 10 % herunter** bei 100 €: Das Ergebnis sind 99 €, nicht 100 €. Die Summe der Prozente ist 0, die Wirklichkeit minus 1 %.
- **Erst 25 % Rabatt, dann 5 % Aufschlag** bei 80 €: Es bleiben 63 €. Das sind 21,25 % weniger. Addiert würden es 20 % und 64 €.
- **50 % Rabatt, dann 100 % Aufschlag** bei 1.000 €: Sie landen wieder bei 1.000 €, während die Addition 1.500 € vorgaukelt.
- **Einmal 15 % Aufschlag** auf 49,99 €: 57,49 €, also 7,50 € mehr. Bei nur einem Schritt gibt es keinen Unterschied zur Addition.

### Vier Schritte hintereinander

Aus 100 € werden bei 12,7 %, 17,6 % und 17,1 % Aufschlag und anschließend 3 % Rabatt zusammen 150,54 €. Die Addition (44,4 %) würde 144,40 € ergeben, ein Unterschied von mehr als 6 €.

### Grenzen

- Rabatte von 100 % führen zum Preis null, etwa bei 59,90 €.
- Gerechnet wird ohne Mehrwertsteuer und ohne Versandkosten.
- Ob ein Händler Rabatte tatsächlich nacheinander oder auf den Listenpreis anwendet, regeln seine Bedingungen. Der Rechner zeigt nur die Mathematik.
