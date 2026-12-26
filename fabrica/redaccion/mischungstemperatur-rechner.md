---
tema: calc-temperatura-equilibrio-mezcla-de
titulo: Welche Temperatur stellt sich beim Mischen ein?
h1: Mischungstemperatur berechnen: Rechner zum Mischungsgesetz
titulo_seo: Mischungstemperatur berechnen: Rechner für zwei Stoffe
descripcion: Berechnen Sie die Endtemperatur, wenn zwei Körper oder Flüssigkeiten Wärme austauschen: mit Masse, spezifischer Wärmekapazität und Anfangstemperatur.
entradilla: Tragen Sie für beide Stoffe Masse, Wärmekapazität und Starttemperatur ein und erhalten Sie die gemeinsame Endtemperatur samt übertragener Wärme.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Gießt man Warmes zu Kaltem, gibt der eine Stoff Energie ab, die der andere aufnimmt. Am Ende haben beide dieselbe Temperatur. Geht unterwegs nichts verloren, lässt sich dieser Wert direkt ausrechnen.

### Das Mischungsgesetz

**Tf = (m1·c1·T1 + m2·c2·T2) / (m1·c1 + m2·c2)**

Die Endtemperatur ist ein gewichtetes Mittel. Als Gewicht zählt nicht die Masse allein, sondern das Produkt aus Masse m und spezifischer Wärmekapazität c. Geben Sie m in Kilogramm, c in J/(kg·K) und die Temperaturen in Grad Celsius ein.

### Warum das Gewicht entscheidet

Stellen Sie sich 1 kg eines Stoffs mit c = 4000 bei 80 °C vor, dazu 2 kg mit c = 1000 bei 20 °C. Der zweite Körper ist doppelt so schwer, speichert aber pro Grad insgesamt nur halb so viel Energie wie der erste. Das Ergebnis liegt deshalb bei **60,00 °C**, näher an der heißen Seite. Übertragen werden 80,00 kJ; der erste Stoff kühlt um 20 Grad ab, der zweite erwärmt sich um 40 Grad.

Sind Masse und Wärmekapazität gleich, landet man genau in der Mitte: je 1 kg mit c = 4200 bei 90 °C und 10 °C ergibt 50,00 °C.

Ein extremes Gegenstück: Ein heißes Teil (0,5 kg, c = 400, 200 °C) wird in 2 kg Flüssigkeit mit c = 4000 bei 15 °C getaucht. Die Wärmekapazitäten betragen 200 und 8000 J/K, und die Mischung kommt nur auf 19,51 °C.

### Das Vorzeichen der Wärme

Der Rechner bezieht die Wärmemenge auf den ersten Stoff. Gibt dieser Energie ab, ist sie positiv. Nimmt er Energie auf, erscheint ein Minus: 3 kg bei 0 °C und 1 kg bei 100 °C mit gleichem c von 1000 enden bei 25,00 °C, angezeigt werden -75000 J. Haben beide Stoffe von Anfang an dieselbe Temperatur, fließt gar nichts.

Negative Celsius-Werte sind erlaubt. Zwei gleiche Körper mit -10 °C und -30 °C treffen sich bei -20,00 °C.

### Was die Formel nicht erfasst

- Wärme, die an Gefäß und Umgebung geht. Im echten Kalorimeter liegt die Messung deshalb oft etwas neben der Rechnung.
- Schmelzen, Erstarren oder Verdampfen. Sobald ein Stoff den Aggregatzustand wechselt, braucht man zusätzlich die Umwandlungswärme.
- Chemische Reaktionen oder Lösungsvorgänge, die selbst Energie freisetzen oder verbrauchen.
- Wärmekapazitäten, die sich mit der Temperatur ändern. Hier gilt jedes c als konstant.
