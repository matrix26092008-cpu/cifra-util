---
tema: calc-coordenadas-polares-de
titulo: Abstand und Winkel statt Rechts- und Hochwert
h1: Polarkoordinaten umrechnen: kartesisch und polar
titulo_seo: Polarkoordinaten umrechnen: Rechner in beide Richtungen
descripcion: Rechnen Sie kartesische Koordinaten in Polarkoordinaten um und zurück, wahlweise im Gradmaß oder Bogenmaß, mit richtigem Winkel in jedem Quadranten.
entradilla: Aus x und y werden Radius und Winkel, oder umgekehrt, ohne dass Sie den Quadranten von Hand korrigieren müssen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Kurven wie Kreise oder Spiralen um den Ursprung lassen sich oft viel einfacher beschreiben, wenn man nicht x und y angibt, sondern die Entfernung r vom Nullpunkt und den Winkel φ zur positiven x-Achse.

### Die beiden Richtungen

Von polar nach kartesisch: **x = r · cos φ** und **y = r · sin φ**.

Von kartesisch nach polar: r = √(x² + y²), und für den Winkel wird atan2(y, x) benutzt.

### Die Falle mit dem Arkustangens

Wer nur arctan(y/x) eintippt, erhält für zwei gegenüberliegende Punkte denselben Wert. Beim Punkt (−1 | 1) käme −45° heraus, obwohl er links oben liegt. Von Hand müsste man 180° addieren. Die Funktion atan2 wertet beide Vorzeichen aus und gibt direkt 135,00° an, im Bogenmaß 2,36. Der Radius beträgt 1,41.

### Weitere Beispiele

Für (3 | 4) ergibt sich r = 5,00 und φ = 53,13°, also 0,93 im Bogenmaß.

Der Punkt (0 | −2) liegt senkrecht unter dem Ursprung. Angezeigt werden r = 2,00 und φ = −90,00°. Wer lieber nur nichtnegative Winkel unterhalb einer vollen Umdrehung verwendet, liest 270,00° ab.

Auf der negativen x-Achse, bei (−5 | 0), wird 180,00° gewählt. Der Hauptwert ist nämlich größer als −180° und höchstens 180°.

### Zurück zu x und y

Wählen Sie zuerst die Einheit des Winkels. Mit r = 2 und 60° erhalten Sie x = 1,00 und y = 1,73. Ein Winkel von π im Bogenmaß bei r = 4 führt auf den Punkt (−4,00 | 0,00). Mit r = 10 und −45° liegt das Ergebnis bei (7,07 | −7,07).

### Hinweise zur Eingabe

- Der Radius darf nicht negativ sein. Er misst einen Abstand.
- Im Ursprung ist der Winkel unbestimmt. Der Rechner zeigt dort 0 an und kennzeichnet den Sonderfall.
- Die Ergebnisse sind gerundet. Exakte Ausdrücke wie Wurzeln oder Vielfache von π sollten Sie selbst notieren.
- Achten Sie darauf, ob Ihr Taschenrechner auf DEG oder RAD steht, wenn Sie nachrechnen.

Eine Probe gelingt schnell: Rechnen Sie das Ergebnis in der Gegenrichtung wieder zurück. Kommt, abgesehen von Rundungen, der Ausgangspunkt heraus, stimmen Radius und Winkel.
