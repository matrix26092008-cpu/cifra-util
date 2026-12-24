---
tema: calc-distribucion-normal-de
titulo: Glockenkurve verstehen: vom z-Wert zur Wahrscheinlichkeit
h1: Normalverteilung-Rechner mit z-Wert und Intervall
titulo_seo: Normalverteilung-Rechner: Wahrscheinlichkeit und z-Wert
descripcion: Normalverteilung berechnen: Geben Sie Erwartungswert und Standardabweichung ein und erhalten Sie P(X ≤ x), P(a ≤ X ≤ b) sowie den z-Wert ohne Tabelle.
entradilla: Aus Erwartungswert, Standardabweichung und Grenzen bestimmt der Rechner die gesuchten Flächen unter der Glockenkurve.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

Bei einer normalverteilten Zufallsgröße ist eine Wahrscheinlichkeit nichts anderes als eine Fläche unter der Glockenkurve. Der Erwartungswert μ verschiebt die Kurve nach links oder rechts, die Standardabweichung σ macht sie breiter oder schmaler. Die Gesamtfläche bleibt dabei immer gleich 1.

### Standardisieren

Damit man nicht für jede Kurve eine eigene Tabelle braucht, rechnet man um:

**z = (x − μ)/σ**

Danach liest man Φ(z) ab, also die Fläche links von z unter der Standardnormalverteilung. Ein Intervall ergibt sich als Differenz:

P(a ≤ X ≤ b) = Φ((b − μ)/σ) − Φ((a − μ)/σ)

### Beispiel mit der Standardkurve

Setzen Sie μ = 0, σ = 1 und x = 1. Der z-Wert ist dann 1,00, und P(X ≤ 1) beträgt 0,84. Oberhalb der Grenze liegen 0,16. Für das Intervall von −1 bis 1 erhalten Sie 0,68, die bekannte Fläche innerhalb einer Standardabweichung um die Mitte.

### Beispiel mit anderen Parametern

Mit μ = 10 und σ = 2 fragen Sie nach x = 10 und nach dem Bereich von 8 bis 14. Weil x genau in der Mitte liegt, ist z = 0,00 und die Wahrscheinlichkeit 0,50. Die Intervallgrenzen entsprechen −1,00 und 2,00; dazwischen liegen 0,82. Das Intervall ist also nicht symmetrisch, und gerade dann lohnt sich eine Skizze mit schraffierter Fläche.

### Typische Stolperstellen

- Die Varianz σ² mit σ verwechseln: Ziehen Sie vorher die Wurzel.
- Bei „mehr als“ das Gegenereignis vergessen: Rechnen Sie 1 minus Φ(z).
- Einem einzelnen Punkt Wahrscheinlichkeit zuschreiben: Bei stetigen Größen ist sie null.

### Was der Rechner nicht leistet

Er prüft nicht, ob Ihre Daten tatsächlich glockenförmig verteilt sind. Schiefe Verteilungen, zwei Gipfel oder harte Untergrenzen sprechen dagegen. Auch die Umkehraufgabe, zu einer vorgegebenen Wahrscheinlichkeit die passende Grenze zu finden, löst er nicht, und eine Näherung der Binomialverteilung mit Stetigkeitskorrektur müssen Sie selbst vorbereiten. Angezeigt werden zwei Nachkommastellen. Weit draußen in den Rändern steht deshalb mitunter 0,00 oder 1,00, obwohl der exakte Wert nur sehr nah daran liegt.
