---
tema: calc-elektrische-feldstaerke-de
titulo: Punktladung oder Plattenpaar: zwei Wege zur Feldstärke
h1: Elektrische Feldstärke berechnen: Punktladung und Platten
titulo_seo: Elektrische Feldstärke berechnen: Ladung, Abstand, Platten
descripcion: Feldstärke und Potenzial einer Punktladung oder das homogene Feld zwischen Platten berechnen, mit Formeln, Rechenbeispiel und Grenzen der Modelle.
entradilla: Geben Sie Ladung und Abstand oder Spannung und Plattenabstand ein. Sie erhalten die Feldstärke und das passende Potenzial.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

In der Oberstufe begegnen Ihnen zwei Grundformen des elektrischen Feldes. Um eine einzelne Ladung breitet es sich radialsymmetrisch aus, zwischen zwei parallelen Platten ist es näherungsweise überall gleich stark. Der Rechner deckt beide Fälle mit je einem eigenen Modus ab.

### Das Radialfeld

Für eine Punktladung q im Abstand r gilt E = k·|q|/r². Das Potenzial folgt aus V = k·q/r und behält das Vorzeichen der Ladung, während die Feldstärke als Betrag angegeben wird. Die Konstante k ergibt sich aus k = 1/(4π·ε0), wobei die elektrische Feldkonstante ε0 rund 8,85·10^-12 F/m beträgt.

Ein Rechenbeispiel: Eine Ladung von 2 nC wird in 10 cm Entfernung betrachtet. Die Feldstärke beträgt 1.797,51 V/m, das Potenzial 179,75 V. Ersetzen Sie die Ladung durch -5 µC und den Abstand durch 2 m, so ergeben sich 11.234,44 V/m und ein negatives Potenzial von -22.468,88 V.

Wegen des Quadrats im Nenner reagiert E viel empfindlicher auf den Abstand als V. Schon bei 3 nC in 3 mm Entfernung erreicht die Feldstärke 2.995.850,60 V/m.

### Das Feld zwischen Platten

Hier reicht die Formel E = |U|/d. Bei 100 V und 1 cm Plattenabstand erhalten Sie 10.000,00 V/m. Liegen 6 kV an zwei Platten im Abstand von 2 mm, sind es 3.000.000,00 V/m. Eine umgepolte Spannung von -12 V bei 0,5 m führt zu 24,00 V/m: Der Betrag bleibt positiv, nur die Richtung des Feldes kehrt sich um.

### Was das Modell nicht erfasst

- Die Ladung wird als Punkt behandelt. Bei ausgedehnten Körpern in geringer Entfernung stimmt das nicht mehr.
- Mehrere Ladungen werden nicht überlagert. Dafür müssten Sie die Feldvektoren selbst addieren.
- Die Randfelder eines Kondensators bleiben unberücksichtigt, die Platten gelten als sehr groß gegenüber ihrem Abstand.
- Gerechnet wird mit ε0, also ohne Dielektrikum zwischen Ladung und Messpunkt.

Ist die Ladung null, liefert der Rechner für Feld und Potenzial schlicht 0,00. Prüfen Sie vor dem Ablesen die gewählten Einheiten, denn eine Verwechslung von Millimeter und Meter verändert das Ergebnis um mehrere Zehnerpotenzen.
