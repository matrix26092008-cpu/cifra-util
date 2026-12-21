---
tema: calc-diferencia-horaria-fr
titulo: Quelle heure est-il là-bas quand vous êtes ici
h1: Calculateur de décalage horaire entre villes
titulo_seo: Calculateur de décalage horaire entre deux villes du monde
descripcion: Trouvez l'heure dans une autre ville et le décalage horaire avec la vôtre, avec l'heure d'été, le changement de jour et la base de fuseaux IANA.
entradilla: Choisissez la ville de départ, la ville d'arrivée, la date et l'heure : vous obtenez l'heure locale d'arrivée, le décalage et le jour correspondant.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Programmer un appel avec un collègue à Toronto ou caler un vol de nuit pour Sydney ne se résume pas à « plus huit heures ». Le décalage varie selon la saison, et l'heure d'arrivée peut tomber la veille ou le lendemain. Cet outil donne la réponse pour une date et une heure précises.

### Ce que vous saisissez

Une **ville de départ**, une **ville d'arrivée**, une **date** et une **heure** de départ. Il en ressort l'heure locale d'arrivée, le décalage en heures, le jour relatif (même jour, veille ou lendemain) et une alerte lorsque l'heure saisie existe deux fois ou pas du tout.

### Le principe de calcul

Chaque fuseau possède un écart par rapport à UTC à la date et à l'heure demandées, d'après la base IANA. L'heure d'arrivée est l'heure de départ moins l'écart de départ plus l'écart d'arrivée. Le décalage est l'écart d'arrivée moins celui de départ, exprimé à partir de minutes, ce qui permet les demi-heures.

En France, l'heure d'hiver correspond à UTC+1 et l'heure d'été à UTC+2, selon l'Observatoire de Paris. Le calendrier fixé par la Commission européenne va jusqu'en 2031 ; pour 2027, les dates sont le 28 mars et le 31 octobre. Les écarts des autres zones viennent de IANA.

### Exemples résolus

- **Paris, Tokyo, mi-janvier, 12:00** : l'écart de départ est de 60 minutes, celui d'arrivée de 540. Décalage de 8 heures, soit vingt heures sur place.
- **Paris, Santiago du Chili, même date** : −4 heures, donc 08:00.
- **Paris, Saint-Jean de Terre-Neuve** : −4,5 heures, ce qui donne sept heures et demie du matin : les 270 minutes de différence ne forment pas un nombre entier d'heures.
- **Paris, Toronto, fin mars, 09:00** : −5 heures, soit 04:00. L'Amérique du Nord a avancé ses horloges avant l'Europe, l'écart est donc plus court qu'en hiver.
- **Paris, Sydney, mi-juillet, dix heures du soir** : 8 heures d'écart, donc 06:00 et un jour de plus.

### Le dimanche où l'heure se répète

À la fin octobre, quand on revient à l'heure d'hiver, une même heure locale se produit deux fois. Paris vers Paris à deux heures et demie ce dimanche-là donne un décalage nul, mais l'outil signale que l'heure est ambiguë.

### Limites

- Les règles de l'heure d'été viennent de la base IANA ; si un pays modifie les siennes, vérifiez le résultat.
- Une heure sautée au passage à l'heure d'été n'a pas d'équivalent exact.
- Pour un billet ou un acte officiel, confirmez l'horaire auprès de la source concernée.
