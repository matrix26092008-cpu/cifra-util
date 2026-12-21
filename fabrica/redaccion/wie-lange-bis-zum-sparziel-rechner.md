---
tema: calc-tiempo-hasta-objetivo-ahorro-con-interes-de
titulo: Wie lange dauert es bis zum Sparziel? Monate und Jahre
h1: Wie lange bis zum Sparziel? Rechner für Monate und Jahre
titulo_seo: Wie lange bis zum Sparziel? Sparzeit-Rechner online
descripcion: Berechnen Sie, nach wie vielen Monaten Ihr Sparziel erreicht ist, mit Startguthaben, fester Monatsrate und angenommener Jahresrendite samt Zinseszins.
entradilla: Die Rate steht fest, die Frage ist der Zeitpunkt. Der Rechner zählt Monat für Monat, bis das Guthaben den Zielbetrag erreicht.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Viele Sparrechner fragen nach dem Termin und liefern die Rate. Hier ist es umgekehrt: Sie wissen, was Sie monatlich erübrigen können, und möchten wissen, **wann** der Betrag reicht.

### Angaben

- **Zielbetrag** in Euro.
- **Aktuelles Guthaben**, gern auch null.
- **Monatliche Rate**, jeweils am Monatsende eingezahlt.
- **Angenommene Jahresrendite** in Prozent. Null und sogar negative Werte sind möglich.

### Wie gezählt wird

Aus der Jahresrendite wird ein Monatszins i, nämlich die Rendite geteilt durch 12. Nach m Monaten beträgt das Guthaben

**Guthaben(m) = Start · (1 + i)^m + Rate · ((1 + i)^m − 1) / i**

Bei i = 0 ist es einfach Start + Rate · m. Der Rechner nimmt den **ersten Monat**, in dem das Guthaben das Ziel erreicht oder übertrifft. Hat das Startguthaben das Ziel schon erreicht, lautet das Ergebnis 0. Kommt das Ziel auch nach 100 Jahren nicht in Reichweite, meldet er einen Fehler.

Die Grundformel für den Zinseszins steht im Schülerbuch „Geld verstehen“ der Deutschen Bundesbank (Auflage 2023), Abschnitt 4.2: KV = KA × (1 + p/100)^n. Die monatliche Rate und das Ergebnis sind eine eigene Herleitung, keine Zahlen der Bundesbank.

### Ein Fall mit Ergebnis in Jahren und Monaten

Ziel 10.000 €, kein Startguthaben, 100 € im Monat, 3 % Rendite: Nach **90 Monaten**, also 7 Jahren und 6 Monaten, ist das Ziel erreicht. Eingezahlt sind dann 9.000 €, die Zinsen machen 1.078,85 € aus, der Endstand beträgt 10.078,85 €.

### Weitere Fälle

| Ziel | Start | Rate | Rendite | Monate |
|---|---|---|---|---|
| 12.000 € | 0 € | 200 € | 0 % | 60 |
| 12.000 € | 2.000 € | 200 € | 0 % | 50 |
| 1.200 € | 0 € | 100 € | 0 % | 12 |
| 20.000 € | 1.000 € | 150 € | 4 % | 104 |
| 50.000 € | 5.000 € | 300 € | 5 % | 111 |
| 2.000 € | 1.000 € | 0 € | 6 % | 139 |
| 5.000 € | 0 € | 50 € | −2 % | 110 |

Die vorletzte Zeile zeigt Sparen ohne neue Einzahlungen: Allein die Zinsen brauchen 139 Monate. Die letzte zeigt, dass auch bei negativer Rendite ein Ziel erreichbar bleibt, wenn die Rate groß genug ist, nur dauert es länger.

### Grenzen

Die Rendite wird als konstant angenommen, Steuern, Gebühren und Inflation fehlen. Das Ergebnis ist eine mathematische Projektion, keine Prognose.
