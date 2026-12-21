---
tema: calc-punto-rocio-humedad-fr
titulo: Point de rosée et humidité relative, l'un par l'autre
h1: Point de rosée : calcul avec l'humidité relative
titulo_seo: Point de rosée et humidité relative : calculateur en ligne
descripcion: Déterminez le point de rosée avec la température et l'humidité relative, ou retrouvez l'humidité à partir du point de rosée, avec Magnus-Tetens.
entradilla: Choisissez ce que vous connaissez : température et humidité, ou température et point de rosée. Le calculateur donne la valeur manquante.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Une vitre embuée au petit matin, une carafe glacée qui perle, un mur froid qui noircit en hiver : tous ces phénomènes ont un seuil commun, le point de rosée. C'est la température à laquelle l'air, en se refroidissant, ne peut plus garder toute sa vapeur d'eau et commence à la déposer sous forme de gouttes.

### Deux façons d'utiliser l'outil

- Vous donnez **la température et l'humidité relative** et vous recevez le point de rosée.
- Vous donnez **la température et le point de rosée** et vous recevez l'humidité relative.

Dans les deux cas, la pression de vapeur est affichée en hectopascals.

### La formule, sans jargon

On commence par la pression de vapeur saturante : es(T) = 6,11 · 10^(7,5·T / (237,3 + T)), avec T en °C. L'humidité relative est le rapport entre la pression de vapeur réelle et la saturante, multiplié par 100. Pour trouver le point de rosée, on inverse la relation à l'aide des logarithmes. Si votre thermomètre est en °F, soustrayez 32 puis divisez par 1,8.

### Exemple détaillé

Avec **20 °C et 50 % d'humidité**, la pression de vapeur est de 11,69 hPa et le point de rosée se situe à **9,27 °C** : toute surface plus froide que cela se couvrira de condensation. Dans l'autre sens, 20 °C avec un point de rosée de 10 °C correspondent à une humidité de 52,52 %.

### Cas supplémentaires

- 25 °C et 100 % : point de rosée de 25 °C, l'air est saturé.
- 30 °C et 60 % : 21,38 °C.
- 5 °C et 30 % : -11,10 °C.
- -10 °C et 80 % : -12,78 °C.
- 30 °C avec un point de rosée de 20 °C : humidité de 55,11 %.
- 0 °C avec un point de rosée de -5 °C : humidité de 68,96 %.

### Ce qu'il faut savoir

La formule de Magnus-Tetens est une approximation adaptée aux températures de l'atmosphère courante ; elle ne vise ni les procédés industriels ni les pressions très éloignées de la normale. Le résultat dépend aussi de la précision de vos instruments : une petite erreur de mesure se retrouve dans le calcul.

Plus le point de rosée se rapproche de la température de l'air, plus le risque de brouillard ou de condensation augmente. Prenez le chiffre comme une aide à la compréhension d'une pièce ou d'une serre, pas comme un diagnostic d'humidité dans un bâtiment.
