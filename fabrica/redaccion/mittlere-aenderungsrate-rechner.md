---
tema: calc-tasa-variacion-media-de
titulo: Vom Differenzenquotienten zur Sekante
h1: Mittlere Änderungsrate berechnen mit Sekantengleichung
titulo_seo: Mittlere Änderungsrate berechnen: Rechner mit Sekante
descripcion: Differenzenquotient einer ganzrationalen Funktion zwischen zwei Stellen berechnen und als Sekantensteigung deuten, inklusive Sekantengleichung und Beispiel.
entradilla: Geben Sie die Koeffizienten Ihrer Funktion und zwei Stellen ein, der Rechner liefert die mittlere Änderungsrate und die Sekante.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Wie stark ändert sich eine Funktion im Schnitt zwischen zwei Stellen? Die Antwort ist ein Quotient aus zwei Differenzen:

**m = (f(x₂) − f(x₁)) / (x₂ − x₁)**

Geometrisch ist das die Steigung der Geraden durch die beiden Punkte des Graphen, der Sekante.

### Eingabe

Die Funktion geben Sie als Liste ihrer Koeffizienten an, beginnend mit der höchsten Potenz. „1 0 0“ steht also für f(x) = x². Fehlende Potenzen brauchen eine 0.

### Durchgerechnet: die Normalparabel

Zwischen x₁ = 1 und x₂ = 3 sind die Funktionswerte 1,00 und 9,00. Der Zuwachs in y-Richtung beträgt 8,00, der in x-Richtung 2,00. Die mittlere Änderungsrate ist damit **4,00**.

Die Sekante hat die Form y = m·x + b mit b = f(x₁) − m·x₁. Hier ergibt sich b = −3,00, also y = 4x − 3.

### Vorsicht bei der Deutung

Eine Änderungsrate von 0,00 heißt nicht, dass nichts passiert. Bei „−1 4 0“ zwischen 0 und 4 beginnt und endet der Graph auf gleicher Höhe, dazwischen steigt er aber an und fällt wieder. Der Durchschnitt verschluckt den Verlauf.

Die Reihenfolge der Stellen darf vertauscht sein: Für x³ mit x₁ = 2 und x₂ = −1 sind Zähler (−9) und Nenner (−3) beide negativ, und heraus kommt wie erwartet der positive Wert 3,00.

### Lineare und konstante Funktionen

Zur Kontrolle eignen sich Geraden. Für „2 −5“ zwischen −1 und 4 erhalten Sie 2,00, also genau die Steigung der Geraden, und die Sekante fällt mit dem Graphen zusammen. Eine konstante Funktion wie „7“ liefert in jedem Intervall 0,00.

### Anwendungsbezug

Beschreibt „−4,9 20 1,5“ eine Höhe über der Zeit, dann liefert das Intervall von 0 bis 2 den Wert 10,20. Das ist eine durchschnittliche Geschwindigkeit, nicht die momentane am Anfang oder Ende.

Grenzen: Unterstützt werden ganzrationale Funktionen, keine Wurzeln, Brüche oder Winkelfunktionen. Zwei gleiche Stellen führen zur Division durch null. Die Steigung in genau einem Punkt erhalten Sie erst durch den Grenzübergang, den dieses Werkzeug nicht durchführt.
