---
tema: calc-resistencias-serie-paralelo-de
titulo: Ersatzwiderstand in Reihe und parallel bestimmen
h1: Reihen- und Parallelschaltung berechnen: Ersatzwiderstand
titulo_seo: Reihen- und Parallelschaltung Rechner für Widerstände
descripcion: Berechnen Sie den Gesamtwiderstand von zwei bis sechs Widerständen in Reihen- oder Parallelschaltung, mit Beispielen und Hinweisen zur Kontrolle.
entradilla: Wählen Sie die Schaltungsart, tragen Sie die Widerstandswerte in Ohm ein und vergleichen Sie beide Ergebnisse.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Zwei Schaltungen, zwei Regeln

In der **Reihenschaltung** fließt derselbe Strom nacheinander durch alle Bauteile. Die Widerstände addieren sich: R = R₁ + R₂ + … + Rₙ.

In der **Parallelschaltung** liegt an jedem Zweig dieselbe Spannung an. Hier addiert man die Kehrwerte: 1/R = 1/R₁ + 1/R₂ + … + 1/Rₙ. Vergessen Sie am Schluss nicht, den Kehrwert zu bilden.

### Beispiele zum Nachrechnen

Drei Widerstände mit 100 Ω, 220 Ω und 330 Ω ergeben hintereinander 650 Ω. Nebeneinander geschaltet wären es nur rund 56,9 Ω.

Bei 6 Ω parallel zu 3 Ω erhalten Sie 2 Ω; in Reihe wären es 9 Ω. Vier gleiche Widerstände von je 10 Ω liefern parallel 2,5 Ω, also ein Viertel eines einzelnen, in Reihe dagegen 40 Ω.

### Schnelle Plausibilitätsprüfung

- Der Reihenwert ist immer größer als der größte Einzelwiderstand.
- Der Parallelwert ist immer kleiner als der kleinste. Schon die sechs Werte von 1 Ω bis 6 Ω ergeben gemeinsam nur etwa 0,41 Ω.
- Sehr ungleiche Partner verhalten sich fast wie der kleinere: 4,7 Ω neben 1.000 Ω führt zu rund 4,68 Ω, in Reihe zu 1.004,7 Ω.

Liegt Ihr Handergebnis außerhalb dieser Schranken, wurde meist der Kehrwert vergessen.

### Wozu der Ersatzwiderstand dient

Haben Sie den Gesamtwert, können Sie den Strom aus der Quelle mit I = U / R bestimmen. In der Reihe teilt sich anschließend die Spannung auf: Am größten Widerstand fällt der größte Teil ab. Bei Parallelzweigen teilt sich dagegen der Strom, und durch den kleinsten Widerstand fließt am meisten.

### Grenzen der Berechnung

Sie können zwei bis sechs Widerstände eingeben, jeder größer als null. Gemischte Schaltungen rechnet die Seite nicht in einem Zug. Fassen Sie dafür zuerst eine Teilgruppe zusammen und verwenden Sie deren Ergebnis als neuen Einzelwert.

Betrachtet werden ideale, ohmsche Widerstände. Leitungswiderstände, Toleranzen der Bauteile und die Erwärmung im Betrieb bleiben unberücksichtigt. Ein gemessener Wert am Steckbrett kann deshalb etwas vom berechneten abweichen. Strom, Spannung und Leistung erhalten Sie anschließend mit dem ohmschen Gesetz aus dem Ersatzwiderstand.
