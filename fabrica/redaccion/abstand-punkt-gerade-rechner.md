---
tema: calc-distancia-punto-recta-de
titulo: Lot fällen: Abstand und Fußpunkt aus der Koordinatenform
h1: Abstand Punkt–Gerade berechnen mit Lotfußpunkt
titulo_seo: Abstand Punkt Gerade berechnen: Rechner mit Lotfußpunkt
descripcion: Abstand eines Punktes von einer Geraden berechnen: Koeffizienten a, b, c und Punkt eingeben, Ergebnis mit Lotfußpunkt, Rechenweg und Beispiel zum Nachprüfen.
entradilla: Sie geben die Gerade in der Form a·x + b·y + c = 0 und einen Punkt ein. Ausgegeben werden die kürzeste Entfernung und die Stelle, an der das Lot auftrifft.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Die kürzeste Verbindung zwischen einem Punkt und einer Geraden trifft diese im rechten Winkel. Genau diese Strecke misst der Rechner. Er braucht fünf Angaben: die Koeffizienten a, b und c der Geraden sowie die Koordinaten x0 und y0 Ihres Punktes.

### Die Formel in zwei Schritten

Zuerst setzen Sie den Punkt in die linke Seite der Geradengleichung ein. Heraus kommt eine Zahl, die positiv, negativ oder null sein kann. Danach teilen Sie ihren Betrag durch die Länge des Normalenvektors:

**d = |a·x0 + b·y0 + c| / √(a² + b²)**

Für den Lotfußpunkt H brauchen Sie zusätzlich den Faktor t, also den eingesetzten Wert geteilt durch a² + b². Dann gilt H = (x0 − a·t, y0 − b·t). Anschaulich laufen Sie vom Punkt aus entlang der Normalen zurück, bis Sie auf der Geraden stehen.

### Durchgerechnetes Beispiel

Gegeben sind die Gerade 5x + 12y − 7 = 0 und der Punkt P(−3 | −4).

1. Einsetzen liefert den Wert −70,00.
2. Die Länge des Normalenvektors (5 | 12) ist 13,00.
3. Der Betrag 70 geteilt durch 13 ergibt **d = 5,38**.
4. Der Fußpunkt liegt gerundet bei H(−0,93 | 0,97).

Das Minuszeichen im ersten Schritt sagt nur, auf welcher Seite der Geraden der Punkt liegt: entgegen der Richtung, in die der Normalenvektor zeigt. Für die Entfernung zählt allein der Betrag.

### Zwei Sonderfälle zum Kontrollieren

Ist a = 0, verläuft die Gerade waagerecht. Bei 2y + 4 = 0 und dem Punkt (7 | 1) beträgt der Abstand 3,00, und der Fußpunkt ist (7 | −2): Der x-Wert bleibt erhalten.

Liegt der Punkt auf der Geraden, etwa (1 | 2) auf 2x + y − 4 = 0, lautet das Ergebnis 0,00 und H fällt mit dem Punkt zusammen.

### Was der Rechner nicht abdeckt

- Er arbeitet nur in der Ebene. Abstände im Raum, zu Ebenen oder zwischen windschiefen Geraden gehören nicht dazu.
- a und b dürfen nicht beide null sein, sonst beschreibt die Gleichung keine Gerade.
- Liegt Ihre Gerade als y = m·x + n vor, stellen Sie sie vorher um zu m·x − y + n = 0.
- Die Anzeige ist auf zwei Nachkommastellen gerundet. Brauchen Sie in einer Klausur den exakten Wert, lassen Sie die Wurzel im Nenner stehen.
