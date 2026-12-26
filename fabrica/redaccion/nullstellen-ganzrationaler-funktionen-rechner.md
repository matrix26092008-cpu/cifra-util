---
tema: calc-raices-polinomio-de
titulo: Rationale Nullstellen finden und vollständig zerlegen
h1: Nullstellen ganzrationaler Funktionen: Rechner für Grad 3 und 4
titulo_seo: Nullstellen ganzrationaler Funktionen berechnen: Rechner
descripcion: Rechner für Polynome 3. und 4. Grades mit ganzzahligen Koeffizienten: rationale Nullstellen, Vielfachheiten und die faktorisierte Form auf einen Blick.
entradilla: Geben Sie die Koeffizienten in absteigender Reihenfolge ein, und der Rechner liefert die rationalen Nullstellen mit Linearfaktoren.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Ab Grad 3 gibt es für die Schule keine bequeme Lösungsformel mehr. Stattdessen probiert man gezielt, spaltet einen Faktor ab und macht mit dem kleineren Restpolynom weiter. Genau diesen Weg geht der Rechner.

### Welche Werte überhaupt infrage kommen

Ist r/q eine gekürzte rationale Nullstelle eines Polynoms mit ganzen Koeffizienten, dann teilt r das Absolutglied und q den Leitkoeffizienten. Damit bleibt nur eine endliche Liste von Kandidaten. Trifft einer, wird durch (q·x − r) dividiert.

### Eingabeformat

Die Koeffizienten stehen durch Leerzeichen getrennt, beginnend bei der höchsten Potenz. Fehlende Potenzen brauchen eine Null. Aus 3x³ − 24 wird also „3 0 0 -24“.

### Drei lineare Faktoren

Für f(x) = 2x³ − 3x² − 11x + 6 lautet die Eingabe „2 -3 -11 6“. Das Ergebnis sind die Nullstellen **−2, 0,5 und 3**. Die Zerlegung ist (x + 2)(2x − 1)(x − 3).

### Vielfachheit und Ausklammern

Bei x³ − 3x² + 4 erscheinen drei Werte, aber nur zwei verschiedene: −1 einfach und 2 doppelt. An der doppelten Stelle berührt der Graph die x-Achse, ohne das Vorzeichen zu wechseln.

Bei 4x⁴ − 4x² hilft zuerst das Ausklammern: Der gemeinsame Faktor 4 wird herausgezogen, die 0 ist doppelte Nullstelle, dazu kommen −1 und 1.

Ist der Leitkoeffizient negativ, etwa bei −2x³ + 2x² + 4x, zieht der Rechner −2 vor die Klammer und findet −1, 0 und 2.

### Wenn ein Rest stehen bleibt

Nicht jedes Polynom zerfällt in lineare Faktoren mit rationalen Zahlen.

1. 3x³ − 24 ergibt 3(x − 2)(x² + 2x + 4). Nur die 2 ist Nullstelle, der quadratische Rest hat keine reelle.
2. x⁴ + 4 hat keine einzige rationale Nullstelle und lässt sich dennoch in (x² − 2x + 2)(x² + 2x + 2) zerlegen.
3. x³ − 2 bleibt unzerlegt. Eine reelle Nullstelle existiert, sie ist aber irrational und wird nicht angezeigt.

### Grenzen

„Keine rationale Nullstelle“ heißt also nicht „keine Nullstelle“. Irrationale Lösungen müssen Sie mit anderen Mitteln bestimmen, etwa durch Substitution bei biquadratischen Termen, mit der Mitternachtsformel für einen quadratischen Restfaktor oder mit einem Näherungsverfahren. Dezimalzahlen als Koeffizienten werden nicht angenommen; multiplizieren Sie die Gleichung vorher mit dem Hauptnenner. Die Nullstellen ändern sich dadurch nicht.
