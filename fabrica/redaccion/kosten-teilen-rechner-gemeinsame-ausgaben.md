---
tema: calc-reparto-gastos-compartidos-de
titulo: Gemeinsame Ausgaben fair teilen und Überweisungen ermitteln
h1: Kosten-teilen-Rechner für gemeinsame Ausgaben (2 bis 8 Personen)
titulo_seo: Kosten teilen Rechner: gemeinsame Ausgaben aufteilen
descripcion: Tragen Sie ein, wer wie viel bezahlt hat, und erfahren Sie den Anteil pro Person, den Saldo jedes Einzelnen und die Überweisungen für den Ausgleich.
entradilla: Urlaub, Wohngemeinschaft oder Geschenk für alle: Sie geben die Zahlungen ein, der Rechner nennt Anteil, Saldo und die nötigen Überweisungen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Einer legt die Mietwagenrechnung aus, die Zweite kauft im Supermarkt ein, der Dritte zahlt nichts. Am Ende soll niemand drauflegen. Dieser Rechner nimmt an, dass alle **gleich viel** tragen, und zeigt, wer wem wie viel überweisen muss.

### Was Sie angeben

Die **Zahl der Personen** zwischen 2 und 8 und für jede Person den Betrag in Euro, den sie ausgelegt hat. Wer nichts bezahlt hat, bekommt eine 0.

### So wird gerechnet

1. **Summe**: alle Zahlungen zusammen.
2. **Anteil**: die Summe geteilt durch die Zahl der Personen.
3. **Saldo**: was jemand bezahlt hat, minus seinen Anteil. Ein positiver Saldo bedeutet, dass die Person Geld zurückbekommt, ein negativer, dass sie noch zahlen muss.
4. **Ausgleich**: Wer im Minus ist, überweist an jemanden im Plus. Der Rechner beginnt mit dem größten Schuldner und dem größten Gläubiger und fährt fort, bis alle Salden auf null stehen.

Der Gedanke der gleichen Anteile findet sich auch im Gesetz: § 742 BGB sagt, dass im Zweifel gleiche Anteile anzunehmen sind, und § 748 BGB verpflichtet Teilhaber, Lasten und Kosten nach dem Verhältnis ihres Anteils zu tragen. Der Rechner liefert die Arithmetik, keine Rechtsauskunft.

### Durchgerechnet: drei Personen

Es zahlen 90 €, 30 € und 0 €. Die Summe beträgt 120 €, jeder Anteil also 40 €. Die Salden sind +50 €, −10 € und −40 €. Zwei Überweisungen genügen, insgesamt wechseln 50 € den Besitzer.

### Weitere Konstellationen

- **Einer zahlt alles**: Bei drei Personen und 100 € Gesamtkosten liegt der Anteil bei 33,33 €. Es braucht 2 Überweisungen mit zusammen 66,67 €.
- **Vier Personen**: Bei Zahlungen von 60 €, 40 €, 20 € und 0 € beträgt der Anteil 30 €. Zwei Überweisungen über 40 € gleichen alles aus, der höchste Saldo liegt bei 30 €.
- **Fünf Personen**: Mit 12,50 € und 7,50 € als einzigen Zahlungen sind es 20 € insgesamt und 4 € pro Kopf. Dann sind vier Überweisungen mit zusammen 12 € nötig, der größte Saldo beträgt 8,50 €.
- **Schon ausgeglichen**: Zahlen zwei Personen je 50 €, ist keine Überweisung nötig.

### Grenzen

- Es wird immer zu gleichen Teilen geteilt. Ungleiche Anteile, etwa weil jemand weniger mitgegessen hat, bildet der Rechner nicht ab.
- Beträge werden auf Cent dargestellt. Bei Summen, die sich nicht glatt teilen lassen, bleibt ein Rundungsrest, den Sie unter sich verteilen müssen.
- Er verwaltet keine Zahlungen und ersetzt keine Absprache unter den Beteiligten.
