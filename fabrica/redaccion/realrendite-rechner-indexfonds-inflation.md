---
tema: calc-fondo-indexado-rentabilidad-real-de
titulo: Was Ihr Indexfonds nach Abzug der Inflation wirklich wert ist
h1: Realrendite-Rechner für Indexfonds mit Inflation
titulo_seo: Realrendite-Rechner für Indexfonds mit Inflation prüfen
descripcion: Berechnen Sie, was das Kapital Ihres Indexfonds mit monatlichen Einzahlungen in heutigen Euro wert ist, bei Ihrer Rendite, Inflation und dem exakten Realzins.
entradilla: Geben Sie Startkapital, Sparrate, Rendite, Inflation und Laufzeit ein. Sie sehen das Endkapital und seinen Wert in heutigen Euro.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Ein Depot, das wächst, sagt noch nichts über die Kaufkraft. Dieser Rechner zeigt deshalb zwei Zahlen nebeneinander: das nominale Endkapital Ihres Fonds und den Wert dieses Betrags, gemessen in heutigen Euro.

### Ihre Eingaben

- **Startkapital** in Euro, auch null möglich;
- **monatliche Einzahlung**, auch null möglich;
- **jährliche Rendite**, die Sie annehmen;
- **jährliche Inflation**, die Sie annehmen, auch negativ;
- **Laufzeit** in Jahren.

Rendite und Inflation legen allein Sie fest. Der Rechner schätzt sie nicht und nennt keine Richtwerte.

### So wird gerechnet

Die Jahresrendite r wird in einen gleichwertigen Monatszins umgerechnet: i = (1+r)^(1/12) − 1. Bei N = 12 · Jahre Monaten gilt: Endkapital = K0·(1+i)^N + E·((1+i)^N − 1)/i, wobei E die monatliche Einzahlung ist; bei i = 0 bleibt K0 + E·N. Teilen Sie dieses Endkapital durch (1+Inflation) hoch Jahre, erhalten Sie den Wert in heutigen Euro.

Dazu erscheinen zwei Realzinsen. Der **näherungsweise Realzins** ist die Differenz r − Inflation, also Nominalzins bereinigt um die Geldentwertung, wie ihn die Bundesbank in ihrem Monatsbericht beschreibt. Der **exakte Realzins** lautet (1+r)/(1+Inflation) − 1.

### Rechenbeispiel mit Deflation

Sie legen 2.000 € an, zahlen 150 € pro Monat ein, über 5 Jahre, bei 3 % Rendite und einer Inflation von −1 %, also leicht fallenden Preisen. Eingezahlt haben Sie 11.000,00 €. Das Endkapital liegt bei 12.005,69 €, in heutigen Euro sind es sogar 12.624,41 €, mehr als nominal. Der Realzins beträgt näherungsweise 4,00 % und exakt 4,04 %.

Ein Extremfall zeigt, wie weit die Näherung abweichen kann: Bei 100 % Rendite und 50 % Inflation ergibt die Differenz 50,00 %, der exakte Wert aber nur 33,33 %.

### Grenzen des Rechners

- Die Rendite bleibt in jedem Jahr gleich; ein echter Fonds schwankt.
- Die Inflation ist über die gesamte Laufzeit konstant.
- Die Einzahlungen sind monatlich und gleich hoch.
- Kosten und Steuern werden nicht berücksichtigt.

Betrachten Sie das Ergebnis als Szenario zum Vergleich von Annahmen, nicht als Prognose.
