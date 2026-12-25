---
tema: calc-crecimiento-exponencial-de
titulo: Wenn jeder Schritt mit demselben Faktor rechnet
h1: Exponentielles Wachstum berechnen: Verdopplungs- und Halbwertszeit
titulo_seo: Exponentielles Wachstum berechnen, auch mit Halbwertszeit
descripcion: Zunahme und Abnahme mit festem Prozentsatz berechnen: Endwert, Änderung, Verdopplungszeit oder Halbwertszeit, mit Formel, Beispielen und Modellgrenzen.
entradilla: Anfangswert, Prozentsatz und Anzahl der Zeitschritte genügen, um den Bestand am Ende und das Tempo der Verdopplung oder Halbierung zu sehen.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Lineares Wachstum legt pro Schritt gleich viel dazu. Exponentielles Wachstum nimmt dagegen pro Schritt gleich viel Prozent, und deshalb werden die Zuwächse immer größer.

### Die Funktionsgleichung
**N = N0 · (1 ± r)^t**

Dabei ist N0 der Anfangsbestand, r die Rate als Dezimalzahl und t die Zahl der Schritte. Bei Zunahme steht ein Plus, bei Abnahme ein Minus. Ob ein Schritt eine Stunde oder ein Jahr dauert, ist egal, solange die Rate dazu passt.

Die Verdopplungszeit folgt aus ln 2 / ln(1 + r), die Halbwertszeit aus ln 2 / (−ln(1 − r)).

### Zunahme durchgerechnet
Aus 1000 werden bei 10 % in 3 Schritten 1.331,00. Der Wachstumsfaktor lautet 1,10, der Zuwachs 331,00. Bis sich der Bestand verdoppelt, vergehen etwa 7,27 Schritte.

Drastischer wird es bei 100 %: Ein Startwert von 500 steht nach 4 Schritten bei 8.000,00, dem Sechzehnfachen (Multiplikator 16,00).

### Abnahme durchgerechnet
Verliert eine Menge von 800 je Schritt die Hälfte, bleiben nach 3 Schritten 100,00. Die Halbwertszeit ist hier genau 1,00 Schritt. Bei 200 und 20 % Verlust liegt der Rest nach 2 Schritten bei 128,00; zur Halbierung braucht es rund 3,11 Schritte.

### Gebrochene Exponenten
t darf auch eine Kommazahl sein. Mit 21 % ergibt ein halber Schritt aus 100 den Wert 110,00, weil die Wurzel aus 1,21 gleich 1,1 ist.

Zur Kontrolle eignen sich Randfälle: Für t = 0 kommt der Anfangswert heraus, und bei 0 % bleibt 50 auch nach 10 Schritten 50,00.

### Grenzen des Modells
- Die Rate gilt als unveränderlich. Echte Bevölkerungen oder Kapitalanlagen halten sich selten daran.
- Eine Obergrenze kennt die Formel nicht. Wird Platz oder Nahrung knapp, passt beschränktes oder logistisches Wachstum besser.
- Beim radioaktiven Zerfall beschreibt die Kurve sehr viele Kerne im Mittel; wann ein einzelner zerfällt, sagt sie nicht.
- Prognosen weit über die bekannten Daten hinaus sind mit Vorsicht zu lesen.

Liegt Ihre Aufgabe in der Form mit der Basis e vor, rechnen Sie zuerst den Faktor je Zeitschritt aus und tragen dann den zugehörigen Prozentsatz ein.
