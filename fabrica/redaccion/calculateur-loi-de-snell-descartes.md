---
tema: calc-snell-descartes-fr
titulo: Suivre un rayon qui change de milieu
h1: Lois de Snell-Descartes : angle de réfraction et angle limite
titulo_seo: Snell-Descartes : angle de réfraction et réflexion totale
descripcion: Saisissez les deux indices optiques et l’angle d’incidence pour obtenir l’angle réfracté, l’angle limite et savoir s’il se produit une réflexion totale.
entradilla: Entre l’air, l’eau et le verre, la lumière dévie. L’outil indique de combien, et signale les cas où elle ne traverse pas du tout.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La réfraction obéit à n1·sin θ1 = n2·sin θ2. Les angles se mesurent par rapport à la normale au point d’incidence, et non par rapport à la surface.

### Vers un milieu plus réfringent
Depuis un milieu d’indice 1, un rayon arrive à 30° sur un milieu d’indice 1,5. Il repart à **19,47°** : il se rapproche de la normale.

Avec des indices de 1 et 2 et une incidence rasante de 90°, le rayon réfracté ne dépasse pas 30°.

### Vers un milieu moins réfringent
Dans l’autre sens, de 1,5 vers 1, les mêmes 30° deviennent 48,59°. Le rayon s’écarte de la normale, jusqu’à une limite : θc = arcsin(n2/n1), ici 41,81°.

À 45° d’incidence, ce seuil est franchi. Il n’existe plus de rayon transmis, la totalité de la lumière est réfléchie et l’outil affiche 45°, l’angle de réflexion. Les fibres optiques exploitent ce phénomène pour guider un signal.

### Trois situations à connaître
- Indices identiques, 1,4 et 1,4 : à 50°, aucune déviation.
- Incidence de 0° : le rayon continue tout droit, même si sa vitesse change.
- De 2 vers 1 à 30° : le rayon sort en rasant la surface, à 90°.

### Les limites du calcul
Seules les directions sont déterminées. La part de l’énergie réfléchie ou transmise n’est pas évaluée. L’indice d’un matériau dépend légèrement de la couleur, ce qui disperse la lumière blanche dans un prisme : employez la valeur correspondant au rayonnement étudié. La frontière est supposée plane et les milieux homogènes ; un mirage, où l’indice varie progressivement, ou un cristal biréfringent demandent une autre approche. Enfin, pensez à vérifier que n1 désigne bien le milieu d’où vient la lumière, car inverser les deux change entièrement la conclusion. Un dernier réflexe utile consiste à tracer un schéma avec la surface, la normale et le trajet de la lumière : une réponse incohérente, comme un rayon qui se rapproche de la normale en passant vers un indice plus faible, saute alors aux yeux.
