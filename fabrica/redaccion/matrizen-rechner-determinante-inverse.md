---
tema: calc-matrices-de
titulo: Wann eine Matrix invertierbar ist und wie Sie rechnen
h1: Matrizenrechner: Determinante und inverse Matrix berechnen
titulo_seo: Matrizenrechner: Determinante und Inverse online bestimmen
descripcion: Matrizenrechner für 2×2 und 3×3: Berechnen Sie Determinante und inverse Matrix, prüfen Sie Ihre Abituraufgaben und erkennen Sie singuläre Matrizen sofort.
entradilla: Tragen Sie die Einträge Ihrer quadratischen Matrix ein. Der Rechner liefert die Determinante und, falls möglich, die Inverse.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

Matrizen dienen dazu, Prozesse kompakt zu beschreiben, etwa Materialverflechtungen oder Übergänge zwischen Zuständen. Wer einen solchen Schritt rückwärts verfolgen will, braucht die inverse Matrix. Ob es sie überhaupt gibt, verrät die Determinante: Sie darf nicht null sein.

### Der Fall 2×2

Für die Zeilen (a11, a12) und (a21, a22) gilt:

**det(A) = a11·a22 − a12·a21**

Die Inverse entsteht, indem Sie die Elemente der Hauptdiagonale vertauschen, bei den beiden anderen das Vorzeichen wechseln und alles durch die Determinante teilen.

Beispiel: Die Zeilen (4, 7) und (2, 6) ergeben die Determinante 10,00. Die Inverse hat die Zeilen (0,60; −0,70) und (−0,20; 0,40). Zur Probe multiplizieren Sie beide Matrizen; herauskommen muss die Einheitsmatrix.

### Der Fall 3×3

Hier führt der Weg über die Kofaktoren. Streichen Sie jeweils eine Zeile und eine Spalte, berechnen Sie die verbleibende Unterdeterminante und beachten Sie das schachbrettartige Vorzeichenmuster. Die transponierte Kofaktormatrix heißt Adjunkte:

A⁻¹ = adj(A) / det(A)

Bei einer Diagonalmatrix mit den Einträgen 2, 4 und 5 ist die Rechnung besonders kurz. Die Determinante beträgt 40,00, und die Inverse ist wieder diagonal mit 0,50, dann 0,25 und 0,20.

Anspruchsvoller sind die Zeilen (1, 2, 3), (0, 1, 4) und (5, 6, 0): Determinante 1,00, Inverse mit den Zeilen (−24, 18, 5), (20, −15, −4) und (−5, 4, 1).

### Singuläre Matrizen

Sind Zeilen voneinander linear abhängig, wird die Determinante null. Das trifft auf die Zeilen (2, 4) und (1, 2) zu, denn die erste ist das Doppelte der zweiten. Der Rechner meldet 0,00 und gibt keine Inverse aus.

### Grenzen des Rechners

- Er verarbeitet nur die Formate 2×2 und 3×3.
- Er multipliziert keine zwei beliebigen Matrizen und löst keine Gleichungssysteme.
- Parameter wie t oder k können Sie nicht eingeben.
- Die Ergebnisse erscheinen auf zwei Nachkommastellen gerundet.

Gerade beim letzten Punkt ist Vorsicht sinnvoll: Wenn Ihre Aufgabe exakte Brüche verlangt, notieren Sie den Faktor eins durch Determinante getrennt vor der ganzzahligen Adjunkten. So bleibt Ihre Lösung genau und leicht nachprüfbar.
