---
tema: calc-efecto-joule-de
titulo: Stromwärme: was ein Widerstand in einer bestimmten Zeit abgibt
h1: Stromwärme-Rechner für Widerstände: Leistung und Wärmemenge
titulo_seo: Stromwärme-Rechner: Leistung und Wärme am Widerstand
descripcion: Berechnen Sie elektrische Leistung und Stromwärme an einem Widerstand aus Stromstärke oder Spannung und Zeit, mit Rechenbeispiel und Grenzen des Modells.
entradilla: Widerstand, Zeit und wahlweise Stromstärke oder Spannung genügen. Der Rechner liefert die Leistung in Watt und die Wärme in Joule.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Fließt Strom durch einen Widerstand, erwärmt sich dieser. Wie viel Energie dabei pro Sekunde umgesetzt wird, beschreibt die Leistung P; über eine Zeitspanne t summiert sie sich zur Wärme Q.

### Die Formeln

Ausgangspunkt ist P = U·I. Zusammen mit dem ohmschen Gesetz entstehen daraus zwei praktische Varianten:

- **P = I²·R**, wenn die Stromstärke bekannt ist,
- **P = U²/R**, wenn Sie die Spannung am Widerstand kennen.

Die Wärmemenge ist anschließend **Q = P·t**. Setzen Sie die Zeit in Sekunden ein, dann erhalten Sie Joule. Ein Joule entspricht einer Wattsekunde.

### Rechenbeispiel mit einer Stunde Laufzeit

Durch einen Widerstand von 100 Ω fließen 0,5 A, und zwar 3.600 Sekunden lang.

Die Leistung beträgt 0,5² · 100, also 25 W. An dem Bauteil liegen dabei 50 V an. Multipliziert mit der Zeit ergeben sich 90.000 J oder 90 kJ. In Kilowattstunden zeigt der Rechner 0,03 kWh an.

### Warum das Quadrat zählt

Die Stromstärke geht quadratisch ein. Verdoppelt man sie bei gleichem Widerstand, vervierfacht sich die Heizleistung. Deshalb kann schon ein kleiner Widerstand viel Wärme entwickeln: 0,5 Ω bei 10 A kommen auf 50 W, obwohl nur 5 V abfallen. In 120 Sekunden sind das 6.000 J.

Bei sehr kurzen oder schwachen Vorgängen steht in der Zeile für Kilowattstunden 0,00. Die Energie ist dann nicht null, sondern nur zu klein für zwei Nachkommastellen. Echt null wird Q erst, wenn kein Strom fließt oder keine Zeit vergeht.

### Grenzen der Rechnung

- Der Widerstandswert gilt als konstant. Ändert er sich beim Erwärmen, weicht die Wirklichkeit ab.
- Eine Endtemperatur lässt sich nicht ablesen, denn Masse, Material und Kühlung des Bauteils gehen nicht in die Rechnung ein.
- Bei Wechselstrom sind Effektivwerte und eine rein ohmsche Last vorausgesetzt.
- Ob ein Bauteil die errechnete Leistung dauerhaft aushält, müssen Sie den Angaben des Herstellers entnehmen.

Für Übungsaufgaben empfiehlt sich, zuerst selbst zu rechnen und dann Zwischenwert für Zwischenwert zu vergleichen. So sehen Sie, ob ein Fehler bei der Leistung oder erst bei der Zeit entstanden ist.
