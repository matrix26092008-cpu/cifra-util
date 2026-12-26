---
tema: calc-ondas-estacionarias-de
titulo: Eigenfrequenzen von Saite, offenem und gedecktem Rohr
h1: Stehende-Wellen-Rechner für Saite und Rohr
titulo_seo: Stehende Wellen Rechner: Eigenfrequenz, Knoten, Bäuche
descripcion: Berechnen Sie Frequenz, Wellenlänge, Knoten und Bäuche stehender Wellen auf einer Saite, im offenen Rohr oder im einseitig geschlossenen Rohr.
entradilla: Wählen Sie die Anordnung, geben Sie Länge, Wellengeschwindigkeit und Ordnung n ein und lesen Sie die Eigenschwingung ab.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Überlagert sich eine Welle mit ihrer Reflexion, bleiben bei passenden Frequenzen bestimmte Stellen dauerhaft in Ruhe. Diese Knoten wechseln sich mit Bäuchen ab, an denen die Auslenkung am größten wird. Welche Frequenzen passen, hängt davon ab, was an den Enden geschieht.

### Zwei Formeln für drei Fälle

Saite mit zwei festen Enden und beidseitig offenes Rohr:

**fn = n · v / (2L)**

Einseitig geschlossenes Rohr:

**fn = n · v / (4L)**, wobei nur ungerade n möglich sind.

v ist die Ausbreitungsgeschwindigkeit in Metern pro Sekunde, L die Länge in Metern.

### Saite

Bei L = 0,5 m und v = 340 m/s liegt die Grundschwingung bei 340,00 Hz, die Wellenlänge beträgt 1,00 m. Man sieht 2 Knoten (die Einspannpunkte) und 1 Bauch.

Höhere Ordnungen fügen Halbwellen hinzu: Eine 1 m lange Saite mit v = 100 m/s schwingt für n = 3 mit 150,00 Hz, dem Dreifachen von 50 Hz, und zeigt 4 Knoten und 3 Bäuche.

### Offen gegen gedeckt

Das offene Rohr von 0,5 m ergibt für n = 2 den Wert 680,00 Hz. Verschließt man ein gleich langes Rohr an einem Ende, sinkt der tiefste Ton auf **170,00 Hz**, die Hälfte der offenen Grundfrequenz. Die Wellenlänge ist dann 2,00 m, also viermal die Rohrlänge.

Ein geschlossenes Rohr von 0,85 m hat für n = 3 die Frequenz 300,00 Hz bei einer Grundfrequenz von 100 Hz. Dabei treten 2 Knoten und 2 Bäuche auf.

### Knoten und Bäuche merken

Am festen Saitenende und am geschlossenen Rohrende sitzt ein Knoten der Schwingung, am offenen Ende ein Bauch (betrachtet wird die Bewegung der Teilchen). Daraus folgt, warum beim gedeckten Rohr nur eine ungerade Zahl von Viertelwellen hineinpasst.

### Was idealisiert ist

Die Rechnung nimmt eine vollkommen biegsame Saite und ein dünnes Rohr an. Echte offene Rohre verhalten sich, als wären sie etwas länger, weil die Luft über die Öffnung hinaus mitschwingt. Steife Saiten liefern Obertöne, die leicht von ganzzahligen Vielfachen abweichen. Außerdem muss v zu Ihrem Medium passen: Bei Saiten bestimmen Spannkraft und Masse je Meter diesen Wert, bei Luftsäulen vor allem die Temperatur. Die Ordnungszahl n ist im Rechner bis 50 begrenzt.
