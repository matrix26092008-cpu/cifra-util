---
tema: calc-error-absoluto-relativo-de
titulo: Wie groß ist die Abweichung wirklich?
h1: Absoluten und relativen Fehler berechnen
titulo_seo: Absoluter und relativer Fehler: Rechner für Messwerte
descripcion: Absolute, relative und prozentuale Abweichung bestimmen: mit Referenzwert oder mit Messunsicherheit, inklusive Intervall und gerechnetem Beispiel dazu.
entradilla: Zwei Millimeter daneben können viel oder wenig sein. Erst der Vergleich mit der Bezugsgröße zeigt, wie gut eine Messung ist.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Im Physikpraktikum reicht es selten, nur einen Zahlenwert zu notieren. Gefragt ist auch, wie weit er vom Bezug entfernt liegen kann. Dafür gibt es drei eng verwandte Größen.

### Die drei Formeln

- **Absolute Abweichung:** Betrag der Differenz aus Messwert und Referenzwert, in derselben Einheit wie die Messung.
- **Relative Abweichung:** absolute Abweichung geteilt durch den Betrag der Bezugsgröße, ohne Einheit.
- **Prozentuale Abweichung:** die relative Abweichung mal hundert.

Der Betrag sorgt dafür, dass negative Bezugswerte kein Minuszeichen ins Ergebnis bringen.

### Beispiel mit negativem Referenzwert

Der wahre Wert sei −5, abgelesen wurden −4,5. Die Differenz mit Vorzeichen beträgt +0,50, die absolute Abweichung 0,50. Geteilt durch den Betrag 5 ergibt sich eine relative Abweichung von 0,10, also **10 %**. Der Rechner meldet zusätzlich, dass der Messwert über dem Referenzwert liegt: −4,5 ist größer als −5, auch wenn sein Betrag kleiner ist.

### Wenn nur die Unsicherheit bekannt ist

Oft kennen Sie keinen wahren Wert, sondern nur die Ablesegenauigkeit Ihres Geräts. Wählen Sie dann den zweiten Modus. Bei einem Messwert von 25 mit einer Unsicherheit von ±0,5 wird durch den Messwert selbst geteilt: 0,5 durch 25 sind 0,02 oder 2 %. Das mögliche Intervall reicht von 24,50 bis 25,50.

### Was das Ergebnis nicht leistet

Ist die Bezugsgröße null, lässt sich nicht teilen, und eine relative Angabe ist nicht definiert. In diesem Fall bleibt nur die absolute Abweichung, die Sie von Hand bilden können. Mittelwert und Standardabweichung einer Messreihe berechnet das Werkzeug nicht; es vergleicht immer genau ein Wertepaar. Auch die Fortpflanzung von Unsicherheiten durch mehrere Rechenschritte ist nicht enthalten.

Beachten Sie zudem die Rundung: Liegen Näherung und Original sehr dicht beieinander, kann in der Anzeige 0,00 stehen, obwohl ein kleiner Unterschied besteht. Für das Protokoll sollten Sie dann eine feinere Einheit wählen oder mit mehr Nachkommastellen nachrechnen. Ein systematischer Fehler des Messgeräts wird durch keine dieser Zahlen sichtbar, solange der Referenzwert selbst ungeprüft bleibt.
