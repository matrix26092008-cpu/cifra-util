---
tema: calc-campo-magnetico-hilo-solenoide-de
titulo: Flussdichte um Leiter, in der Schleife und in der Spule
h1: Magnetfeld-Rechner: gerader Leiter, Leiterschleife und Spule
titulo_seo: Magnetfeld berechnen: Leiter, Schleife und lange Spule
descripcion: Berechnen Sie die magnetische Flussdichte eines geraden Leiters, im Zentrum einer Leiterschleife oder im Inneren einer langen Spule mit Beispielwerten.
entradilla: Wählen Sie die Anordnung und geben Sie Strom und Abmessungen ein; die Flussdichte erscheint in Mikrotesla.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Jeder elektrische Strom ist von einem Magnetfeld umgeben. Wie stark es an einem Ort ist, hängt entscheidend von der Form des Leiters ab.

### Drei Anordnungen, drei Formeln

1. **Gerader Leiter:** B = μ0 · I / (2π · d), wobei d den Abstand zum Draht angibt.
2. **Mitte einer Leiterschleife:** B = μ0 · N · I / (2R), mit N Windungen und dem Radius R.
3. **Lange, schlanke Spule:** B = μ0 · μr · N · I / L, wobei L die Spulenlänge ist.

Abstände, Radius und Länge geben Sie in Zentimetern ein.

### Am geraden Draht

Fließen 5 A, so misst man in 10 cm Abstand 10,00 µT, also rund 0,01 mT. Bei 20 A und nur 2 cm sind es 200,00 µT. Die Flussdichte nimmt mit 1/d ab: Doppelter Abstand bedeutet halbes Feld.

### Schleife und Windungen

Eine einzelne Schleife mit 10 cm Radius und 5 A erzeugt im Zentrum 31,42 µT. Wickelt man 50 Windungen mit 5 cm Radius und schickt 2 A hindurch, entstehen 1.256,64 µT.

### Die Spule und ihr Kern

Für 500 Windungen auf 25 cm bei 2 A ergibt sich eine Windungsdichte von 2.000 je Meter und eine Flussdichte von **5.026,55 µT**, das sind 5,03 mT. Entscheidend ist dabei das Verhältnis N/L, nicht die Windungszahl allein: 1000 Windungen auf 50 cm bei 1 A liefern 2.513,27 µT.

Ein Kern mit der Permeabilitätszahl μr vervielfacht den Wert. Mit μr = 200, 100 Windungen, 0,5 A und 20 cm Länge erreicht man 62,83 mT.

### Gültigkeit der Näherungen

Die Leiterformel setzt einen sehr langen Draht voraus; nahe an seinen Enden weicht das Feld ab. Die Spulenformel gilt im Inneren, fern von den Öffnungen, und nur wenn die Länge deutlich größer als der Durchmesser ist. Bei Eisenkernen ist μr nicht konstant, sondern hängt von der Feldstärke ab, und der Kern kann in die Sättigung geraten. Die Überlagerung mit dem Erdfeld oder mit benachbarten Leitern wird nicht berücksichtigt, ebenso wenig die Richtung des Feldes, die Sie mit der Rechte-Faust-Regel bestimmen.
