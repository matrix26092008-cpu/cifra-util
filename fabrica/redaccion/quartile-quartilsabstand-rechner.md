---
tema: calc-cuartiles-rango-intercuartilico-de
titulo: Quartile bestimmen und den Boxplot richtig lesen
h1: Quartile und Quartilsabstand berechnen mit Boxplot
titulo_seo: Quartilsabstand-Rechner: Quartile, Median und Boxplot
descripcion: Geben Sie Ihre Datenreihe ein und erhalten Sie unteres Quartil, Median, oberes Quartil, Quartilsabstand und Boxplot, wahlweise nach drei Methoden.
entradilla: Aus einer ungeordneten Liste werden fünf Kennwerte, die Lage und Streuung auf einen Blick zeigen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Fünf Zahlen beschreiben eine Verteilung

Minimum, unteres Quartil, Median, oberes Quartil und Maximum: Aus diesen Kennwerten entsteht der Boxplot, wie er bis zum Mittleren Schulabschluss behandelt wird. Der Quartilsabstand ist die Differenz q₃ − q₁, also die Länge der Box. In ihr liegt ungefähr die mittlere Hälfte der Werte.

### Ein Beispiel Schritt für Schritt

Die geordnete Liste lautet 1, 3, 6, 7, 10, 12, 14, 15, 22, 120. Mit zehn Werten ist der Median das Mittel aus dem fünften und sechsten Wert, also 11. Teilt man die Liste in zwei Hälften mit je fünf Zahlen, so sind deren Mittelwerte in der Reihenfolge 6 und 15. Der Quartilsabstand beträgt damit 9.

### Warum andere Programme abweichen

Für Quartile gibt es mehrere gebräuchliche Festlegungen. Der Rechner stellt drei zur Wahl:

- **Mediane der Hälften**, wie im Beispiel oben;
- **Position (n + 1) · p** mit Interpolation, hier 5,25 und 16,75, Abstand 11,5;
- **Position n · p**, aufgerundet oder gemittelt, hier wieder 6 und 15.

Fragen Sie im Zweifel nach, welches Verfahren in Ihrem Unterricht oder Lehrbuch gilt, und notieren Sie es zur Lösung.

### Ausreißer und Streuung

Der Wert 120 liegt weit von den übrigen entfernt. Die Spannweite wird dadurch riesig, der Quartilsabstand bleibt dagegen klein, weil die Ränder der Daten nicht in ihn eingehen. Ob 120 ein Messfehler ist oder eine echte Beobachtung, kann keine Formel entscheiden; das müssen Sie anhand der Herkunft der Daten prüfen.

### Zwei Gruppen vergleichen

Legen Sie für jede Klasse oder Messreihe eine eigene Auswertung an. Der Median zeigt, welche Gruppe im Mittel höher liegt, die Boxlänge, welche einheitlicher ist. Verwenden Sie für beide dasselbe Verfahren.

### Was der Rechner nicht kann

Er benötigt mindestens vier Zahlen und höchstens fünfhundert. Häufigkeitstabellen oder Klassen liest er nicht ein. Sind alle Werte gleich, etwa 7, 7, 7, 7, fallen sämtliche Kennwerte zusammen und die Box schrumpft zu einem Strich. Sortieren müssen Sie nicht: Die Eingabe 8, 1, 7, 2, 6, 3, 5, 4 wird selbst geordnet und hat den Median 4,5.
