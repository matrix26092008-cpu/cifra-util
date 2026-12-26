---
tema: calc-angulos-poligono-triangulo-de
titulo: Der letzte Winkel ergibt sich aus der Winkelsumme
h1: Fehlenden Winkel berechnen: Dreieck und Vieleck
titulo_seo: Fehlenden Winkel berechnen im Dreieck und Vieleck – Rechner
descripcion: Eckenzahl und bekannte Innenwinkel eingeben: Der Rechner liefert den fehlenden Winkel, die Innenwinkelsumme und, wo sinnvoll, den Außenwinkel dazu.
entradilla: Sind alle Innenwinkel bis auf einen bekannt, lässt sich der letzte sofort bestimmen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Jedes Vieleck mit n Ecken hat eine feste Summe seiner Innenwinkel: (n − 2) · 180°. Anschaulich lässt sich eine solche Figur in n − 2 Dreiecke zerlegen, und jedes davon steuert 180° bei.

### Die Rechnung in zwei Schritten

Zuerst bestimmen Sie die Winkelsumme aus der Eckenzahl. Dann ziehen Sie alle bekannten Winkel ab:

fehlender Winkel = (n − 2) · 180° − Summe der bekannten Winkel

Sie brauchen dafür genau n − 1 Angaben.

### Im Dreieck

Gegeben sind 50° und 60°. Zusammen ergeben sie 110,00°, es bleiben 70,00° bis zur Summe von 180,00°. Der zugehörige Außenwinkel beträgt 110,00°, also genau so viel wie die beiden anderen Innenwinkel zusammen.

Bei 90° und 45° fehlen 45,00°: ein rechtwinkliges Dreieck mit zwei gleichen spitzen Winkeln. Auch Dezimalzahlen sind möglich, etwa 30,5° und 89,5°, womit der dritte Winkel 60,00° misst.

### Mehr als drei Ecken

- Viereck mit dreimal 90°: Der vierte Winkel ist ebenfalls 90,00°, die Summe 360,00°.
- Fünfeck mit 100°, 110°, 120° und 90°: Die Summe ist 540,00°, die bekannten Winkel machen 420,00° aus, der Rest sind 120,00° mit einem Außenwinkel von 60,00°.
- Sechseck mit fünfmal 100°: Es fehlen 220,00° von 720,00°.

Im letzten Fall ist der Winkel größer als 180°. Die Figur hat dort eine einspringende Ecke, sie ist nicht konvex, und deshalb wird kein Außenwinkel ausgegeben.

### Worauf Sie achten sollten

Ergibt die Rechnung null oder eine negative Zahl, passen die Angaben nicht zu einem Vieleck mit dieser Eckenzahl. Meist ist dann n falsch gewählt oder ein Wert vertippt. Der Rechner zeichnet die Figur nicht und prüft keine Seitenlängen: Zu denselben Winkeln gehören unterschiedlich große und unterschiedlich geformte Figuren.

Regelmäßige Vielecke sind ein Sonderfall, bei dem alle Winkel gleich sind. Dort teilt man die Winkelsumme einfach durch n, ohne eine einzelne Lücke zu suchen. In Aufgaben mit Skizze lohnt sich außerdem ein Blick auf Neben- und Scheitelwinkel, denn oft muss ein Innenwinkel erst daraus gewonnen werden, bevor die Winkelsumme weiterhilft.
