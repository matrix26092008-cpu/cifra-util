---
tema: calc-progresiones-de
titulo: Folgenglied und Partialsumme auf einen Blick
h1: Arithmetische und geometrische Folgen: Rechner
titulo_seo: Arithmetische und geometrische Folgen: Online-Rechner
descripcion: Berechnen Sie das n-te Glied und die Summe der ersten n Glieder einer arithmetischen oder geometrischen Folge, mit explizitem Bildungsgesetz und Beispielen.
entradilla: Sie geben das Anfangsglied, die Differenz oder den Quotienten und die Anzahl der Glieder an. Ausgegeben werden das letzte Glied und die Summe.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Woran Sie den Typ erkennen

Bilden Sie bei benachbarten Zahlen zunächst die Differenz. Ist sie überall gleich, liegt eine arithmetische Folge vor. Ist stattdessen der Quotient konstant, handelt es sich um eine geometrische Folge. Trifft keines von beidem zu, passt dieser Rechner nicht.

### Explizite Darstellung

Mit dem expliziten Bildungsgesetz springen Sie direkt zu einem beliebigen Glied, ohne alle vorherigen aufzuschreiben:

- arithmetisch: a_n = a1 + (n − 1) · d, Partialsumme n · (a1 + a_n) / 2
- geometrisch: a_n = a1 · q^(n − 1), Partialsumme a1 · (q^n − 1) / (q − 1)

Für q = 1 ist der Bruch nicht definiert. Dann sind alle Glieder gleich, und die Summe lautet n · a1.

### Durchgerechnet

Eine arithmetische Folge beginnt bei 3 und wächst um 5. Das zehnte Glied ist 48, die Summe der ersten zehn Glieder 255.

Bei der geometrischen Folge mit Anfangsglied 2 und Quotient 3 lautet das sechste Glied 486; alle sechs zusammen ergeben 728.

Fallende Verläufe sind ebenso möglich. Startet man bei 100 mit d = −7, steht an Position 20 der Wert −33, während die Summe noch 670 beträgt. Die späten negativen Glieder ziehen die Gesamtsumme also wieder nach unten.

### Kleine und negative Quotienten

Mit a1 = 800 und q = 0,5 halbiert sich jeder Wert: Das fünfte Glied ist 50, die Summe 1.550. Ist q negativ, wechselt das Vorzeichen ständig. Für a1 = 1 und q = −2 erhalten Sie nach fünf Gliedern 16 als letztes Glied und 11 als Summe.

### Grenzen

Die Anzahl n muss eine natürliche Zahl ab 1 sein. Grenzwerte unendlicher Reihen berechnet das Werkzeug nicht, und es bestimmt auch weder d noch q aus zwei weit auseinanderliegenden Gliedern. Rekursiv erklärte Folgen, bei denen ein Glied von zwei Vorgängern abhängt, gehören nicht dazu. Bei großen Quotienten wachsen die Zahlen so schnell, dass die letzten Stellen gerundet sein können. Für Hausaufgaben lohnt es sich, die ersten drei Glieder von Hand zu notieren und so die Eingabe zu kontrollieren.
