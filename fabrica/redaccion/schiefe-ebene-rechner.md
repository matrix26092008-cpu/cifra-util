---
tema: calc-plano-inclinado-rozamiento-de
titulo: Haftet der Klotz noch oder rutscht er schon?
h1: Schiefe Ebene mit Reibung berechnen: Kräfte und Beschleunigung
titulo_seo: Schiefe Ebene Rechner: Hangabtriebskraft und Reibung
descripcion: Berechnen Sie Hangabtrieb, Normalkraft und Reibung auf der geneigten Ebene, prüfen Sie die Haftbedingung und erhalten Sie Beschleunigung und Fahrzeit.
entradilla: Masse, Neigungswinkel, Haft- und Gleitreibungszahl sowie die Länge der Bahn reichen für die vollständige Kraftbetrachtung.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Auf einer Rampe zieht die Gewichtskraft weiterhin senkrecht nach unten. Nützlich wird sie erst, wenn man sie zerlegt: in einen Teil entlang der Bahn und einen, der den Körper auf die Unterlage presst.

### Zerlegung

- Hangabtriebskraft: m · g · sin θ
- Normalkraft: m · g · cos θ

Für 10 kg, 30 Grad und g = 10 sind das 50,00 N und 86,60 N.

### Die Haftbedingung

Bevor irgendetwas beschleunigt wird, muss die Haftung überwunden sein. Das geschieht nur, wenn tan θ größer als die Haftreibungszahl ist. Erst dann gilt

a = g · (sin θ − μ_Gleit · cos θ)

Die Masse steht nicht in dieser Gleichung. Ein schwerer und ein leichter Klotz mit gleicher Oberfläche gleiten also gleich schnell.

### Zwei Beläge im Vergleich

Mit 0,5 für Haften und 0,2 für Gleiten setzt sich der Klotz in Bewegung. Die Gleitreibung beträgt 17,32 N, die Beschleunigung **3,27 m/s²**. Nach 2 Metern sind 1,11 Sekunden vergangen und 3,62 m/s erreicht.

Mit 0,8 und 0,6 könnte die Haftung bis zu 69,28 N aufbringen. Benötigt werden nur 50 N, und genau so groß ist sie dann auch. Der Klotz **bleibt liegen**. Die Haftreibung passt sich also dem Zug nach unten an und ist nicht automatisch so groß wie ihr Höchstwert. Wer in diesem Fall mit 69,28 N weiterrechnet, erhielte eine Kraft bergauf, die es gar nicht gibt.

### Grenzfälle zum Nachprüfen

Ohne jede Reibung und bei 30 Grad ergeben sich 5 m/s². Auf 10 Metern braucht der Körper 2 Sekunden und hat am Ende 10 m/s. Auf der Waagrechten, also bei 0 Grad, ist der Hangabtrieb null und die Normalkraft mit 100 N gleich dem Gewicht.

### Modellannahmen

Betrachtet wird ein Körper, der aus der Ruhe startet und gleitet, nicht rollt. Neigung und Reibungszahlen bleiben über die ganze Strecke gleich, Luftwiderstand fehlt. Zusätzliche Zugkräfte, Seile oder Umlenkrollen sind nicht vorgesehen, ebenso wenig ein Klotz, den man bergauf anstößt. Die Reibungszahlen müssen Sie selbst vorgeben, der Rechner schätzt sie nicht.
