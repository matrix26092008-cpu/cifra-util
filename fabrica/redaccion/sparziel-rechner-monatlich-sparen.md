---
tema: calc-ahorro-objetivo-de
titulo: Sparziel erreichen: Wie viel müssen Sie jeden Monat zurücklegen?
h1: Sparziel-Rechner: Monatliche Sparrate bis zum Zielbetrag
titulo_seo: Sparziel-Rechner: Monatlich sparen bis zum Zielbetrag
descripcion: Berechnen Sie die monatliche Sparrate, mit der Sie in einer festen Zahl von Jahren Ihr Sparziel erreichen, mit Startkapital und angenommener Jahresrendite.
entradilla: Zielbetrag, Laufzeit, Startkapital und erwartete Rendite eingeben, und der Rechner nennt die Rate, die Sie am Monatsende zurücklegen müssen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Ob Anzahlung, Auto oder Weltreise: Wer ein Ziel mit Termin hat, will wissen, wie viel er jeden Monat beiseitelegen muss. Dieser Rechner liefert die **Sparrate** in Euro für eine Laufzeit in ganzen Jahren.

### Die Eingaben

1. **Zielbetrag** in Euro.
2. **Startkapital**, das schon vorhanden ist (kann null sein).
3. **Laufzeit** in Jahren.
4. **Angenommene Jahresrendite** in Prozent (auch 0 ist erlaubt).

Die Einzahlung erfolgt jeweils am Ende des Monats.

### Die Formel

Die Grundlage ist die Zinseszinsformel, wie sie die Deutsche Bundesbank im Schülerbuch „Geld verstehen“ (Auflage 2023) in Abschnitt 4.2 mit KV = KA × (1 + p/100)^n beschreibt. Die Monatsrate und das Ergebnis leitet diese Seite selbst daraus her; die Zahlen stammen nicht aus der Bundesbank.

Mit i = Jahresrendite / 12 und n = 12 · Jahre gilt:

**Rate = (Ziel − Start · (1 + i)^n) · i / ((1 + i)^n − 1)**

Ist die Rendite null, bleibt (Ziel − Start) / n. Erreicht das Startkapital schon mit seinen Zinsen das Ziel, ist die Rate 0.

### Rechenbeispiele

- **Ohne Zinsen**: 12.000 € in 5 Jahren verlangen 200 € im Monat. Mit 2.000 € Startkapital sinkt die Rate auf 166,67 €.
- **Mit 3 % Rendite**: Für 10.000 € in 10 Jahren genügen 71,56 € pro Monat.
- **Mit 4 % Rendite**: 30.000 € in 8 Jahren bei 5.000 € Startkapital kosten 204,73 € im Monat.
- **Langer Atem**: 100.000 € in 20 Jahren bei 5 % Rendite erfordern 243,29 € monatlich.
- **Schon erreicht**: Liegen bereits 20.000 € auf dem Konto und das Ziel sind 10.000 €, lautet das Ergebnis 0 €.

Im ersten Fall werden insgesamt 12.000 € eingezahlt, Zinsen entstehen keine.

### Wie Sie das Ergebnis einordnen

Die Rendite ist eine Annahme, keine Zusage. Probieren Sie mehrere Werte, darunter 0, und sehen Sie, wie stark die Rate schwankt. Eine längere Laufzeit senkt die Rate, schiebt aber auch das Ziel hinaus.

### Grenzen

- Steuern, Gebühren und Inflation sind nicht eingerechnet.
- Die Rendite bleibt über die ganze Zeit gleich, die Rate ebenfalls.
- Echte Sparprodukte können Zinsen anders gutschreiben, sodass der Endstand leicht abweicht.
