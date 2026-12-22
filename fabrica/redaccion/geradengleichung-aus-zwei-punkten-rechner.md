---
tema: calc-recta-dos-puntos-de
titulo: Lineare Funktion bestimmen: Steigung und Achsenabschnitt
h1: Geradengleichung aus zwei Punkten berechnen: y = m·x + n
titulo_seo: Geradengleichung aus zwei Punkten: Rechner mit Graph
descripcion: Zwei Punkte eingeben und die Geradengleichung erhalten: Steigung m, y-Achsenabschnitt n und Nullstelle, dazu eine Zeichnung der Geraden zur Kontrolle.
entradilla: Aus den Koordinaten zweier Punkte ermittelt der Rechner den Funktionsterm der Geraden und zeigt, wie ihr Graph verläuft.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Wer lineare Funktionen untersucht, soll ihre Kennzeichen im Term, im Graphen und in der Wertetabelle wiederfinden. Liegen nur zwei Punkte vor, führt der Weg über das Steigungsdreieck zum Funktionsterm.

### Steigung aus den Differenzen

Sie teilen den Höhenunterschied durch den waagerechten Abstand:

m = (y2 − y1) / (x2 − x1)

Die Steigung gibt an, um wie viel y wächst, wenn x um 1 zunimmt. Ein negativer Wert bedeutet, dass der Graph nach rechts hin fällt.

### Achsenabschnitt und Nullstelle

Setzen Sie einen der Punkte ein und lösen Sie auf: n = y1 − m·x1. An der Stelle n schneidet die Gerade die y-Achse. Die Nullstelle erhalten Sie aus 0 = m·x + n, also x = −n/m, sofern m von null verschieden ist.

### Durchgerechnet

Gegeben sind P(1 | 2) und Q(3 | 8). Der Höhenunterschied ist 6, der waagerechte Abstand 2, folglich m = **3**. Mit P ergibt sich n = 2 − 3 · 1 = **−1**. Die Gleichung lautet y = 3x − 1, die Nullstelle liegt bei einem Drittel, gerundet 0,33.

Zur Probe setzen Sie Q ein: 3 · 3 − 1 ist tatsächlich 8.

### Wertetabelle und Sonderfälle

Aus der Gleichung lassen sich beliebige weitere Punkte ablesen. Gehen Sie in x jeweils um 1 weiter, ändert sich y stets um denselben Betrag, nämlich um m. Genau daran erkennt man Linearität in einer Tabelle.

- Durch (0 | 0) und (4 | 3) verläuft eine Ursprungsgerade mit m = 0,75; hier sind x und y proportional.
- Durch (1 | 5) und (7 | 5) ergibt sich die konstante Funktion y = 5 ohne Nullstelle.
- Durch (−2 | 3) und (4 | 0) fällt die Gerade mit m = −0,5 und erreicht die x-Achse bei 4.

### Was der Rechner nicht leistet

Haben beide Punkte denselben x-Wert, steht die Gerade senkrecht. Sie ist dann kein Funktionsgraph, und statt eines Ergebnisses erscheint ein Hinweis. Schnittpunkte zweier Geraden, Schnittwinkel oder die Streckenlänge werden nicht berechnet. Dezimalwerte erscheinen gerundet; in einer Klassenarbeit sollten Sie periodische Ergebnisse als Bruch stehen lassen. Ein Blick auf die Zeichnung hilft, vertauschte Koordinaten schnell zu bemerken.
