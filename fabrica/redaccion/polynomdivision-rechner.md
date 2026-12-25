---
tema: calc-division-polinomios-de
titulo: Quotient, Rest und Funktionswert auf einen Blick
h1: Polynomdivision Rechner mit Rest und Funktionswert
titulo_seo: Polynomdivision online rechnen, mit Rest und Probe an x
descripcion: Zwei Polynome dividieren und Quotient, Rest sowie den Funktionswert an einer Stelle erhalten. Mit Beispielen zur Nullstellensuche und Regeln für die Eingabe.
entradilla: Koeffizienten von Dividend und Divisor der Reihe nach eintippen, fehlende Potenzen als Null, und die Division ist erledigt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Wer eine Nullstelle einer Funktion dritten Grades erraten hat, kommt mit der Polynomdivision an die übrigen: Der Grad sinkt, und der Rest lässt sich mit der Mitternachtsformel behandeln.

### Das Prinzip
Gesucht sind Q und R mit

**P(x) = D(x) · Q(x) + R(x)**

wobei der Grad von R kleiner ist als der von D. Gerechnet wird wie bei der schriftlichen Division: höchsten Term teilen, zurückmultiplizieren, abziehen, wiederholen.

### Beispiele
**Nullstelle bestätigt.** x³ − 6x² + 11x − 6 geteilt durch x − 1 ergibt x² − 5x + 6 ohne Rest. Der Funktionswert bei x = 2 ist 0,00, also ist auch 2 eine Nullstelle.

**Quadratischer Divisor.** (2x³ + 3x² − 4x + 5) : (x² + 1) liefert 2x + 3 und den Rest −6x + 2.

**Lücken füllen.** Für x⁶ − 64 lautet die Eingabe 1 0 0 0 0 0 -64. Durch x − 2 bleibt kein Rest; der Quotient hat die Koeffizienten 1, 2, 4, 8, 16, 32. An der Stelle 3 hat das Polynom den Wert 665,00.

**Divisor höheren Grades.** Teilt man 3x + 2 durch x² + 4, ist der Quotient null und der ganze Dividend bleibt als Rest.

**Kommazahlen.** (0,5x + 1) : (2x + 1) ergibt 0,25 mit Rest 0,75.

### Eingabe
Die Koeffizienten stehen vom höchsten zum niedrigsten Exponenten, durch Leerzeichen getrennt. Vergessene Nullen sind der häufigste Fehler, denn sie verschieben alle folgenden Potenzen. Ein Divisor aus lauter Nullen ist nicht zulässig.

Der Rechner zeigt das Ergebnis, nicht die einzelnen Zwischenzeilen. Nullstellen sucht er nicht selbst, und auf zwei Nachkommastellen gerundete Koeffizienten können periodische Brüche nur näherungsweise wiedergeben. Zur Probe multiplizieren Sie Divisor und Quotient und addieren den Rest.

### Restsatz als Kontrolle
Teilt man durch x − a, so ist der Rest gleich P(a). Damit sehen Sie ohne zweite Rechnung, ob eine vermutete Stelle wirklich eine Nullstelle ist. Ein Beispiel: x² + 2x + 3 geteilt durch x + 1 ergibt x + 1 mit Rest 2,00, und genau diesen Wert hat das Polynom an der Stelle -1.
