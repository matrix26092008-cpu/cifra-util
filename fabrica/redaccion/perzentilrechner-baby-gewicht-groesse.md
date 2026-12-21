---
tema: calc-percentil-bebe-de
titulo: Perzentil und z-Wert von Gewicht und Größe richtig lesen
h1: Perzentilrechner Baby: Gewicht und Größe nach WHO-Standards
titulo_seo: Perzentilrechner Baby: Gewicht und Größe nach WHO-Daten
descripcion: Geben Sie Geschlecht, Alter in Monaten, Gewicht und Größe ein und erhalten Sie Perzentil und z-Wert nach den WHO-Wachstumsstandards, von 0 bis 5 Jahren.
entradilla: Tragen Sie Geschlecht, Alter in Monaten, Gewicht und Größe Ihres Kindes ein: Der Rechner ordnet beide Werte in die WHO-Tabellen ein. Er hilft beim Verstehen der Zahlen, er bewertet Ihr Kind nicht.
periodo_datos: 2006
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

## Was Perzentil und z-Wert aussagen

Ein Perzentil zeigt, wo ein Messwert innerhalb einer Vergleichsgruppe liegt, nämlich unter Kindern gleichen Geschlechts und gleichen Alters. Beim Wert 50 liegt Ihr Kind genau in der Mitte. Der z-Wert beschreibt dieselbe Position anders: Er gibt an, um wie viele Standardabweichungen der Messwert vom Median abweicht. Null ist der Median, negative Werte liegen darunter, positive darüber.

Keine der beiden Zahlen ist eine Diagnose. Sie beschreiben einen Punkt auf einer Kurve, nicht dessen Ursache. Für die Deutung ist Ihre Kinderärztin oder Ihr Kinderarzt zuständig, die oder der Ihr Kind und seine Vorgeschichte kennt.

### So wird gerechnet

Der Rechner nutzt die LMS-Methode der WHO-Wachstumsstandards. Für jedes Geschlecht und jeden Lebensmonat von 0 bis 60 liefern die offiziellen Tabellen drei Parameter: L (die Schiefe der Verteilung), M (den Median) und S (die Streuung). Bei der Größe ist L gleich 1, und der z-Wert vereinfacht sich zu (y − M) / (M·S). Beim Gewicht gilt, solange L nicht 0 ist, z = ((y/M)^L − 1) / (L·S).

Sehr extreme Gewichte werden zusätzlich korrigiert: Oberhalb von 3 oder unterhalb von −3 wird der Wert mithilfe der Kurven SD3 und SD2 (beziehungsweise ihrer negativen Gegenstücke) neu bestimmt. Das Perzentil ergibt sich dann als 100·Φ(z), wobei Φ die Standardnormalverteilung ist.

### Ein durchgerechnetes Beispiel

Ein Mädchen mit 23 Monaten wiegt 11 kg und ist 85 cm groß. Der Rechner liefert für das Gewicht einen z-Wert von -0,2 und ein Perzentil von 42,24. Für die Größe ergeben sich ein z-Wert von -0,16 und ein Perzentil von 43,49. Beide Werte liegen nahe an der Mitte der Vergleichsgruppe.

Zum Kontrast: Ein Junge mit 3 Monaten, 4 kg und 55 cm kommt beim Gewicht auf einen z-Wert von -3,75 und bei der Größe auf -3,14. Solche Zahlen gehören in die ärztliche Sprechstunde, nicht in eine Selbstdiagnose.

### Grenzen des Rechners

- Er deckt nur die Zeit von der Geburt bis zum fünften Geburtstag ab, das Alter wird in vollen Monaten angegeben.
- Er zeigt eine Momentaufnahme. Wachstum beurteilt man anhand mehrerer Messungen im Verlauf.
- Frühgeburt, Krankheiten oder andere Besonderheiten werden nicht berücksichtigt.
- Die WHO-Standards beschreiben Wachstum unter günstigen Bedingungen; sie sind ein Maßstab, kein Ziel.
- Ein Tippfehler beim Monat oder beim Messwert verschiebt das Ergebnis, prüfen Sie Ihre Eingaben daher sorgfältig.

Bringen Sie die Ergebnisse zur nächsten Vorsorgeuntersuchung mit und besprechen Sie sie dort.
