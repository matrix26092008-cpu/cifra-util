---
tema: calc-ph-de
titulo: Sauer oder basisch: die Konzentration als Logarithmus
h1: pH-Wert berechnen aus der Oxoniumionen-Konzentration
titulo_seo: pH-Wert berechnen, mit pOH und Oxoniumionen-Konzentration
descripcion: pH und pOH aus der Oxoniumionen-Konzentration berechnen oder umgekehrt. Mit Beispielen, einstellbarem pKw und Hinweisen zu schwachen Säuren und Basen.
entradilla: Geben Sie entweder die Konzentration in Mol pro Liter oder den pH-Wert ein und lesen Sie die übrigen Größen ab.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Zitronensaft, Seifenlauge und reines Wasser unterscheiden sich darin, wie viele Oxoniumionen sie enthalten. Der pH-Wert macht aus diesen sehr unterschiedlichen Mengen handliche Zahlen.

### Definition und Umkehrung
**pH = −log10[H3O+]**, umgekehrt **[H3O+] = 10^(−pH)** mol/L. Den pOH erhalten Sie als pKw − pH.

Weil logarithmisch gezählt wird, bedeutet eine Einheit weniger die zehnfache Konzentration.

### Gerechnete Fälle

Eine Lösung mit einem Tausendstel Mol pro Liter hat pH 3,00 und pOH 11,00. Bei 2 mal 10 hoch −5 mol/L ergibt sich 4,70 und 9,30, bei 0,5 mol/L sind es 0,30 und 13,70.

Rückwärts gehören zu pH 2 genau 0,01 mol/L und zu pH 0 die Konzentration 1,00 mol/L mit pOH 14,00.

Auch außerhalb der gewohnten Skala rechnet das Werkzeug: pH -1 steht für 10,00 mol/L, der pOH beträgt dann 15,00.

### Die Rolle von pKw
Das Ionenprodukt des Wassers ändert sich mit der Temperatur. Deshalb lässt sich pKw anpassen. Mit 0,25 mol/L und pKw = 13,99 lautet das Resultat pH 0,60 und pOH 13,39.

### Säuren und Basen richtig einsetzen
Bei vollständiger Protolyse, also starken einprotonigen Säuren, entspricht die Oxoniumkonzentration der eingesetzten Säurekonzentration. Für eine starke Base berechnen Sie zuerst den pOH aus der Hydroxidkonzentration und ziehen ihn von pKw ab.

Schwache Säuren geben nur einen Teil ihrer Protonen ab. Dort führt der Weg über die Säurekonstante, die der Rechner nicht kennt.

In sehr konzentrierten Lösungen wirken die Ionen aufeinander, und die Messung weicht vom Rechenwert ab. Bei extrem verdünnten Säuren wiederum darf man den Beitrag des Wassers nicht mehr weglassen, sonst käme scheinbar eine basische Lösung heraus.

### Schnelle Plausibilitätsprobe
Addieren Sie pH und pOH: Bei der Voreinstellung muss 14 herauskommen. Verdünnen Sie eine starke Säure auf das Zehnfache, sollte der pH um eine Einheit steigen. Liefert Ihre Rechnung für eine Säure dagegen einen sinkenden pH beim Verdünnen, steckt vermutlich ein Vorzeichenfehler im Exponenten. Notieren Sie beim Abschreiben auch die Einheit mol/L, denn Angaben in Millimol pro Liter müssen Sie vor der Eingabe durch tausend teilen.
