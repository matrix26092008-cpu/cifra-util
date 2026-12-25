---
tema: calc-muelle-oscilador-de
titulo: Wie lange dauert eine Schwingung an der Feder?
h1: Federpendel: Periodendauer, Masse und Federkonstante berechnen
titulo_seo: Federpendel Periodendauer berechnen: T, Frequenz und D
descripcion: Berechne Periodendauer, Frequenz und Kreisfrequenz eines Federpendels oder bestimme aus der gemessenen Zeit die Masse beziehungsweise die Federkonstante.
entradilla: Aus Masse und Federkonstante folgt, wie schnell der Körper schwingt. Der Rechner löst die Formel auch nach den beiden Größen auf.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Hängt ein Körper an einer Schraubenfeder und wird er ein Stück ausgelenkt, pendelt er um seine Ruhelage. Solange die Rückstellkraft dem linearen Kraftgesetz F = D·y folgt, entsteht eine harmonische Schwingung.

### Die Gleichung

Für eine volle Schwingung gilt T = 2π·√(m/D). Dabei ist m die Masse in Kilogramm und D die Federkonstante in Newton pro Meter, oft auch k genannt. Die Frequenz ist der Kehrwert f = 1/T, die Kreisfrequenz ω = 2π/T.

Die Amplitude kommt in der Formel nicht vor: Im idealen Modell braucht ein weiter Ausschlag genauso lange wie ein kleiner.

### Beispielrechnung

Eine Masse von 0,5 kg schwingt an einer Feder mit 200 N/m. Das Verhältnis m/D ist klein, entsprechend rasch geht es: **T = 0,31 s**, f = 3,18 Hz und ω = 20,00 1/s.

Zum Vergleich: 2 kg an 50 N/m brauchen 1,26 s. Die größere Masse ist träger, die weichere Feder zieht schwächer zurück, und beides verlängert die Periode.

### Rückwärts rechnen

Im Praktikum misst man meist die Zeit und sucht eine andere Größe.

- Federkonstante: D = 4π²·m/T². Mit 0,25 kg und T = 0,5 s ergeben sich 39,48 N/m.
- Masse: m = D·T²/(4π²). Bei D = 10 N/m und T = 2 s sind es 1,01 kg.

Tipp für genaue Werte: Stoppe zehn Perioden am Stück und teile durch 10. So wirkt sich die Reaktionszeit beim Starten und Anhalten viel weniger aus.

### Die Wurzel im Blick

Weil m unter der Wurzel steht, führt die vierfache Masse nur zur doppelten Periodendauer. Trägst du T² gegen m auf, sollte eine Gerade entstehen; aus ihrer Steigung lässt sich D ablesen.

### Grenzen

Angenommen werden eine masselose Feder, ein punktförmiger Körper und keine Dämpfung. In Wirklichkeit schwingt die Feder selbst mit, wodurch T etwas größer ausfällt, und die Ausschläge werden durch Reibung allmählich kleiner. Wird die Feder überdehnt, gilt das lineare Gesetz nicht mehr und die Formel verliert ihre Gültigkeit.
