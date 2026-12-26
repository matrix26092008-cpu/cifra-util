---
tema: calc-principio-arquimedes-fr
titulo: Flotte ou coule ? Comparer poids et poussée
h1: Poussée d’Archimède : calcul et condition de flottaison
titulo_seo: Poussée d’Archimède : calcul, poids apparent, flottaison
descripcion: Calculez la poussée d'Archimède exercée sur un corps, son poids apparent et la part de volume immergée s'il flotte, à partir des masses volumiques.
entradilla: Indiquez le volume du corps, les deux masses volumiques et g. Vous saurez s'il reste en surface et avec quelle force le fluide le soutient.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Tout corps plongé dans un fluide au repos reçoit une force verticale dirigée vers le haut. Sa valeur est celle du poids du fluide déplacé :

**E = ρ_f · V_sum · g**

ρ_f désigne la masse volumique du fluide, V_sum le volume immergé et g l'intensité de la pesanteur. Vectoriellement, cette poussée est l'opposée du poids du fluide dont le corps a pris la place.

### Un solide dense qui flotte pourtant

Considérons 500 litres d'un matériau de 7 800 kg/m³ posés sur un liquide de 13 600 kg/m³, avec g = 9,81 m/s².

Le matériau paraît lourd, mais seul compte le rapport des deux masses volumiques. Comme le liquide est plus dense, le solide s'équilibre en surface :

- la poussée égale le poids, soit **38 259 N** ;
- la fraction immergée vaut 57,35 % ;
- le poids apparent est nul.

### Un corps qui va au fond

Avec 0,1 litre à 19 300 kg/m³ dans un liquide de 1 000 kg/m³ et g = 10 m/s², le poids atteint 19,30 N alors que la poussée se limite à 1,00 N. Un dynamomètre auquel l'objet immergé est suspendu indiquerait 18,30 N : c'est le poids apparent.

### La règle en trois cas

1. ρ_c inférieure à ρ_f : le corps flotte, et V_sum/V = ρ_c/ρ_f.
2. ρ_c égale à ρ_f : il reste entre deux eaux, entièrement immergé.
3. ρ_c supérieure à ρ_f : il coule.

### Les unités à surveiller

Le volume se saisit en litres et les masses volumiques en kg/m³. Si vous posez le calcul à la main, convertissez le volume en mètres cubes avant de multiplier, faute de quoi le résultat en newtons sera faux d'un facteur important.

### Hypothèses retenues

Le fluide est immobile et de masse volumique uniforme. La tension superficielle et les frottements pendant la chute ne sont pas pris en compte. Pour un objet creux, saisissez sa masse volumique moyenne, c'est-à-dire la masse totale divisée par le volume extérieur. La stabilité d'un flotteur, qui dépend de sa forme et de la répartition des masses, n'est pas étudiée.
