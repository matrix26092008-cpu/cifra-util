---
tema: calc-velocidad-escape-orbital-de
titulo: Zweite kosmische Geschwindigkeit verständlich berechnet
h1: Fluchtgeschwindigkeit berechnen mit Kreisbahngeschwindigkeit
titulo_seo: Fluchtgeschwindigkeit Rechner: Erde, Mars und Jupiter
descripcion: Der Rechner liefert Flucht- und Kreisbahngeschwindigkeit aus Masse, Radius und Höhe, dazu Umlaufzeit, Fallbeschleunigung und Abstand zum Mittelpunkt.
entradilla: Planet auswählen oder eigene Werte eintragen und sehen, welches Tempo zum Entkommen und welches zum Umkreisen nötig ist.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Ein geworfener Ball kommt zurück. Mit genügend Anfangstempo täte er es nicht mehr. Die Grenze dafür heißt Fluchtgeschwindigkeit oder zweite kosmische Geschwindigkeit, und sie lässt sich allein mit dem Energiesatz herleiten.

### Herleitung in Kürze

Die kinetische Energie ½·m·v² muss gerade ausreichen, um die potentielle Energie G·M·m/r im Gravitationsfeld auszugleichen. Die Masse m des Körpers fällt heraus, und es bleibt:

v_F = √(2·G·M / r)

Für eine stabile Kreisbahn gilt dagegen v_K = √(G·M / r). Mit r = R + h wird die Starthöhe berücksichtigt.

Weil beide Ausdrücke dieselben Größen enthalten, unterscheiden sie sich an jedem Ort nur um den Faktor Wurzel aus 2. Wer die Kreisbahngeschwindigkeit kennt, hat die Fluchtgeschwindigkeit also schon fast.

### Ergebnisse an der Oberfläche

- Erde: 11,19 km/s zum Entkommen, 7,91 km/s auf der Kreisbahn
- Mars: 5,03 km/s und 3,56 km/s
- Jupiter: 60,20 km/s und 42,57 km/s

### Was die Höhe ändert

Bei der Erde (5,97 × 10²⁴ kg, Radius 6.371,01 km) sinkt die Fluchtgeschwindigkeit in 400 km Höhe auf 10,85 km/s. Ein Umlauf dauert dort 92,41 Minuten bei 7,67 km/s. In 35.786 km Höhe sind es nur noch 4,35 km/s zum Entkommen; die Kreisbahn verlangt 3,07 km/s und eine Runde dauert 1.435,70 Minuten.

### Ein Extrembeispiel

Gibt man 100 × 10²⁴ kg bei 1000 km Radius ein, steigt die Fluchtgeschwindigkeit auf 115,54 km/s und die Fallbeschleunigung auf 6.674,30 m/s². So stark wirkt sich viel Masse auf kleinem Raum aus.

### Eingabe

Die Masse wird als Vielfaches von 10²⁴ kg eingetragen, Radius und Höhe in Kilometern. Ein leeres Höhenfeld bedeutet Start vom Boden. Die Planetenauswahl reicht von Merkur bis Neptun und füllt Masse und Radius vor; beide Werte lassen sich danach frei überschreiben.

### Was fehlt

Luftwiderstand, Eigendrehung des Planeten und die Anziehung weiterer Körper bleiben außen vor. Eine Rakete mit laufendem Triebwerk muss diese Schwelle nicht an einem einzigen Punkt erreichen; die Formel beschreibt den antriebslosen Wurf. Für extrem kompakte Objekte taugt die klassische Rechnung nicht.
