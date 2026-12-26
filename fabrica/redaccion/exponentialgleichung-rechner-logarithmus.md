---
tema: calc-ecuacion-exponencial-de
titulo: Wenn die Unbekannte im Exponenten steht
h1: Exponentialgleichung lösen mit Logarithmus: a·b^(kx) + c = d
titulo_seo: Exponentialgleichung lösen: Rechner mit Logarithmus
descripcion: Lösen Sie a·b^(kx) + c = d online: Potenz freistellen, logarithmieren und x ablesen. Der Rechner zeigt auch, wann es keine reelle Lösung geben kann.
entradilla: Sie geben Vorfaktor, Basis und die beiden Konstanten ein. Heraus kommt der Exponent x, sofern die Gleichung überhaupt eine reelle Lösung besitzt.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

In der zehnten Klasse tauchen Gleichungen auf, die sich durch bloßes Umstellen nicht knacken lassen, weil das x oben an der Basis hängt. Der Logarithmus holt es herunter. Dafür gilt die Regel log_b(u^z) = z · log_b(u): Aus der Hochzahl wird ein gewöhnlicher Faktor.

### Erst freistellen, dann logarithmieren

Ausgangspunkt ist a · b^(kx) + c = d. Ziehen Sie c ab und teilen Sie durch a. Links bleibt nur die Potenz, rechts steht eine Zahl q = (d − c) : a. Ist q positiv, folgt

**x = ln q : (k · ln b)**

Als Basis wählen Sie eine eigene positive Zahl oder die Eulersche Zahl e, ungefähr 2,72. Bei e fällt ln b weg, weil er genau 1 ergibt.

### Durchgerechnet

Gesucht ist x in 3 · 2^x + 1 = 25. Ziehen Sie die 1 ab und teilen Sie den Rest durch 3, dann steht rechts eine 8. Da 8 die dritte Potenz von 2 ist, lautet das Ergebnis **x = 3**. Hier hätten Sie den Logarithmus gar nicht gebraucht, und gerade deshalb eignet sich das Beispiel als Kontrolle.

Anders bei 2^x = 10: Zwischen der dritten und der vierten Potenz liegt kein glatter Exponent. Der Rechner liefert x = 3,32. Mit der Basis e und derselben rechten Seite ergibt sich x = 2,30.

### Sonderfälle, die oft Punkte kosten

- **q ist null.** Stimmen c und d überein, etwa in 4 · 3^x + 7 = 7, müsste eine Potenz verschwinden. Das tut sie nie.
- **q ist negativ.** Bei 2 · 5^x + 10 = 4 bleibt rechts −3. Eine positive Basis erzeugt keinen negativen Wert.
- **Negative Vorzeichen.** Ein negatives a oder k ist erlaubt. In −2 · 3^(−x) + 20 = 2 wird q zu 9, und x ist −2.
- **Lösung null.** Aus 6 · 4^(3x) = 6 folgt q = 1, damit x = 0.

### Wo der Rechner aufhört

Verarbeitet wird genau eine Potenz mit linearem Exponenten. Steht x in zwei verschiedenen Basen oder führt die Aufgabe nach einer Substitution auf eine quadratische Gleichung, müssen Sie selbst umformen. Die Anzeige ist gerundet. Verlangt Ihre Lehrkraft den exakten Wert, schreiben Sie den Bruch aus den beiden Logarithmen hin und lassen ihn stehen.
