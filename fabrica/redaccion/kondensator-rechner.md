---
tema: calc-kondensator-de
titulo: Kapazität, Ladung und Energie am Kondensator
h1: Kondensator-Rechner: Kapazität, Ladung, Spannung, Energie
titulo_seo: Kondensator berechnen: Kapazität, Ladung und Energie
descripcion: Zwei Größen eingeben und die dritte samt gespeicherter Energie erhalten, oder die Ersatzkapazität von bis zu vier Kondensatoren in Reihe und parallel.
entradilla: Der Rechner verknüpft Kapazität, Ladung und Spannung und zeigt, wie viel Energie im elektrischen Feld des Bauteils steckt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

In der Oberstufe wird der Kondensator als Energiespeicher behandelt. Zwei leitende Flächen, dazwischen ein Isolator: Legt man eine Spannung an, sammelt sich auf ihnen entgegengesetzte Ladung.

### Die Grundgleichung

Die Kapazität gibt an, wie viel Ladung pro Volt aufgenommen wird: C = Q/U. Die Einheit ist das Farad. Übliche Bauteile liegen weit darunter, deshalb bietet die Eingabe Vorsätze wie µF, nF oder mF an.

Du wählst zuerst, welches Paar bekannt ist: C und U, Q und U oder Q und C. Achte danach auf die Einheit neben jedem Feld, denn ein übersehener Vorsatz verschiebt das Ergebnis um mehrere Zehnerpotenzen.

### Ein Beispiel

Ein Kondensator mit 100 µF liegt an 12 V. Er trägt dann **1.200,00 µC**, und im Feld sind 7,20 mJ gespeichert.

Die Energie berechnet sich aus E = ½·Q·U. Der Faktor ein halb erklärt sich im Diagramm: Während des Ladens steigt die Spannung von null an, sodass unter der Geraden nur ein Dreieck liegt und kein Rechteck. Gleichwertig ist E = ½·C·U².

### Höhere Spannung, viel mehr Energie

Bei 1 mF und 400 V kommt man auf 400.000,00 µC und 80.000,00 mJ. Weil U quadratisch eingeht, lohnt ein genauer Blick auf diesen Wert, bevor man ein Bauteil anfasst. Zum Vergleich: Im ersten Beispiel war die gespeicherte Energie winzig, obwohl die Kapazität nicht besonders klein war. Erst hohe Spannung und große Kapazität zusammen machen den Speicher gefährlich.

### Schaltungen

- **Parallel:** Die Kapazitäten werden addiert, C = ΣCi. An jedem Zweig liegt dieselbe Spannung.
- **In Reihe:** Addiert werden die Kehrwerte, 1/C = Σ1/Ci. Alle tragen die gleiche Ladung, und die Gesamtkapazität bleibt unter der kleinsten einzelnen.

Merkhilfe: Bei Widerständen ist es genau umgekehrt. Wer beides lernt, sollte die Regeln bewusst nebeneinanderstellen.

### Was nicht berücksichtigt wird

Gerechnet wird mit einem idealen, bereits geladenen Kondensator. Zeitlicher Verlauf beim Laden und Entladen, Leckströme, Fertigungstoleranzen und die zulässige Höchstspannung bleiben außen vor. Ein geladener Kondensator kann auch nach dem Abschalten einen gefährlichen Stromschlag geben. Die Ergebnisse dienen dem Lernen und dem Nachprüfen von Aufgaben, nicht der Auslegung eines Geräts.
