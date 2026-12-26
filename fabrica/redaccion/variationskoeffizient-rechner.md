---
tema: calc-coeficiente-variacion-de
titulo: Streuung vergleichen, auch wenn die Größenordnungen abweichen
h1: Variationskoeffizient berechnen für zwei Datenreihen
titulo_seo: Variationskoeffizient-Rechner: zwei Reihen vergleichen
descripcion: Mittelwert, Standardabweichung und Variationskoeffizient für zwei Datenreihen berechnen, wahlweise mit n oder n − 1, und die relative Streuung vergleichen.
entradilla: Geben Sie zwei Zahlenreihen ein und sehen Sie, welche im Verhältnis zu ihrem Mittelwert stärker schwankt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Eine Standardabweichung von 5 kann viel oder wenig sein. Liegen die Werte um 10, ist das beträchtlich, liegen sie im Tausenderbereich, fällt es kaum auf. Der Variationskoeffizient setzt die Streuung deshalb ins Verhältnis zum Mittelwert:

**VK = Standardabweichung / Mittelwert · 100**

### Zwei Reihen im Vergleich

Reihe A: 2, 4, 4, 4, 5, 5, 7, 9. Reihe B: 48, 49, 50, 51, 52.

Bei A beträgt der Mittelwert 5,00 und die Standardabweichung 2,00, bei B sind es 50,00 und 1,41. Daraus ergeben sich **40,00 %** für A und 2,83 % für B. A streut also relativ weit stärker.

### Grundgesamtheit oder Stichprobe?

Sie wählen, durch was die Summe der quadrierten Abweichungen geteilt wird:

- durch n, wenn Ihre Reihe alle interessierenden Werte enthält;
- durch n − 1, wenn sie nur eine Stichprobe ist.

Im Beispiel steigt der Wert von A dann auf 42,76 %, der von B auf 3,16 %. Bei kurzen Reihen ist der Unterschied deutlich spürbar.

### Gleiche relative Streuung

Die Reihen 10, 20, 30 und 100, 200, 300 liefern beide 40,82 %. Die zweite ist nur eine vergrößerte Kopie der ersten, und genau das blendet die Kennzahl aus.

### Eine Probe mit kleinen Zahlen

Die Reihen 1, 3 und 101, 103 haben dieselbe Standardabweichung von 1,00. Relativ betrachtet liegen sie dennoch weit auseinander: Die erste kommt auf 50,00 %, die zweite nur auf 0,98 %. Daran erkennen Sie, warum der Blick auf die Standardabweichung allein bei unterschiedlichen Niveaus in die Irre führen kann.

### Wann Vorsicht nötig ist

Der Quotient braucht einen Mittelwert, der sinnvoll weit von null entfernt ist. Bei Daten mit positiven und negativen Werten, etwa Gewinnen und Verlusten, kann der Nenner winzig werden und das Ergebnis explodieren. Auch bei Skalen ohne natürlichen Nullpunkt wie Temperaturen in Grad Celsius ist die Zahl nicht aussagekräftig.

Einzelne Ausreißer wirken stark: Die Reihe 0, 0, 0, 12 kommt auf 173,21 %. Schauen Sie sich die Rohdaten an, bevor Sie allein nach dieser Zahl urteilen. Eine konstante Reihe wie 7, 7, 7 ergibt dagegen 0,00 %.
