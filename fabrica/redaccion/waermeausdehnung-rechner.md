---
tema: calc-dilatacion-termica-de
titulo: Wie viel länger, größer oder voller wird es beim Erwärmen?
h1: Wärmeausdehnung berechnen: Länge, Fläche und Volumen
titulo_seo: Wärmeausdehnung Rechner für Länge, Fläche und Volumen
descripcion: Längen-, Flächen- und Volumenänderung bei Erwärmung oder Abkühlung berechnen: Formeln mit Ausdehnungskoeffizient, Beispiele und Grenzen der Näherung.
entradilla: Geben Sie Ausgangsmaß, Ausdehnungskoeffizient und Temperaturänderung ein. Der Rechner zeigt die Änderung und das neue Maß.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Feste und flüssige Stoffe verändern ihre Abmessungen, wenn sich die Temperatur ändert. Wie stark, hängt von drei Dingen ab: vom Material, vom Ausgangsmaß und von der Temperaturdifferenz.

### Drei Formeln

- **Länge:** ΔL = α·L₀·ΔT
- **Fläche:** ΔA ≈ 2α·A₀·ΔT
- **Volumen:** ΔV = γ·V₀·ΔT

α heißt Längenausdehnungskoeffizient, γ Volumenausdehnungskoeffizient. Die Koeffizienten werden als Vielfache von 10^-6 pro Kelvin eingetragen. Die 10, die beim Öffnen der Seite im Feld steht, ist nur eine Übungszahl und gehört zu keinem Werkstoff; ersetzen Sie sie durch Ihren Wert. Eine Differenz in Kelvin ist zahlengleich mit einer in Grad Celsius.

### Beispiele zur Länge

Ein 10 m langes Teil mit α = 12·10^-6 je Kelvin wird um 50 K wärmer. Es wächst um 6,00 mm und misst danach gerundet 10,01 m. Kühlt dagegen ein 25 m langer Stab mit dem Koeffizienten 20 um 40 K ab, ist ΔT negativ: Die Änderung beträgt -20,00 mm, die neue Länge 24,98 m.

### Fläche und Volumen

Eine Platte von 4 m², α = 25, ΔT = 100 K, gewinnt 200,00 cm². Im Flächenmodus verdoppelt der Rechner den Koeffizienten auf 50 und meldet als neue Fläche 4,02 m².

Beim Volumen geben Sie γ direkt an. 2 m³ Flüssigkeit mit γ = 1.000 dehnen sich bei 30 K Erwärmung um 60,00 Liter aus, das sind 3,00 % des Ausgangsvolumens; zusammen 2,06 m³. Für 0,5 m³ mit γ = 200 und 20 K sind es 2,00 Liter.

### Grenzen

Die Flächenformel ist eine Näherung, weil sie das sehr kleine quadratische Glied weglässt. Außerdem setzen alle drei Gleichungen voraus, dass der Koeffizient im betrachteten Temperaturbereich konstant bleibt und kein Phasenwechsel stattfindet. Wird ein Bauteil an der Ausdehnung gehindert, entstehen Spannungen; diese berechnet das Werkzeug nicht.

Den passenden Koeffizienten entnehmen Sie dem Tafelwerk oder dem Datenblatt Ihres Werkstoffs. Achten Sie darauf, ob dort α oder γ tabelliert ist. Bei null Temperaturänderung bleibt alles beim Alten: Aus 100 m werden wieder 100,00 m. Hohlräume in einem Gefäß und die Ausdehnung der Flüssigkeit darin müssten Sie getrennt berechnen und dann vergleichen.
