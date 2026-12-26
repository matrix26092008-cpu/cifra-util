---
tema: calc-ley-velocidad-reaccion-fr
titulo: Relier la vitesse de disparition à la concentration restante
h1: Loi de vitesse d’ordre 1 : calculer v ou la constante k
titulo_seo: Loi de vitesse d’ordre 1 : calculer v et la constante k
descripcion: Appliquez la loi v = k[A] d’une réaction d’ordre 1 : calculez la vitesse de disparition d’un réactif ou retrouvez la constante à partir d’une mesure.
entradilla: Deux sens de calcul sont proposés, selon que vous connaissez la constante de vitesse ou la vitesse mesurée.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Une réaction suit une loi d’ordre 1 par rapport à un réactif A quand sa vitesse de disparition est proportionnelle à la concentration de ce réactif à chaque instant :

**v = k·[A]**

La constante k ne dépend pas de la concentration. La vitesse, elle, diminue à mesure que A est consommé.

### Calculer la vitesse

Avec k = 0,5 s⁻¹ et [A] = 0,2 mol/L, la vitesse vaut 0,1 mol/L par seconde. Avec k = 0,02 s⁻¹ et une concentration de 1,5 mol/L, on trouve 0,03. Une grande concentration ne suffit donc pas à rendre une réaction rapide si la constante est faible. À l’inverse, k = 10 et [A] = 2 donnent une vitesse de 20.

### Remonter à la constante

On isole k = v / [A]. Une vitesse de 0,9 mol/L par seconde relevée pour 0,3 mol/L correspond à k = 3 s⁻¹. Si la mesure est beaucoup plus lente, la constante est petite et l’affichage à deux décimales peut l’écraser : une valeur inscrite 0,00 n’est pas forcément nulle. Changez alors d’unité de temps, ou faites le quotient à la main avec plus de chiffres.

### Les unités de k

La constante s’exprime comme l’inverse d’un temps. Si la vitesse est donnée en mol/L par minute, k sera en min⁻¹ ; ne mélangez pas les secondes et les minutes entre deux mesures.

### Comment savoir si l’ordre est bien 1

Une seule mesure ne le prouve pas. Il faut plusieurs couples vitesse et concentration, puis calculer le rapport v/[A] pour chacun. Des rapports voisins, aux incertitudes près, sont compatibles avec l’ordre 1. Un tracé de v en fonction de [A] doit alors donner une droite passant par l’origine. Si le rapport change nettement d’un point à l’autre, la loi ne convient pas.

### Limites

Le calculateur suppose l’ordre connu. Il ne détermine pas la concentration en fonction du temps, ne traite ni les ordres 0 ou 2 ni les réactions à plusieurs réactifs déterminants, et ne tient pas compte de la température, dont la constante dépend. Utilisez une vitesse instantanée, obtenue par la tangente à la courbe de concentration, de préférence à une moyenne sur un long intervalle.
