---
tema: calc-presion-hidrostatica-de
titulo: Luftdruck plus Schweredruck: was in der Tiefe wirklich wirkt
h1: Gesamtdruck in Wassertiefe berechnen: p = p0 + ρ·g·h
titulo_seo: Gesamtdruck berechnen: Druck und Tiefe in Flüssigkeiten
descripcion: Ermitteln Sie den Gesamtdruck in einer ruhenden Flüssigkeit aus Dichte, Tiefe und Außendruck oder rechnen Sie vom gemessenen Druck zurück auf die Tiefe.
entradilla: Der Rechner addiert zum Druck auf der Oberfläche den Anteil der Flüssigkeitssäule und kann die Gleichung auch nach der Tiefe auflösen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Wer taucht, spürt nicht nur das Wasser über sich. Auch die Luft drückt auf die Oberfläche, und dieser Druck pflanzt sich nach unten fort. Deshalb unterscheidet man zwei Größen: den Schweredruck ρ·g·h und den Gesamtdruck p = p0 + ρ·g·h.

### Die vier Größen

- **ρ** ist die Dichte in Kilogramm je Kubikmeter, in den Beispielen unten etwa 1.000.
- **g** ist der Ortsfaktor, etwa 9,81.
- **h** ist die Tiefe unter dem Spiegel in Metern.
- **p0** ist der Druck an der Oberfläche in Kilopascal.

Das Produkt ρ·g·h ergibt Pascal. Teilen Sie durch 1.000, bevor Sie p0 dazuzählen.

### Beispiel aus größerer Tiefe

Für eine Flüssigkeit mit der Dichte 1.025, g = 9,8, p0 = 101,3 kPa und 30 Meter Tiefe beträgt der Schweredruck **301,35 kPa**. Zusammen mit der Luft darüber wirken **402,65 kPa**. Der weitaus größere Teil stammt also aus der Flüssigkeit.

Bei der Dichte 1.000 und 10 Metern Tiefe, mit g von rund 9,81 und einem Außendruck von rund 101,33 kPa, sind es 98,07 kPa aus der Säule und 199,39 kPa insgesamt. Rund die Hälfte kommt hier noch von der Atmosphäre.

### Rückwärts zur Tiefe

Stellen Sie um: h = (p − p0) : (ρ·g). Zeigt ein Messgerät 200 kPa bei p0 = 100 kPa, Dichte 1.000 und g = 10, liegt es 10 Meter tief. Entspricht der eingegebene Druck genau dem Außendruck, lautet die Antwort null.

### Sehr dichte Flüssigkeit ohne Außendruck

Setzen Sie p0 auf null, die Dichte auf 13.600 und h auf 0,76 Meter, dann erhalten Sie 101,40 kPa. Schon eine Säule von weniger als einem Meter erreicht damit die Größenordnung des Luftdrucks aus dem vorigen Beispiel.

### Voraussetzungen

Die Flüssigkeit muss ruhen. Strömungen, Wellen und bewegte Behälter erfasst die Formel nicht. Außerdem gilt die Dichte als überall gleich. Die Form des Gefäßes spielt keine Rolle, nur die senkrechte Tiefe. Achten Sie darauf, ob Ihre Aufgabe nach dem Schweredruck allein oder nach dem Gesamtdruck fragt, denn beide Werte erscheinen im Ergebnis. Für die Belastung eines Bauteils oder die Planung eines Tauchgangs ist die Rechnung nicht gedacht.
