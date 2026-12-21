---
tema: calc-indice-calor-fr
titulo: Indice de chaleur : la température que l'on ressent vraiment
h1: Indice de chaleur : calculez la température ressentie
titulo_seo: Indice de chaleur : calcul de la température ressentie
descripcion: Calculez l'indice de chaleur à partir de la température de l'air et de l'humidité relative, avec la régression de Rothfusz et les corrections du NWS.
entradilla: Saisissez la température en °C et l'humidité relative : vous obtenez la température ressentie par temps chaud, aussi en degrés Fahrenheit.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Deux journées à la même température peuvent se vivre très différemment : l'une sèche et supportable, l'autre moite et pesante. La différence tient à l'humidité. Quand l'air est saturé de vapeur, la transpiration s'évapore mal et le corps se refroidit moins bien. L'indice de chaleur chiffre cet écart.

### Ce que vous devez renseigner

Deux champs suffisent : la température de l'air en degrés Celsius et l'humidité relative en pourcentage. L'outil convertit en degrés Fahrenheit (°F = 1,8·°C + 32), applique l'équation du service météorologique américain, puis vous rend la valeur en °C et en °F.

### Comment le calcul est mené

La base est la régression de Rothfusz, un polynôme en température et en humidité. Le NWS y ajoute deux corrections, l'une pour une humidité très faible, l'autre pour une humidité très forte entre 80 et 87 °F. Lorsque le résultat tombe sous 80 °F, une formule simple, celle de Steadman, prend le relais. Repère de contrôle : 96 °F et 65 % donnent 121 °F.

### Premier exemple

À **35 °C et 50 % d'humidité**, l'indice atteint **40,68 °C** (105,22 °F), soit plus de cinq degrés au-dessus du thermomètre. Avec 29 °C et 90 %, on arrive à 37,23 °C ; avec 30 °C et 70 %, à 35,04 °C.

### Autres situations

- 27 °C et 40 % : 26,86 °C, un écart minime.
- 38 °C et 10 % : 34,73 °C, car l'air sec facilite l'évaporation de la sueur.
- 20 °C et 50 % : 19,36 °C, résultat issu de la formule simple.
- 43 °C et 60 % : 75,78 °C.

### Limites à garder en tête

Le modèle suppose un adulte à l'ombre, avec peu de vent. Au soleil, pendant un effort ou en vêtements épais, la sensation peut être plus forte. Dans les cas extrêmes, la régression sort de son domaine : 50 °C avec 100 % d'humidité produisent 206,15 °C, un chiffre à lire comme hors échelle et non comme une prévision.

L'indicateur « aplica_tabla » vous le signale : s'il vaut 0, la combinaison n'entre pas dans la zone de la table de référence et le résultat mérite davantage de prudence.

Servez-vous de cet outil pour organiser une sortie, un chantier ou un entraînement. Pour les vigilances officielles, fiez-vous aux annonces des autorités de votre région.
