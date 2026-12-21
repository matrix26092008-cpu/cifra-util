---
tema: calc-diferencia-horaria-de
titulo: Uhrzeit in anderen Zeitzonen sicher umrechnen
h1: Zeitunterschied-Rechner für Zeitzonen und Städte
titulo_seo: Zeitunterschied-Rechner für Zeitzonen und Städte weltweit
descripcion: Berechnen Sie die Uhrzeit in einer anderen Stadt und den Zeitunterschied zu Ihrer, mit Sommerzeit, Datumswechsel und IANA-Zeitzonendatenbank.
entradilla: Wählen Sie Startort, Zielort, Datum und Uhrzeit. Sie erfahren die Ortszeit am Ziel, den Unterschied in Stunden und ob das Datum wechselt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Ein Videocall mit dem Büro in Tokio, ein Anruf bei Verwandten in Indien, ein Flug über Nacht: Dafür reicht die Faustregel „sechs Stunden zurück“ nicht, weil sich der Abstand im Jahresverlauf ändert. Der Rechner nimmt ein bestimmtes Datum und eine bestimmte Uhrzeit und sagt Ihnen, wie spät es am Zielort ist.

### Was Sie angeben

Sie geben **Startort**, **Zielort**, **Datum** und **Uhrzeit** am Startort ein. Das Ergebnis zeigt die Ortszeit am Ziel, den Zeitunterschied in Stunden, den relativen Tag (gleicher Tag, Vortag oder Folgetag) und einen Hinweis, wenn die Uhrzeit doppelt oder gar nicht vorkommt.

### Die Rechenregel

Jede Zone hat zu einem Zeitpunkt einen Versatz zu UTC, den die IANA-Datenbank liefert. Zielzeit = Ausgangszeit − Versatz Ausgangsort + Versatz Zielort. Der Zeitunterschied ist der Versatz am Zielort minus der Versatz am Ausgangsort. Weil die Versätze in Minuten geführt werden, funktionieren auch halbe und Viertelstunden.

In Deutschland gilt laut PTB die Mitteleuropäische Zeit (UTC + 1h), im Sommer die Mitteleuropäische Sommerzeit (UTC + 2h); die Sommerzeit läuft seit 2002 zwischen dem letzten Sonntag im März und dem letzten Sonntag im Oktober. Die Versätze anderer Zonen stammen aus IANA.

### Beispiele

- **Berlin nach Tokio im Juli, 12:00**: Versatz 120 und 540 Minuten, also 7 Stunden Unterschied. In Tokio ist es dann neunzehn Uhr.
- **Berlin nach New York im Januar, 12:00**: −6 Stunden, dort 06:00.
- **Berlin nach Kolkata im Januar**: 4,5 Stunden, das sind 270 Minuten. Um 12:00 ist es dort halb fünf nachmittags.
- **Berlin nach Auckland, acht Uhr abends im Dezember**: 12 Stunden Unterschied, 08:00 am Folgetag.
- **Berlin nach London, letzter Sonntag im März, halb zwei nachts**: −1 Stunde, es ist halb eins.

### Wenn eine Stunde doppelt vorkommt

Am letzten Sonntag im Oktober wird die Uhr zurückgestellt, und die Zeit zwischen 02:00 und 03:00 gibt es zweimal. Fragen Sie für halb drei nach New York, zeigt der Rechner −6 Stunden und den Vortag als Zieltag, markiert das Ergebnis aber als mehrdeutig.

### Grenzen

- Die Ergebnisse folgen den Regeln der IANA-Datenbank; wenn ein Land seine Regeln ändert, prüfen Sie nach.
- Eine beim Vorstellen der Uhr übersprungene Uhrzeit hat kein exaktes Gegenstück.
- Für Tickets, Fristen oder Sendezeiten bestätigen Sie die Zeit beim Veranstalter.
