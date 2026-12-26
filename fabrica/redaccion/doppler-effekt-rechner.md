---
tema: calc-efecto-doppler-de
titulo: Frequenzverschiebung beim Schall berechnen
h1: Doppler-Effekt-Rechner für Schallwellen
titulo_seo: Doppler-Effekt berechnen: Rechner für Schallfrequenzen
descripcion: Ermitteln Sie die wahrgenommene Frequenz bei bewegter Schallquelle, bewegtem Beobachter oder beidem, mit Formel, Zahlenbeispielen und Grenzen des Modells.
entradilla: Ob sich die Quelle nähert oder Sie selbst: Der Ton klingt anders als ausgesendet. Hier bestimmen Sie, um wie viel.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

### Die Formel

**f' = f · (v ± vo) / (v ∓ vs)**

Dabei ist f die Senderfrequenz, v die Schallgeschwindigkeit, vo das Tempo des Beobachters und vs das der Quelle. Bei Annäherung gelten die oberen Vorzeichen, bei Entfernung die unteren.

### Ein Ton von 500 Hz

Rechnet man mit 340 m/s für den Schall und bewegt sich die Quelle mit 30 m/s auf eine ruhende Person zu, hört diese 548,39 Hz. Entfernt sich die Quelle, sind es 459,46 Hz. Vor der Quelle beträgt die Wellenlänge 0,62 m, hinter ihr 0,74 m.

Läuft dagegen der Beobachter mit 30 m/s auf die ruhende Quelle zu, ergeben sich 544,12 Hz bei unveränderter Wellenlänge von 0,68 m. Gleiches Tempo führt also nicht zum gleichen Ergebnis: Es kommt darauf an, wer sich gegenüber der Luft bewegt.

### Wenn beide unterwegs sind

| Situation | Gehört |
|---|---|
| 700 Hz, Quelle 30 m/s und Beobachter 20 m/s aufeinander zu | 812,90 Hz |
| 440 Hz, beide mit 10 m/s voneinander weg | 414,86 Hz |
| 1.000 Hz, Quelle folgt und Beobachter weicht, je 20 m/s | 1.000,00 Hz |
| 440 Hz, beide in Ruhe | 440,00 Hz |

In der dritten Zeile bleibt der Abstand gleich, deshalb hört man die ausgesendete Frequenz. In der letzten ist das Verhältnis 1,00.

### Voraussetzungen

Das Modell betrachtet Bewegungen auf der Verbindungslinie zwischen Sender und Empfänger. Fährt ein Fahrzeug seitlich vorbei, wirkt nur der Anteil der Geschwindigkeit in Blickrichtung, und die Tonhöhe ändert sich gleitend. Diese Geometrie bildet der Rechner nicht ab.

Außerdem wird ruhende Luft angenommen, und beide Geschwindigkeiten müssen unter der Schallgeschwindigkeit liegen. Wind, Stoßwellen und der optische Doppler-Effekt bei Licht gehören nicht dazu. Den Wert für v legen Sie passend zur Aufgabe fest. Prüfen Sie vor dem Ablesen, ob die Richtungen richtig gewählt sind: Wird Annäherung mit Entfernung vertauscht, kippt die Verschiebung in die falsche Richtung.
