---
tema: calc-maquina-termica-de
titulo: Wie viel Wärme wird zu Arbeit, und wie viel wäre höchstens möglich?
h1: Wirkungsgrad einer Wärmekraftmaschine berechnen
titulo_seo: Wirkungsgrad Wärmekraftmaschine berechnen, inkl. Carnot
descripcion: Wirkungsgrad aus zugeführter Wärme und Arbeit oder den Carnot-Wirkungsgrad aus zwei Temperaturen berechnen, mit Beispielen und Einordnung der Grenze.
entradilla: Zwei Modi: den tatsächlichen Wirkungsgrad aus Energiemengen oder die theoretische Obergrenze aus den Temperaturen der beiden Reservoire.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Eine Wärmekraftmaschine nimmt aus einem heißen Reservoir Wärme auf, verrichtet Arbeit und gibt den Rest an eine kältere Umgebung ab. Der Wirkungsgrad sagt, welcher Anteil der Zufuhr als Arbeit ankommt.

### Bilanz aus Energien

Es gilt η = W/Q₁ = (Q₁ − Q₂)/Q₁. Q₁ ist die zugeführte, Q₂ die abgegebene Wärme. Beide müssen in derselben Einheit stehen wie die Arbeit W.

Führt man 1.000 J zu und gewinnt 300 J Arbeit, beträgt η genau 30,00 %. Dann fließen 700,00 J ungenutzt ab, also 70,00 %. Bei 2.500 J Zufuhr und 1.000 J Arbeit sind es 40,00 %, und 1.500,00 J werden abgegeben. Liefert eine Anlage bei 600 J gar keine Arbeit, lautet das Ergebnis 0,00 %.

### Die Carnot-Grenze

Selbst eine ideale Maschine kann nicht die gesamte Wärme umwandeln. Der Carnot’sche Kreisprozess liefert den Höchstwert η max = 1 − T₂/T₁. T₁ ist die Temperatur des heißen, T₂ die des kalten Reservoirs, beide in Kelvin.

- Bei 500 K und 300 K sind höchstens 40,00 % erreichbar.
- Bei 800 K und 200 K steigt die Grenze auf 75,00 %.
- Bei zweimal 350 K ist sie 0,00 %, denn ohne Temperaturgefälle läuft nichts.

### Beide Werte zusammen lesen

Der berechnete Wirkungsgrad einer Maschine sollte stets unter der Carnot-Grenze für ihre Temperaturen liegen. Kommt bei Ihnen ein höherer Wert heraus, stimmt eine Angabe nicht. Häufigste Ursache sind Temperaturen in Grad Celsius: Rechnen Sie diese zuerst in Kelvin um.

### Was nicht berücksichtigt wird

Der Rechner betrachtet weder Reibung im Einzelnen noch den zeitlichen Verlauf, also auch keine Leistung. Er rechnet nicht den Kreisprozess Schritt für Schritt durch und ersetzt keine Messung an einem realen Motor. Wärmepumpen und Kältemaschinen werden mit Leistungszahlen bewertet, die anders definiert sind und über 1 liegen können; dafür sind die Formeln hier nicht gedacht. Zur Kontrolle: Arbeit und Abwärme müssen zusammen wieder die Zufuhr ergeben.
