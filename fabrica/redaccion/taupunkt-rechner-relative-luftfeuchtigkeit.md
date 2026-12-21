---
tema: calc-punto-rocio-humedad-de
titulo: Taupunkt und Luftfeuchtigkeit, eins aus dem anderen
h1: Taupunkt berechnen: aus Temperatur und Luftfeuchtigkeit
titulo_seo: Taupunkt berechnen: Rechner für relative Luftfeuchte
descripcion: Berechnen Sie den Taupunkt aus Lufttemperatur und relativer Luftfeuchtigkeit oder die Luftfeuchte aus dem Taupunkt, mit der Magnus-Tetens-Formel.
entradilla: Wählen Sie, was Sie kennen: Temperatur und Luftfeuchte oder Temperatur und Taupunkt. Der Rechner liefert den fehlenden Wert.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Beschlagene Scheiben am Morgen, eine kalte Flasche, die schwitzt, Schimmel an der Außenwand im Winter: All das hängt am Taupunkt. Das ist die Temperatur, bei der die Luft ihren Wasserdampf nicht mehr halten kann und er als Tropfen ausfällt.

### Zwei Rechenwege

- Sie geben **Temperatur und relative Luftfeuchtigkeit** ein und erhalten den Taupunkt.
- Sie geben **Temperatur und Taupunkt** ein und erhalten die relative Luftfeuchtigkeit.

Zusätzlich sehen Sie den Dampfdruck in Hektopascal.

### Die Formel verständlich erklärt

Zuerst wird der Sättigungsdampfdruck bestimmt: es(T) = 6,11 · 10^(7,5·T / (237,3 + T)), mit T in °C. Die relative Luftfeuchtigkeit ist der Quotient aus tatsächlichem Dampfdruck und Sättigungsdampfdruck, mal 100. Für den Taupunkt wird die Beziehung mithilfe von Logarithmen umgestellt. Liegt Ihre Temperatur in °F vor, ziehen Sie 32 ab und teilen durch 1,8.

### Ein durchgerechnetes Beispiel

Bei **20 °C und 50 %** beträgt der Dampfdruck 11,69 hPa und der Taupunkt **9,27 °C**. Jede Oberfläche, die kälter ist, beschlägt. Rückwärts gerechnet: 20 °C mit einem Taupunkt von 10 °C bedeuten eine Luftfeuchte von 52,52 %.

### Weitere Konstellationen

- 25 °C und 100 %: Taupunkt 25 °C, die Luft ist gesättigt.
- 30 °C und 60 %: 21,38 °C.
- 5 °C und 30 %: -11,10 °C.
- -10 °C und 80 %: -12,78 °C.
- 30 °C bei einem Taupunkt von 20 °C: 55,11 % Luftfeuchte.
- 0 °C bei einem Taupunkt von -5 °C: 68,96 %.

### Wichtige Einschränkungen

Magnus-Tetens ist eine Näherung für Temperaturen, wie sie in der Atmosphäre üblich sind; für industrielle Prozesse oder stark abweichenden Luftdruck ist sie nicht gedacht. Das Ergebnis hängt außerdem von der Genauigkeit Ihrer Messgeräte ab, denn ein kleiner Messfehler setzt sich im Resultat fort.

Je näher der Taupunkt an die Lufttemperatur rückt, desto eher drohen Nebel oder Kondenswasser. Verstehen Sie die Zahl als Hilfe für Wohnräume oder Gewächshäuser, nicht als Gutachten über die Feuchte eines Gebäudes.
