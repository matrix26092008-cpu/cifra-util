---
tema: calc-poligono-regular-de
titulo: Winkel und Flächeninhalt über das Bestimmungsdreieck
h1: Regelmäßiges Vieleck berechnen: Winkel, Umfang und Fläche
titulo_seo: Regelmäßiges Vieleck Rechner: Winkel, Umfang, Fläche
descripcion: Geben Sie Eckenzahl und Seitenlänge ein: Innen-, Außen- und Mittelpunktswinkel, Umfang, Inkreis- und Umkreisradius sowie Flächeninhalt im Überblick.
entradilla: Aus nur zwei Angaben, der Zahl der Ecken und der Länge einer Seite, ergeben sich alle Größen eines regelmäßigen Vielecks.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Verbinden Sie den Mittelpunkt eines regelmäßigen Vielecks mit allen Ecken, so zerfällt die Figur in gleichschenklige Bestimmungsdreiecke. Wer eines davon versteht, kennt das ganze Vieleck.

### Die Winkel

Der Mittelpunktswinkel ist **360° / n**. Ebenso groß ist der Außenwinkel. Den Innenwinkel erhalten Sie mit **(n − 2) · 180° / n**, die Summe aller Innenwinkel mit (n − 2) · 180°.

Die Basiswinkel des Bestimmungsdreiecks sind jeweils halb so groß wie der Innenwinkel.

### Längen und Fläche

Mit der Seitenlänge l gilt:

- Umfang P = n · l
- Inkreisradius a = l / (2 · tan(π/n))
- Umkreisradius R = l / (2 · sin(π/n))
- Flächeninhalt A = P · a / 2

Die letzte Formel lässt sich anschaulich begründen: Jedes Teildreieck hat die Grundseite l und die Höhe a, und davon gibt es n Stück.

### Durchgerechnet: Sechseck mit Seitenlänge 10

Der Mittelpunktswinkel beträgt 60°, der Innenwinkel 120° und die Winkelsumme 720°. Der Umfang ist 60, der Inkreisradius 8,66. Als Flächeninhalt ergeben sich 259,81 Quadrateinheiten.

Auffällig: Der Umkreisradius ist mit 10 genauso lang wie die Seite. Die Bestimmungsdreiecke des Sechsecks sind nämlich gleichseitig.

### Zum Vergleich

Beim Quadrat mit Seitenlänge 5 liefert der Rechner einen Umkreisradius von 3,54 und die Fläche 25,00. Beim Achteck mit Seite 1 misst jeder Innenwinkel 135°, die Fläche beträgt 4,83.

### Typische Verwechslungen

Inkreisradius und Umkreisradius werden leicht vertauscht. Der Inkreisradius reicht vom Mittelpunkt senkrecht auf eine Seite und ist die Höhe des Bestimmungsdreiecks. Der Umkreisradius führt zu einer Ecke und bildet einen Schenkel desselben Dreiecks. Er ist deshalb stets der längere von beiden.

### Grenzen

Alle Ergebnisse setzen gleich lange Seiten und gleich große Winkel voraus. Für ein unregelmäßiges Vieleck müssen Sie die Figur selbst in Teilflächen zerlegen. Mindestens drei Ecken sind erforderlich. Geben Sie die Seitenlänge in einer beliebigen Einheit ein; Radien und Umfang tragen dann dieselbe Einheit, die Fläche deren Quadrat. Die Werte sind auf zwei Nachkommastellen gerundet, was beim Weiterrechnen kleine Abweichungen bewirken kann.
