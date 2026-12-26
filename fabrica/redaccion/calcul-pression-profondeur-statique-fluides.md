---
tema: calc-presion-hidrostatica-fr
titulo: La loi de la statique des fluides appliquée à la profondeur
h1: Pression en profondeur : calcul par la statique des fluides
titulo_seo: Pression en profondeur : calculer p = p0 + ρgh en ligne
descripcion: Obtenez la pression totale dans un liquide au repos à une profondeur donnée, ou la profondeur correspondant à une pression mesurée, avec les résultats en kPa.
entradilla: La pression augmente quand on descend dans un liquide. Calculez sa valeur à une profondeur choisie ou remontez de la pression à la profondeur.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Pour un fluide incompressible au repos, la différence de pression entre deux points ne dépend que de leur dénivellation : P2 − P1 = ρg(z1 − z2), l'axe z étant orienté vers le haut.

En prenant le point 1 à la surface libre, où règne la pression p0, et le point 2 à la profondeur h, on obtient la forme utilisée ici :

**p = p0 + ρ·g·h**

### Application numérique

Un liquide de masse volumique 800 kg/m³ est surmonté d'une pression de 100 kPa. On prend g = 10 m/s² et on se place à 2,5 m sous la surface.

La colonne de liquide ajoute 20,00 kPa. La pression totale vaut donc **120,00 kPa**.

Retenez la distinction : la première valeur est l'écart par rapport à la surface, la seconde la pression absolue au point étudié. Un énoncé qui demande « la variation de pression » attend la première.

### Retrouver la profondeur

La relation se retourne : h = (p − p0)/(ρ·g). Avec ρ = 1 000 kg/m³, p0 = 100 kPa, g = 10 m/s² et p = 200 kPa, le point se trouve à 10,00 m.

### Influence de chaque grandeur

- Doubler h double le terme ρgh, mais pas la pression totale, car p0 ne change pas.
- Un liquide plus dense produit une pression plus élevée à profondeur égale.
- La forme du récipient et la quantité de liquide n'interviennent pas : seule compte la hauteur.

Ce dernier point surprend souvent. Un tube étroit et un large réservoir remplis à la même hauteur du même liquide présentent la même pression au fond.

### Unités et conversions

La masse volumique se donne en kg/m³ et la profondeur en mètres. Le produit ρgh sort alors en pascals ; l'outil le convertit en kilopascals pour l'ajouter à p0. À la main, oublier cette division par mille est l'erreur la plus courante.

### Limites

La formule ne vaut ni pour un liquide en écoulement ni pour un gaz sur une grande hauteur, dont la masse volumique varie. En mode profondeur, la pression saisie doit être au moins égale à p0. La masse volumique et g doivent être strictement positifs.
