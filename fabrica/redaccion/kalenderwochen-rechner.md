---
tema: calc-semana-del-anio-de
titulo: Kalenderwoche nach ISO 8601: so wird sie bestimmt
h1: Kalenderwochen-Rechner: ISO-Woche für jedes Datum
titulo_seo: Kalenderwochen-Rechner: ISO-Woche zu jedem Datum finden
descripcion: Finden Sie die Kalenderwoche nach ISO 8601 für ein beliebiges Datum oder Anfang und Ende einer Woche, samt ISO-Jahr und Wochentag der Eingabe.
entradilla: Datum eingeben, Kalenderwoche ablesen. Oder umgekehrt: Jahr und Woche eingeben und den Montag und den Sonntag dieser Woche erhalten.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Der 1. Januar kann in der Kalenderwoche 1 liegen, aber auch noch zur letzten Woche des Vorjahres gehören. Und ein Tag Ende Dezember gehört manchmal schon zur ersten Woche des nächsten Jahres. Wer das nicht im Kopf nachrechnen möchte, gibt hier einfach das Datum ein.

### Zwei Betriebsarten

- **Datum zu Woche**: Sie geben ein Datum ein und erhalten die Kalenderwoche, das zugehörige ISO-Jahr, den Wochentag (1 für Montag bis 7 für Sonntag) und die Zahl der Wochen dieses Jahres.
- **Woche zu Datum**: Sie geben Jahr und Wochennummer ein und erhalten Anfang und Ende der Woche, also Montag und Sonntag.

### Die Regel dahinter

Die Zählung folgt ISO 8601. Eine Kalenderwoche beginnt am Montag, und die erste Woche eines Jahres ist diejenige, die den ersten Donnerstag enthält. Das NIST gibt die Definition in seiner Veröffentlichung FIPS 4-1 von 1991 so wieder, dass dies im Gregorianischen Kalender gleichbedeutend damit ist, dass die Woche den 4. Januar enthält.

Der Rechner geht so vor:

1. Er verschiebt das Datum auf den Donnerstag derselben Woche (Datum plus 4 minus Wochentag Tage).
2. Das Jahr dieses Donnerstags ist das ISO-Jahr.
3. Die Woche ergibt sich aus dem Tag des Jahres des Donnerstags: abgerundet (Tag minus 1) geteilt durch 7, plus 1.

### Beispiele, bei denen das Jahr täuscht

- **Mitte Dezember 2026** (ein Mittwoch, Tag 3 der Woche) liegt in Woche 51. Das ISO-Jahr 2026 hat 53 Wochen.
- **1.1.2021**, ein Freitag, gehört noch zu Woche 53 des Jahres 2020.
- **Der Montag am Ende des Dezembers 2024** zählt bereits zu Woche 1 des Jahres 2025, das 52 Wochen hat.
- **1.1.2026** ist ein Donnerstag und damit schon der Donnerstag der Woche 1 im ISO-Jahr 2026.
- **3.1.2027**, ein Sonntag, schließt als Tag 7 die Woche 53 des Jahres 2026 ab.
- **Der Schalttag 2024** fällt in Woche 9. Der Sonntag davor, noch im Dezember 2024, schließt dagegen Woche 52 des Jahres 2024 ab.

### Grenzen

Der Rechner bildet nur die ISO-Zählung ab. Andere Zählweisen, bei denen die Woche am Sonntag beginnt oder die erste Woche anders festgelegt ist, führen zu abweichenden Nummern. Bei Fristen, Verträgen oder Lieferterminen sollten Sie vorher klären, welche Zählung gemeint ist.
