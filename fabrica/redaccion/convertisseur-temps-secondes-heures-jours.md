---
tema: calc-conversor-tiempo-fr
titulo: Passer d’une unité de durée à une autre sans se tromper
h1: Convertisseur de temps : secondes, heures, jours et années
titulo_seo: Convertisseur de temps : secondes, minutes, heures, jours
descripcion: Convertissez une durée entre secondes, minutes, heures, jours, semaines et années de 365 jours, avec inversion des unités et comparaison visuelle.
entradilla: Saisissez une durée, choisissez l’unité de départ et celle d’arrivée : le résultat s’affiche, avec la formule exacte retenue.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Le temps ne se compte pas en base dix, et c’est ce qui complique les calculs de tête. Une heure et demie ne fait pas une heure cinquante, et un nombre décimal d’heures demande toujours une seconde lecture.

### La seconde comme pivot

Chaque conversion passe par la seconde : une minute en vaut 60, une heure 3 600, un jour 86 400. La semaine compte 7 jours et l’année retenue en a 365. On multiplie la valeur par le facteur de l’unité de départ, puis on divise par celui de l’unité d’arrivée.

### Quelques cas parlants

- 90 minutes correspondent à **1,50 heure**, soit 5 400 secondes.
- Trois semaines font 21 jours, ou encore 504 heures.
- 100 000 secondes représentent environ 27,78 heures, c’est-à-dire à peu près 1,16 jour.
- Une année de 365 jours contient 8 760 heures, 525 600 minutes et 31 536 000 secondes.

### Lire un résultat décimal

Quand l’outil affiche 1,50 h, il faut comprendre une heure et la moitié d’une autre, autrement dit une heure et demie. La partie après la virgule se multiplie par 60 pour redevenir des minutes. Cette précaution évite une erreur fréquente sur les feuilles d’heures et les plannings.

### Les valeurs négatives

Un écart peut être négatif, par exemple pour signaler une avance ou un retard à rattraper. Le signe est conservé : −2 heures donnent −120 minutes. Le graphique, lui, compare les grandeurs en valeur absolue.

### Ce qui n’est pas pris en compte

L’outil convertit des durées, pas des dates. Il ignore les années bissextiles, les passages à l’heure d’été ou d’hiver et les secondes intercalaires. Il ne sait pas non plus combien de jours contient un mois donné, et c’est pourquoi le mois ne figure pas dans la liste. Pour compter l’intervalle entre deux jours précis du calendrier, mieux vaut un calculateur de dates.

L’arrondi n’intervient qu’à l’affichage. Une très petite durée exprimée en années peut donc apparaître comme 0,00 sans être nulle : choisissez alors une unité plus fine pour la lire correctement.
