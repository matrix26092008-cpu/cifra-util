---
tema: calc-conversor-bases-numericas-de
titulo: Dual, Oktal, Dezimal, Hexadezimal: so wird umcodiert
h1: Zahlensystem umrechnen: binär, oktal, dezimal und hexadezimal
titulo_seo: Zahlensystem Rechner: Binär, Dezimal und Hex umrechnen
descripcion: Wandeln Sie natürliche Zahlen zwischen Basis 2, 8, 10 und 16 um und verfolgen Sie Stellenwerte, Divisionen und Reste als vollständigen Rechenweg.
entradilla: Geben Sie eine Zahl samt Ausgangs- und Zielbasis ein. Der Rechner codiert oder decodiert sie und legt jeden Zwischenschritt offen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Im Informatikunterricht am Gymnasium gehört das Codieren natürlicher Zahlen zum Handwerkszeug. Alle vier Systeme sind Stellenwertsysteme. Der Unterschied liegt allein darin, wie viel eine Stelle gegenüber ihrer rechten Nachbarin wiegt.

### Decodieren über Stellenwerte

Multiplizieren Sie jede Ziffer mit der passenden Potenz der Basis und addieren Sie. Die Dualziffern eins, eins, null, eins haben die Gewichte 8, 4, 2 und 1. Zusammen ergibt das 13, hexadezimal das Zeichen D und oktal die Schreibweise 15.

### Codieren durch Teilen

Für den umgekehrten Weg teilen Sie fortlaufend durch die Zielbasis und notieren jeden Rest, bis der Quotient null ist. Gelesen wird von unten nach oben.

Beispiel 156 ins Sechzehnersystem: 156 : 16 = 9 Rest 12. Danach 9 : 16 = 0 Rest 9. Die 12 schreibt man als C, das Ergebnis lautet **9C**.

### Die Buchstaben

Weil die Basis 16 mehr Zeichen braucht als unsere zehn Ziffern, stehen A bis F für die Werte von zehn bis fünfzehn. FF bedeutet 15 · 16 + 15 = 255 und entspricht acht gesetzten Bits, also einem vollen Byte.

Ob Sie 2a oder 2A eintippen, ist gleichgültig. Beides steht für 42.

### Abkürzung über Bitgruppen

Drei Dualstellen bilden genau eine Oktalziffer, vier Stellen genau eine Hexadezimalziffer. Fassen Sie die Bits von rechts her in Gruppen zusammen, dann sparen Sie sich den Umweg. Zur Kontrolle eines größeren Werts: Die Dezimalzahl 493 lautet hexadezimal 1ED.

### Zulässiger Bereich

Verarbeitet werden ganze Zahlen von 0 bis 4.294.967.295. Die obere Grenze lautet hexadezimal FFFFFFFF. Negative Werte, Nachkommastellen, Zweierkomplement und Gleitkommadarstellung kennt der Rechner nicht, ebenso keine anderen Basen. Meldet er eine ungültige Eingabe, prüfen Sie zuerst, ob alle Zeichen zur gewählten Ausgangsbasis passen: Eine 8 hat im Oktalsystem nichts verloren.

Zum Üben lohnt es sich, eine Aufgabe zuerst auf Papier zu lösen und danach Zeile für Zeile mit dem angezeigten Weg zu vergleichen. So finden Sie genau die Division oder den Stellenwert, an dem Ihre Rechnung abgewichen ist.
