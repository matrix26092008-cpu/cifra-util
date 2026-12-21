---
tema: calc-notacion-cientifica-de
titulo: Sehr große und sehr kleine Zahlen als Zehnerpotenz schreiben
h1: Zehnerpotenzschreibweise-Rechner mit gültigen Ziffern
titulo_seo: Zehnerpotenzschreibweise Rechner: Umwandeln und zählen
descripcion: Wandeln Sie Dezimalzahlen in Zehnerpotenzschreibweise um oder bilden Sie aus Mantisse und Exponent die gewöhnliche Zahl zurück, samt Anzahl gültiger Ziffern.
entradilla: Geben Sie eine Zahl oder eine Mantisse mit Exponent ein. Der Rechner liefert die jeweils andere Schreibweise und zählt die gültigen Ziffern.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Wer Zahlen mit langen Nullenketten vergleichen will, liest in der Zehnerpotenzschreibweise sofort die Größenordnung ab. Statt Nullen zu zählen, stehen zwei Angaben da: eine Mantisse zwischen 1 und 10 und ein ganzzahliger Exponent zur Basis 10. Dieser Rechner geht in beide Richtungen und nennt die Anzahl der gültigen Ziffern.

### Die Rechenvorschrift

Eine Zahl x wird als m mal 10 hoch k geschrieben, wobei der Betrag von m mindestens 1 und kleiner als 10 ist und k eine ganze Zahl. Der Exponent k ergibt sich, indem man den Zehnerlogarithmus des Betrags von x abrundet; die Mantisse ist x geteilt durch 10 hoch k. Alle Ziffern der Mantisse zählen als gültige Ziffern. Die Bildungsstandards der Kultusministerkonferenz für den Ersten und Mittleren Schulabschluss nennen die Zehnerpotenzschreibweise ausdrücklich als eine angemessene Darstellungsform für Zahlen.

### Durchgerechnete Beispiele

- **45.000** ergibt Mantisse 4,5 und Exponent 4, also 2 gültige Ziffern.
- **300.000.000** ergibt Mantisse 3 und Exponent 8, mit nur 1 gültigen Ziffer.
- **7.000.000.000** ergibt Mantisse 7 und Exponent 9.
- **-602.200.000.000.000.000.000.000** hat den Exponenten 23 und die Mantisse -6,02, also 4 gültige Ziffern.
- **9,99** bleibt unverändert: Exponent 0, alle 3 Ziffern zählen.
- **10** hat Mantisse 1 und Exponent 1, die Zahl **1** hat Exponent 0.

### Rückrichtung

Im zweiten Modus tragen Sie Mantisse und Exponent ein. Aus 45 und dem Exponenten 3 wird 45.000,00, und als normierte Form erscheint 4,5 mal 10 hoch 4. Aus 0,5 und dem Exponenten 2 wird 50,00, das heißt 5 mal 10 hoch 1. Aus -3,2 und 5 wird -320.000,00, aus 2,5 und 0 bleibt 2,50. Die Kombination 4,5 und Exponent -4 liefert einen so kleinen Wert, dass er bei zwei angezeigten Nachkommastellen als 0,00 erscheint; der Exponent -4 bleibt aber sichtbar.

### Grenzen

- Null lässt sich nicht in dieser Form darstellen, da ihr Logarithmus nicht existiert.
- Endnullen einer ganzen Zahl wie 45.000 gelten nicht als gültige Ziffern. Sind sie gemessen, schreiben Sie die Zahl mit vollständiger Mantisse.
- Bei sehr vielen Stellen ist die interne Genauigkeit begrenzt, die letzten Ziffern können abweichen.
- Der Rechner rundet nicht auf eine von Ihnen gewählte Stellenzahl und behandelt keine Messunsicherheiten.
