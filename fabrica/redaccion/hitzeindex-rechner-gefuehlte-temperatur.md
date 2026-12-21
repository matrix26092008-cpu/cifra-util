---
tema: calc-indice-calor-de
titulo: Hitzeindex: Warum Wärme bei Feuchte schwerer wiegt
h1: Hitzeindex-Rechner: gefühlte Temperatur bei Hitze
titulo_seo: Hitzeindex-Rechner: gefühlte Temperatur bei Schwüle
descripcion: Berechnen Sie den Hitzeindex aus Lufttemperatur und relativer Luftfeuchtigkeit mit der Rothfusz-Regression und den Anpassungen des US-Wetterdienstes NWS.
entradilla: Geben Sie die Temperatur in °C und die relative Luftfeuchtigkeit ein und sehen Sie, wie heiß es sich anfühlt, auch in Grad Fahrenheit.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Zwei Sommertage mit derselben Lufttemperatur können sich völlig verschieden anfühlen. Ist die Luft trocken, verdunstet der Schweiß rasch und kühlt die Haut. Ist sie dagegen schwül, bleibt diese Kühlung weitgehend aus. Der Hitzeindex drückt diesen Unterschied in einer Zahl aus, die Sie direkt mit dem Thermometerwert vergleichen können.

### Was Sie eingeben

Nötig sind die Lufttemperatur in Grad Celsius und die relative Luftfeuchtigkeit in Prozent. Der Rechner wandelt in Fahrenheit um (°F = 1,8·°C + 32), wendet die Gleichung des amerikanischen Wetterdienstes an und liefert die gefühlte Temperatur in °C und in °F.

### So wird gerechnet

Grundlage ist die Rothfusz-Regression, ein Polynom in Temperatur und Feuchte. Der NWS ergänzt zwei Korrekturen: eine für sehr trockene Luft und eine für sehr feuchte Luft bei Temperaturen zwischen 80 und 87 °F. Fällt das Ergebnis unter 80 °F, wird stattdessen eine einfache Formel nach Steadman verwendet. Zur Kontrolle: 96 °F bei 65 % ergeben 121 °F.

### Beispiel: ein schwüler Nachmittag

Bei **35 °C und 50 %** liegt der Hitzeindex bei **40,68 °C** (105,22 °F), also mehr als fünf Grad über dem Thermometer. Bei 29 °C und 90 % sind es 37,23 °C, bei 30 °C und 70 % genau 35,04 °C.

### Weitere Vergleiche

- 27 °C und 40 %: 26,86 °C, kaum ein Unterschied.
- 38 °C und nur 10 %: 34,73 °C, weil trockene Luft die Verdunstung fördert.
- 20 °C und 50 %: 19,36 °C, berechnet mit der einfachen Formel.
- 43 °C und 60 %: 75,78 °C.

### Grenzen der Schätzung

Das Modell geht von einem gesunden Erwachsenen im Schatten bei wenig Wind aus. In der prallen Sonne, bei körperlicher Anstrengung oder dicker Kleidung kann sich die Hitze stärker anfühlen. In Extremfällen verlässt die Regression ihren Gültigkeitsbereich: 50 °C bei 100 % ergeben 206,15 °C, was als Wert außerhalb der Skala zu lesen ist, nicht als Vorhersage.

Das Feld «aplica_tabla» zeigt an, ob die Kombination in den Bereich der Referenztabelle fällt; bei 0 sollten Sie das Ergebnis vorsichtiger deuten.

Nutzen Sie den Rechner zur Planung von Wanderungen, Training oder Arbeit im Freien. Für amtliche Hitzewarnungen gelten die Meldungen der Behörden in Ihrer Region.
