---
tema: calc-transformator-de
titulo: Spannung und Stromstärke am idealen Transformator
h1: Transformator-Rechner: Windungszahlen, Spannung und Strom
titulo_seo: Transformator berechnen: Spannung, Windungen und Strom
descripcion: Idealen Transformator berechnen: Sekundärspannung oder Windungszahl ermitteln, dazu Primärstrom und übertragene Leistung mit den beiden Übersetzungen.
entradilla: Spannungen verhalten sich wie die Windungszahlen, Stromstärken umgekehrt. Der Rechner wendet beides auf Ihre Werte an.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Mit zwei Spulen lässt sich eine Wechselspannung vergrößern oder verkleinern. Entscheidend ist nicht die absolute Zahl der Windungen, sondern ihr Verhältnis.

### Zwei Gleichungen

**U₁ / U₂ = N₁ / N₂**

**U₁ · I₁ = U₂ · I₂**

Der Index 1 steht für die Primärseite, der Index 2 für die Sekundärseite. Die zweite Zeile drückt aus, dass ein idealer Transformator die Leistung verlustfrei weitergibt.

### Beispiel: Netzspannung heruntertransformieren

An 1000 Primärwindungen liegen 230 V, die Sekundärspule hat 50 Windungen. Das Übersetzungsverhältnis beträgt 20, also erhalten Sie sekundär 11,50 V. Fließen dort 2 A, sind das 23 W. Primärseitig genügen dafür 0,10 A.

### Hochtransformieren

Mit 100 und 2000 Windungen werden aus 12 V ganze 240 V. Bei 0,5 A am Ausgang muss die Quelle allerdings 10 A liefern, die Leistung ist auf beiden Seiten 120 W. Höhere Spannung gibt es also nicht umsonst: Sie wird mit kleinerem Strom erkauft.

### Windungszahl gesucht

Kennen Sie die gewünschte Ausgangsspannung, rechnet das Werkzeug N₂ aus. Für 12 V aus 230 V bei 920 Primärwindungen sind 48 Windungen nötig. Ergibt sich keine ganze Zahl, muss beim Wickeln gerundet werden, und die Spannung weicht leicht ab.

### Leerlauf

Ist kein Verbraucher angeschlossen, setzen Sie den Sekundärstrom auf null. Aus 400 V werden mit 800 und 200 Windungen 100 V, während im Idealmodell kein Primärstrom fließt.

### Ergebnis prüfen

Eine kurze Plausibilitätskontrolle spart Fehler. Hat die Sekundärseite weniger Windungen, muss die Spannung dort kleiner und die mögliche Stromstärke größer sein. Haben beide Spulen gleich viele Windungen, etwa je 500, bleiben aus 230 V auch 230 V, und bei 1,5 A werden 345 W übertragen.

### Was das Modell weglässt

Reale Transformatoren haben Verluste, deshalb liegen Messwerte unter den idealen Ergebnissen. Mit Gleichspannung funktioniert die Übertragung nicht. Für die Auslegung eines echten Geräts an der Steckdose ist dieser Rechner nicht gedacht; dabei geht Sicherheit vor und eine Fachkraft gehört dazu.
