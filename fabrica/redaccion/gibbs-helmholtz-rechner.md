---
tema: calc-energia-libre-gibbs-de
titulo: Exergon oder endergon? Die Gibbs-Helmholtz-Gleichung anwenden
h1: Gibbs-Helmholtz-Rechner: ΔG und Gleichgewichtstemperatur
titulo_seo: Gibbs-Helmholtz-Gleichung Rechner: ΔG online berechnen
descripcion: Berechnen Sie ΔG aus Reaktionsenthalpie, Entropie und Temperatur, ordnen Sie das Vorzeichen ein und finden Sie die Temperatur, bei der ΔG null wird.
entradilla: Aus ΔH, ΔS und der Temperatur in Kelvin ergeben sich die freie Reaktionsenthalpie und der Punkt, an dem sich die Richtung umkehrt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Ob eine Reaktion in der angegebenen Richtung freiwillig ablaufen kann, entscheidet das Vorzeichen von ΔG. Die Gleichung verknüpft dafür einen Enthalpie- mit einem Entropiebeitrag:

**ΔG = ΔH − T · ΔS**

Achten Sie auf die Einheiten. ΔH wird in kJ/mol eingegeben, ΔS dagegen in J/(mol·K). Deshalb teilt der Rechner den Entropiewert durch 1000, bevor er ihn verwendet. Die Temperatur gehört in Kelvin.

### Rechenbeispiel

Gegeben sind ΔH = −91,88 kJ/mol und ΔS = −198,11 J/(mol·K) bei 298,15 K. Das Ergebnis ist **ΔG = −32,81 kJ/mol**, die Reaktion ist also exergon.

Weil auch die Entropie abnimmt, wirkt die Wärme hier gegen die Reaktion. Setzt man ΔG gleich null, folgt T = 1000 · ΔH / ΔS = 463,79 K. Oberhalb dieser Temperatur wird ΔG positiv.

### Das Gegenstück

Bei ΔH = 178 und ΔS = 161 liegt der Fall andersherum. Bei 298 K erhalten Sie 130,02 kJ/mol, bei 1200 K dagegen −15,20 kJ/mol. Der Wechsel liegt bei 1.105,59 K. Erst die hohe Temperatur macht den Entropiegewinn groß genug.

### Vorzeichen als Schnelltest

Vor dem Rechnen lohnt ein Blick auf beide Vorzeichen. Ist ΔH negativ und ΔS positiv, bleibt ΔG bei jeder Temperatur negativ. Im umgekehrten Fall, also bei positivem ΔH und negativem ΔS, wird ΔG nie negativ. Nur wenn beide Größen dasselbe Vorzeichen tragen, gibt es eine Temperatur, an der sich das Verhalten ändert.

### Grenzen des Modells

Gerechnet wird mit temperaturunabhängigen Werten für ΔH und ΔS. Das ist eine Näherung. Ändert ein Stoff zwischen der Bezugstemperatur und Ihrem T den Aggregatzustand, stimmen die eingesetzten Zahlen nicht mehr.

Über die Geschwindigkeit sagt ΔG nichts aus. Eine exergone Reaktion kann durch eine hohe Aktivierungsenergie praktisch stillstehen, etwa solange kein Katalysator oder Zündfunke vorhanden ist.

Schließlich gilt das Ergebnis nur für die Bedingungen, zu denen Ihre Eingaben gehören. Mit Standardwerten erhalten Sie eine Aussage über Standardbedingungen, nicht über beliebige Konzentrationen oder Drücke. Sind ΔH und ΔS beide null oder heben sich die Beiträge genau auf, zeigt der Rechner 0,00 an.
