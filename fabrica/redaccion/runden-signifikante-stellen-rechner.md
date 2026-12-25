---
tema: calc-redondeo-de
titulo: Messwerte sinnvoll runden und den Fehler im Blick behalten
h1: Signifikante Stellen und Nachkommastellen runden
titulo_seo: Signifikante Stellen Rechner: Runden mit Fehlerangabe
descripcion: Runden Sie Zahlen auf signifikante Stellen oder Nachkommastellen und erhalten Sie absoluten und relativen Fehler samt Beispielen zu führenden und End-Nullen.
entradilla: Wie viele Ziffern eines Ergebnisses darf man ernst nehmen? Für Protokolle in Physik ist das eine zentrale Frage.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
Der Rechner bietet zwei Zählweisen. Bei **Nachkommastellen** zählen die Positionen hinter dem Komma. Bei **signifikanten Stellen** beginnt die Zählung mit der ersten Ziffer, die nicht null ist. Gerundet wird kaufmännisch: Ab einer 5 an der wegfallenden Stelle wächst der Betrag.

### Ein großer Wert

Zwölftausenddreihundertfünfundvierzig auf 2 signifikante Stellen ergibt 12.000; in Zehnerpotenzschreibweise steht dabei der Exponent 4. Abgeschnitten wurden 345. Relativ sind das etwa 0,03. Bei dieser Rundungsstufe könnte die Abweichung höchstens 500 betragen.

### Die Rolle der Nullen

Führende Nullen halten nur den Platz. Eine Zahl im Tausendstelbereich behält auf 3 Stellen drei aussagekräftige Ziffern, verbunden mit dem Exponenten −3. Eine Anzeige mit zwei Dezimalen würde dort 0,00 zeigen und alles verschlucken.

Nullen am Ende sagen dagegen etwas aus. Knapp unter zehn wird mit 3 Stellen zu 10,0. Die Eingabe 5,0300 erscheint mit 4 Stellen als 5,030; der Wert 5,03 bleibt dabei unverändert.

### Vorzeichen und Grenzfälle

Minus zweieinhalb wird ohne Nachkommastellen zu −3, der absolute Fehler ist 0,5. Die Null bleibt null. Ein relativer Fehler lässt sich für sie nicht angeben, weil man durch null teilen müsste.

### Hinweise für das Protokoll

- Rechnen Sie mit allen Stellen weiter und runden Sie erst das Endergebnis.
- Die Zahl der sinnvollen Stellen richtet sich nach Ihren Messgeräten, nicht nach der Anzeige des Taschenrechners.
- Eine grobe Rundung kann viel verbergen: Knapp unter fünfzehnhundert auf 1 Stelle ergibt 1.000, mit einer Abweichung von rund 500.

Messunsicherheiten pflanzt dieses Werkzeug nicht fort. Es rundet genau die Zahl, die Sie eintippen, und beschreibt den dadurch entstandenen Unterschied. Welche Darstellung Ihre Lehrkraft verlangt, etwa die Schreibweise mit Zehnerpotenz, sollten Sie vorher klären.

### Nachkommastellen im Vergleich

Wer die Kreiszahl auf 2 Nachkommastellen kürzt, erhält 3,14 und liegt damit etwas unter dem Ausgangswert. Bei 2,68 als Ergebnis eines Werts, der genau auf halbem Weg zwischen zwei Hundertsteln liegt, wurde dagegen aufgerundet. An solchen Halbschritten unterscheiden sich Programme manchmal, weil Dezimalzahlen intern nicht immer exakt gespeichert werden.
