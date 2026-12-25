---
tema: calc-sistema-ecuaciones-3x3-de
titulo: Eine Lösung, keine oder unendlich viele?
h1: Lineares Gleichungssystem mit 3 Unbekannten lösen
titulo_seo: Gleichungssystem mit 3 Unbekannten lösen, mit Rangprüfung
descripcion: Drei lineare Gleichungen mit x, y und z lösen. Der Rechner nutzt Gauß-Jordan und erkennt, ob es eine, keine oder unendlich viele Lösungen gibt.
entradilla: Tragen Sie die Koeffizienten und rechten Seiten ein und Sie sehen nicht nur die Werte, sondern auch, um welchen Lösungsfall es sich handelt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Geometrisch beschreibt jede der drei Gleichungen eine Ebene im Raum, sofern nicht alle ihre Koeffizienten null sind. Gesucht sind die Punkte, die auf allen drei zugleich liegen.

### Das Verfahren
Beim Gauß-Jordan-Algorithmus werden Zeilen vertauscht, vervielfacht und voneinander abgezogen, bis die Unbekannten möglichst freigestellt sind. Über den Ausgang entscheidet der Rang der Koeffizientenmatrix A im Vergleich zum Rang der erweiterten Matrix (A|b):

- beide gleich 3: genau eine Lösung
- Rang von A kleiner als Rang von (A|b): keine Lösung
- beide gleich und kleiner als 3: unendlich viele Lösungen

### Eindeutiger Fall
Das System x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2 hat die Lösung x = 1,00, y = 2,00, z = 3,00. Setzen Sie die Werte zur Probe in alle drei Zeilen ein.

### Widerspruch
Verlangt eine Zeile x + y + z = 1 und eine andere x + y + z = 2, kann nichts beides erfüllen. Mit x − y = 0 als dritter Gleichung meldet der Rechner Rang 2 gegen erweiterten Rang 3.

### Unendlich viele Lösungen
Bei x + y + z = 3, x − y + z = 1 und 2x + 2z = 4 bleibt eine Variable frei: y = 1, z = t und x = 2 − t. Die Lösungen bilden eine Gerade.

Sind alle drei Gleichungen Vielfache von x + y + z = 1, ist der Rang 1. Dann gibt es zwei freie Parameter, und die Lösungsmenge ist eine ganze Ebene.

### Tücken
Fehlt eine Unbekannte in einer Gleichung, tragen Sie 0 als Koeffizienten ein. Stehen Zahlen auf der linken Seite, bringen Sie diese vorher nach rechts und wechseln das Vorzeichen.

Dezimalbrüche wie 0,1 oder 0,2 sind erlaubt. Angezeigt wird gerundet; bei fast parallelen Ebenen können kleinste Änderungen der Eingaben die Lösung stark verschieben. Nichtlineare Terme wie x·y oder x² lassen sich nicht eingeben.
