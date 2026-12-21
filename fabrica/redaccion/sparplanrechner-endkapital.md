---
tema: calc-valor-futuro-aportaciones-de
titulo: Sparplan: Endkapital mit regelmäßigen Einzahlungen und Zinseszins
h1: Sparplanrechner: Endkapital bei regelmäßigen Einzahlungen
titulo_seo: Sparplanrechner: Endkapital mit Zinseszins berechnen
descripcion: Berechnen Sie das Endkapital Ihres Sparplans mit Startkapital, regelmäßigen Einzahlungen, Zinseszins und Einzahlung am Anfang oder Ende des Zeitraums.
entradilla: Startkapital, Rate, Rhythmus, Laufzeit und Zinssatz eingeben und sehen, wie hoch das Endkapital ist, was Sie eingezahlt haben und was die Zinsen beitragen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Ein Sparplan besteht aus einem kleinen Kern und zwei Stellschrauben: Wie oft zahlen Sie ein, und wie lange lassen Sie das Geld arbeiten? Dieser Rechner kombiniert ein Startkapital mit **regelmäßigen Raten** und verzinst alles nach dem Prinzip des Zinseszinses.

### Was Sie festlegen

- **Startkapital** (kann null sein) und **Rate** pro Zeitraum.
- **Rhythmus**: jährlich, halbjährlich, vierteljährlich oder monatlich. Verzinst wird im selben Rhythmus.
- **Laufzeit** in Jahren und **Zinssatz** pro Jahr in Prozent.
- **Zeitpunkt**: Einzahlung am Ende oder am Anfang jedes Zeitraums.

### Die Formel

Sei m die Zahl der Zahlungen pro Jahr, i = p / (100 · m) der Zins je Zeitraum und N = m · Jahre. Dann gilt bei Einzahlung am Ende:

**Endkapital = K · (1 + i)^N + R · ((1 + i)^N − 1) / i**

Zahlen Sie am Anfang des Zeitraums ein, wird der Rentenanteil zusätzlich mit (1 + i) multipliziert. Bei i = 0 reduziert sich alles auf K + R · N. Die Grundidee, dass Zinsen mitverzinst werden, beschreibt die Deutsche Bundesbank in „Geld verstehen“ (Auflage 2023) mit KV = KA × (1 + p/100)^n. Als Beispiel nennt das Buch 1.000 € zu 3 % über 5 Jahre, also 1.159,27 €.

### Fünf Fälle zum Vergleichen

1. **Nur Einzahlungen, kein Zins**: 100 € monatlich über 10 Jahre ergeben 12.000 €, davon 0 € Zinsen.
2. **Jährlich 1.200 € bei 5 %** über 10 Jahre: 15.093,47 €. Eingezahlt sind 12.000 €, die Zinsen tragen 3.093,47 € bei.
3. **1.000 € Start plus 100 € monatlich bei 6 %**, 5 Jahre, Einzahlung am Ende: 8.325,85 €, davon 1.325,85 € Zinsen.
4. **Derselbe Plan mit Einzahlung am Anfang**: 8.360,74 € und 1.360,74 € Zinsen. Die früheren Raten arbeiten etwas länger.
5. **5.000 € Start plus 500 € vierteljährlich bei 3,5 %**, 20 Jahre: 67.617,05 €. Eingezahlt sind 45.000 €, Zinsen 22.617,05 €.

Ein sechster Fall: 2.000 € halbjährlich bei 4 % über 8 Jahre, Einzahlung am Anfang, liefert 38.024,14 € bei 32.000 € Einzahlungen und 6.024,14 € Zinsen.

### Grenzen

- Der Zinssatz bleibt über die gesamte Laufzeit gleich. Reale Anlagen schwanken.
- Steuern, Kosten und Inflation sind nicht berücksichtigt.
- Das Ergebnis ist eine Rechnung mit Ihren Annahmen, keine Vorhersage.
