---
tema: calc-tae-desde-tin-de
titulo: Vom Sollzins zum effektiven Jahreszins
h1: Effektiver Jahreszins Rechner: Darlehenskosten im Vergleich
titulo_seo: Effektiver Jahreszins Rechner: Sollzins und Kosten
descripcion: Berechne den effektiven Jahreszins eines Darlehens aus Betrag, Laufzeit, Sollzins, Zahlungsweise und einmaligen Kosten und vergleiche Angebote fair.
entradilla: Der Sollzins allein verrät nicht, was ein Darlehen kostet. Hier siehst du, wie Zahlungsweise und einmalige Kosten den effektiven Jahreszins verändern.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Zwei Angebote mit gleichem Sollzins können unterschiedlich teuer sein. Der effektive Jahreszins fasst Zinsen, Zahlungsrhythmus und einmalige Kosten in einer einzigen Prozentzahl zusammen, damit du Angebote auf einer Basis vergleichen kannst.

### Was du eingibst

- Den **Darlehensbetrag** in Euro.
- Die **Laufzeit** in Jahren.
- Den **Sollzins** in Prozent.
- Die **einmaligen Kosten**, etwa eine Bearbeitungsgebühr.
- Die **Zahlungen pro Jahr**: jährlich, halbjährlich, vierteljährlich oder monatlich.

### So wird gerechnet

Zuerst bestimmt der Rechner die gleichbleibende Rate nach der Annuitätenformel **K·i/(1 − (1+i)^−n)**. Dabei ist i der Sollzins geteilt durch die Zahlungen pro Jahr und n die Zahl aller Raten. Danach sucht er den Jahreszins X, bei dem der ausgezahlte Betrag dem Barwert aller Rückzahlungen samt einmaligen Kosten entspricht. Diese Gleichheit beschreibt die Preisangabenverordnung in ihrer Anlage zur Berechnung des effektiven Jahreszinses.

Fallen keine einmaligen Kosten an, gilt direkt X = (1+i)^p − 1 mit p Zahlungen pro Jahr. Mit Kosten gibt es keine geschlossene Lösung; der Rechner nähert sich dem Ergebnis in 200 Schritten per Bisektion an.

### Durchgerechnete Fälle

**Monatlich, ohne Kosten:** 1.000 € über 1 Jahr bei 12 % Sollzins ergeben eine Rate von 88,85 €. Der effektive Jahreszins liegt bei **12,68 %**, weil die Zinsen monatlich anfallen.

**Vierteljährlich:** 3.000 € über 3 Jahre bei 8 % ergeben 283,68 € pro Rate und **8,24 %** effektiv.

**Mit Gebühr:** 10.000 € über 5 Jahre bei 6 % Sollzins und 300 € Kosten bringen eine Rate von 193,33 € und **7,52 %**.

**Nur Gebühr, kein Zins:** 1.000 € über 1 Jahr mit 50 € Kosten und 0 % Sollzins kommen auf **10,01 %**. Das zeigt, wie stark einmalige Kosten bei kurzer Laufzeit wirken.

### Grenzen des Rechners

- Er setzt gleich hohe Raten in regelmäßigen Abständen voraus.
- Sondertilgungen, wechselnde Zinssätze und Restschuldversicherungen sind nicht abgebildet, es sei denn, du trägst sie als einmalige Kosten ein.
- Maßgeblich bleibt der effektive Jahreszins, den dir die Bank im Vertrag ausweist.
