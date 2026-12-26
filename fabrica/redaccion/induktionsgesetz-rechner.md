---
tema: calc-induktionsgesetz-de
titulo: Induktionsspannung aus dem Differenzenquotienten
h1: Induktionsgesetz-Rechner: Spannung und magnetischer Fluss
titulo_seo: Induktionsgesetz-Rechner: Induktionsspannung bestimmen
descripcion: Mittlere Induktionsspannung einer Spule aus Flussdichte, Fläche oder Fluss berechnen. Mit Vorzeichen nach der Lenzschen Regel und durchgerechnetem Beispiel.
entradilla: Ändert sich der magnetische Fluss durch eine Spule, entsteht eine Spannung. Hier berechnen Sie ihren Mittelwert für das gewählte Zeitintervall.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Der magnetische Fluss gibt an, wie viel Feld eine Leiterschleife durchsetzt: Φ = B·A·cos θ. Dabei ist θ der Winkel zwischen den Feldlinien und der Flächennormalen. Bei θ = 0° steht die Spule dem Feld frontal gegenüber, bei 90° gleiten die Feldlinien an ihr vorbei.

### Das Gesetz mit mittlerer Änderungsrate

Für eine Spule mit N Windungen lautet es ε = −N·(Φ2 − Φ1)/Δt. Entscheidend ist also nicht, wie groß der Fluss ist, sondern wie rasch er sich ändert. Das Minuszeichen drückt die Lenzsche Regel aus: Die induzierte Spannung wirkt ihrer Ursache entgegen.

### Durchgerechnet: Feld wird eingeschaltet

Eine Spule hat 100 Windungen und 100 cm² Querschnitt, der Winkel beträgt 0°. Innerhalb von 0,1 s wächst die Flussdichte von 0 auf 0,5 T. Das Produkt N·ΔΦ ist 0,50 Wb. Geteilt durch die Zeit ergibt sich ein Betrag von 5 V, angezeigt als -5,00 V, weil der Fluss zunimmt.

### Welche Größe ändert sich?

- **Flussdichte:** 200 Windungen, 0,05 m², 60° und eine Abnahme von 0,8 T auf 0,2 T in 20 ms liefern 150,00 V.
- **Fläche:** Schrumpft eine Schleife mit 50 Windungen bei 400 mT in 0,5 s von 200 cm² auf 50 cm², entstehen 0,60 V.
- **Fluss direkt:** Steigt er bei einer einzelnen Windung in 2 ms von 3 mWb auf 7 mWb, sind es -2,00 V.

### Fälle ohne Spannung

Steht eine Spule mit 300 Windungen unter 90° im Feld, bleibt die Anzeige bei 0,00 V, selbst wenn die Flussdichte auf 1 T steigt. Dasselbe gilt für 500 Windungen, durch die ein gleichbleibender Fluss von 0,02 Wb geht.

### Grenzen

Der Rechner liefert einen Mittelwert. Verläuft die Änderung ungleichmäßig, kann die Momentanspannung zeitweise deutlich davon abweichen; dafür bräuchten Sie die Ableitung dΦ/dt. Stromstärke, Widerstand der Wicklung und Selbstinduktion werden nicht berechnet. Außerdem wird vorausgesetzt, dass das Feld homogen ist und alle Windungen gleich durchsetzt. Kontrollieren Sie besonders die Flächeneinheit, denn Quadratzentimeter und Quadratmeter liegen um vier Zehnerpotenzen auseinander.
