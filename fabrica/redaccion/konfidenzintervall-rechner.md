---
tema: calc-intervalo-confianza-de
titulo: Wie weit kann die Schätzung vom wahren Wert liegen?
h1: Konfidenzintervall berechnen für Mittelwert und Anteil
titulo_seo: Konfidenzintervall Rechner für Mittelwert und Anteilswert
descripcion: Konfidenzintervall für einen Mittelwert bei bekanntem σ oder für einen Anteil nach Wald und Wilson berechnen. Mit Beispielen, Deutung und typischen Fehlern.
entradilla: Aus einer Stichprobe wird ein Bereich statt eines einzelnen Werts, je nach gewähltem Konfidenzniveau enger oder breiter.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Eine Stichprobe trifft den wahren Wert selten genau. Das Konfidenzintervall macht diese Unsicherheit sichtbar, indem es um die Schätzung einen Spielraum legt.

### Mittelwert bei bekannter Streuung
**x̄ ± z · σ / √n**

Dabei ist σ die bekannte Standardabweichung der Grundgesamtheit und z hängt vom Niveau ab. Bei x̄ = 50, σ = 10 und n = 100 ergibt sich zum Niveau 95 % ein Radius von 1,96, das Intervall reicht von 48,04 bis 51,96. Für x̄ = 100, σ = 15, n = 36 und 90 % lautet es 95,89 bis 104,11. Auch negative Werte sind erlaubt: Mittelwert -3, σ = 2, n = 4 und 99 % führen zu -5,58 bis -0,42.

### Anteile: Wald oder Wilson
Die Wald-Formel p̂ ± z · √(p̂(1 − p̂)/n) ist der Klassiker aus dem Unterricht. Bei 540 Treffern unter 1000 Versuchen und 95 % liegt der Anteil zwischen 0,51 und 0,57.

Schwach wird sie an den Rändern. Bei 0 Treffern in 10 Versuchen liefert Wald das Intervall von 0,00 bis 0,00, als gäbe es keinerlei Unsicherheit. Wilson gibt dagegen 0,00 bis 0,28 an, was der kleinen Stichprobe gerecht wird. Bei 50 von 100 reicht Wilson von 0,40 bis 0,60.

### Richtig deuten
Ein Niveau von 95 % beschreibt das Verfahren: Würde man sehr oft neu ziehen und jedes Mal ein Intervall bilden, enthielten etwa so viele davon den wahren Wert. Es heißt nicht, dass dieser mit 95 % Wahrscheinlichkeit gerade in Ihrem berechneten Bereich liegt.

### Voraussetzungen
- Die Stichprobe muss zufällig und die Beobachtungen müssen unabhängig sein.
- Beim Mittelwert sollte die Verteilung normal oder n groß genug sein.
- Ist σ unbekannt und nur aus den Daten geschätzt, gehört bei kleinen Stichproben die t-Verteilung her, die dieser Rechner nicht anbietet.
- Verzerrte Auswahl, etwa nur Freiwillige, behebt auch ein großes n nicht.

Wer den Radius halbieren will, braucht rund viermal so viele Beobachtungen.
