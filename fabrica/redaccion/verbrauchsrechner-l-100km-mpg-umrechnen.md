---
tema: calc-consumo-combustible-conversion-de
titulo: Kraftstoffverbrauch umrechnen: l/100 km, km/l und mpg
h1: Verbrauchsrechner: l/100 km in mpg und km/l umrechnen
titulo_seo: Verbrauchsrechner: l/100 km, mpg und km/l umrechnen
descripcion: Rechnen Sie den Kraftstoffverbrauch zwischen Litern auf 100 km, Kilometern pro Liter und Meilen pro US-Gallone um, mit den exakten Faktoren des NIST.
entradilla: Ein Datenblatt nennt l/100 km, ein US-Prospekt mpg. Hier wechseln Sie mit einem Klick zwischen beiden und auch zu km/l.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Auf deutschen Datenblättern steht der Verbrauch in Litern auf 100 Kilometer. Im Ausland begegnen Ihnen Meilen pro Gallone oder Kilometer pro Liter. Das ist nicht nur eine andere Einheit, sondern auch eine andere Denkrichtung, und genau darin liegt die Falle.

### Weniger oder mehr ist besser?

- Bei **l/100 km** ist ein kleiner Wert sparsam.
- Bei **mpg** und **km/l** ist ein großer Wert sparsam.

Zwischen l/100 km und den beiden anderen besteht deshalb ein Kehrwert-Zusammenhang. Verdoppelt sich der mpg-Wert, halbiert sich der Verbrauch je 100 km.

### Welche Faktoren gelten

Der Rechner folgt dem NIST (Special Publication 811, Anhang B.8). Eine Meile ist exakt festgelegt und entspricht gerundet 1,61 Kilometern. Eine US-Gallone entspricht 231 Kubikzoll, gerundet 3,79 Litern (NIST Handbook 44). Daraus folgt: 1 mpg entspricht etwa 0,43 km/l. Für den Verbrauch gibt das NIST die Faustregel an, rund 235,21 durch die Meilen pro Gallone zu teilen.

Die Formeln im Überblick:

1. km/l = 100 / (l/100 km)
2. mpg = km/l · (Liter je Gallone) / (Kilometer je Meile)
3. l/100 km = 100 / (km/l)

### Beispiele mit den Prüfwerten

Ein Auto mit **8 l/100 km** schafft 12,5 km/l. Das sind **29,4 mpg**.

In die andere Richtung:

- **30 mpg** ergeben 7,84 l/100 km.
- **50 mpg** ergeben 4,7 l/100 km.
- **4 l/100 km** entsprechen 58,8 mpg.
- **12,5 km/l** ergeben wahlweise 8 l/100 km oder 29,4 mpg.

Wählen Sie links und rechts dieselbe Einheit, bekommen Sie Ihren Wert unverändert zurück. Das ist praktisch, um die Eingabe schnell zu prüfen, bevor Sie die Einheit wechseln.

### Worauf Sie achten sollten

- Gerechnet wird mit der **US-Gallone**, nicht mit anderen Hohlmaßen. Die britische Gallone ist anders groß, ein mpg-Wert aus dem Vereinigten Königreich passt deshalb nicht.
- Das Ergebnis ist reine Einheitenumrechnung. Wie viel ein bestimmtes Fahrzeug im Alltag verbraucht, sagt es nicht, denn Normwerte und Praxis weichen oft voneinander ab.
- Null und negative Werte ergeben keinen sinnvollen Verbrauch und werden nicht angenommen.
