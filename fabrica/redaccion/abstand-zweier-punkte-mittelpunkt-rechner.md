---
tema: calc-distancia-punto-medio-de
titulo: Streckenlänge und Mitte aus den Koordinaten bestimmen
h1: Abstand zweier Punkte und Mittelpunkt berechnen
titulo_seo: Abstand zweier Punkte und Mittelpunkt berechnen online
descripcion: Geben Sie zwei Punkte in der Ebene oder im Raum ein und erhalten Sie ihren Abstand, die Koordinatendifferenzen und den Mittelpunkt der Verbindungsstrecke.
entradilla: Aus den Koordinaten von zwei Punkten ergeben sich die Länge der Strecke zwischen ihnen und ihre Mitte. Die dritte Koordinate dürfen Sie weglassen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Wie weit liegen zwei Punkte im Koordinatensystem auseinander? Die Antwort liefert der Satz des Pythagoras, angewendet auf die Unterschiede der Koordinaten.

### Zwei Größen, zwei Rechenwege

Für den **Abstand** bilden Sie zuerst Δx, Δy und gegebenenfalls Δz, also jeweils Wert des zweiten Punktes minus Wert des ersten. Danach gilt:

d = √(Δx² + Δy² + Δz²)

Für den **Mittelpunkt** wird nicht subtrahiert, sondern gemittelt: Jede Koordinate von M ist die halbe Summe der beiden zugehörigen Werte. Wer die Vorzeichen verwechselt, merkt das meist daran, dass M außerhalb der Strecke landet.

### Beispiel mit negativen Koordinaten

Gegeben sind P(-2 | 3) und Q(4 | -5).

1. Differenzen: Δx = 6 und Δy = -8.
2. Unter der Wurzel stehen die Quadrate beider Werte, das Minuszeichen fällt dabei weg.
3. Der Abstand beträgt **10,00** Längeneinheiten.
4. Die Mitte liegt bei M(1,00 | -1,00).

### Im Raum mit z-Koordinate

Nehmen Sie A(0 | 0 | 0) und B(2 | 3 | 6). Die Differenzen sind 2, 3 und 6, der Abstand ist 7,00 und der Mittelpunkt hat die Koordinaten (1,00 | 1,50 | 3,00). Bleiben die beiden z-Felder leer, rechnet der Rechner mit dem Wert 0 und damit rein in der Ebene.

### Zur Kontrolle

Die Reihenfolge der Punkte ändert das Ergebnis nicht: Vertauschen Sie P und Q, so drehen sich nur die Vorzeichen der Differenzen um, d und M bleiben gleich. Fallen beide Punkte zusammen, etwa zweimal (5 | -7), ist der Abstand 0,00 und der Mittelpunkt ist dieser Punkt selbst.

### Grenzen der Berechnung

Gemeint ist immer die geradlinige Entfernung in einem rechtwinkligen Koordinatensystem mit gleichen Einheiten auf allen Achsen. Wege entlang eines Gitters, Entfernungen auf einer Kugeloberfläche oder Abstände eines Punktes von einer Geraden oder Ebene sind andere Aufgaben. Die Eingaben dürfen betragsmäßig höchstens eine Million groß sein. Angezeigt wird gerundet: Die Diagonale zwischen (1 | 1) und (2 | 2) erscheint als 1,41, obwohl die Wurzel aus 2 unendlich viele Nachkommastellen hat. Rechnen Sie deshalb bei Folgeschritten lieber mit dem Wurzelausdruck weiter.
