---
tema: calc-integral-definida-polinomio-de
titulo: Flächenbilanz und Flächeninhalt auseinanderhalten
h1: Bestimmtes Integral berechnen: Rechner für Polynome
titulo_seo: Bestimmtes Integral berechnen: Polynomrechner mit Fläche
descripcion: Integral einer ganzrationalen Funktion zwischen a und b ausrechnen, dazu den Flächeninhalt mit allen Nullstellen mit Vorzeichenwechsel und dem Graphen.
entradilla: Der Rechner liefert zwei Zahlen, die oft verwechselt werden: den orientierten Wert des Integrals und die tatsächlich eingeschlossene Fläche.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### Vorgehen nach dem Hauptsatz

Zu einer ganzrationalen Funktion findet man eine Stammfunktion, indem man jeden Exponenten um eins erhöht und durch den neuen Exponenten teilt. Das bestimmte Integral ist dann F(b) − F(a). Die Integrationskonstante hebt sich bei der Differenz auf und darf weggelassen werden.

Liegt der Graph in einem Abschnitt unterhalb der x-Achse, zählt dieser Teil negativ. Für den Flächeninhalt muss man deshalb an jedem Vorzeichenwechsel trennen und die Beträge der Teilintegrale addieren.

### Beispiel: f(x) = x² − 4 von 0 bis 3

Geben Sie „1 0 -4“ ein, a = 0 und b = 3. Eine Stammfunktion ist F(x) = x³/3 − 4x. An der oberen Grenze ergibt sie −3, an der unteren 0, das Integral beträgt also **−3,00**.

Bei x = 2 wechselt die Funktion ihr Vorzeichen. Links davon liegt eine Fläche von 5,33 unter der Achse, rechts davon eine von 2,33 darüber. Zusammen sind das **7,67** Flächeneinheiten. Wer nur −3 oder dessen Betrag angibt, hat die Aufgabe nach dem Flächeninhalt nicht gelöst.

### Was man an anderen Eingaben lernt

Mit „1 -6 11 -6“ zwischen 0 und 4 heben sich positive und negative Stücke genau auf: Das Integral ist 0, die Fläche aber 5,00, verteilt an drei Nullstellen bei 1, 2 und 3. Vertauschen Sie bei x² die Grenzen, also von 3 nach 0, wird aus 9 der Wert −9, während der Flächeninhalt 9 bleibt. Sind beide Grenzen gleich, ist beides null.

### Grenzen

Zulässig sind bis zu 6 Koeffizienten, also höchstens der Grad 5, und fehlende Potenzen brauchen eine Null. Flächen zwischen zwei Graphen berechnet das Werkzeug nicht direkt. Bilden Sie dafür vorher die Differenzfunktion und geben Sie deren Koeffizienten ein. Uneigentliche Integrale mit unendlichen Grenzen sind ausgeschlossen, ebenso gebrochenrationale oder trigonometrische Terme. Nullstellen werden numerisch gesucht und gerundet angezeigt; für eine exakte Darstellung mit Brüchen oder Wurzeln rechnen Sie den Ansatz schriftlich nach.
