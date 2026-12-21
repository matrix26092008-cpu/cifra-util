---
tema: calc-percentil-bebe-fr
titulo: Comprendre le percentile et le score z du poids et de la taille
h1: Calculateur de percentile poids et taille du bébé (courbes OMS)
titulo_seo: Calculateur percentile bébé : poids et taille (OMS)
descripcion: Saisissez le sexe, l'âge en mois, le poids et la taille de votre enfant : percentile et score z selon les courbes de croissance de l'OMS, de 0 à 5 ans.
entradilla: Indiquez le sexe, l'âge en mois, le poids et la taille de votre enfant : le calculateur les situe sur les courbes de l'OMS. Il aide à lire les chiffres, il ne juge pas l'enfant.
periodo_datos: 2006
redactado_por: IA (Claude Sonnet 5.5)
fecha: 2026-12-21
---

## Percentile et score z, deux lectures d'une même position

Le percentile place une mesure parmi celles d'un groupe de référence : des enfants du même sexe et du même âge. Un percentile de 50 signifie que votre enfant se trouve au milieu du groupe. Le score z exprime cette position autrement, en nombre d'écarts types par rapport à la médiane : 0 correspond à la médiane, une valeur négative se situe en dessous, une valeur positive au-dessus.

Aucun de ces deux chiffres ne constitue un diagnostic. Ils décrivent un point sur une courbe sans en donner la cause. Pour les interpréter, adressez-vous à votre pédiatre ou à votre médecin, qui connaît l'histoire de votre enfant.

### La formule utilisée

Le calculateur applique la méthode LMS des courbes de croissance de l'OMS. Pour chaque sexe et chaque mois d'âge, de 0 à 60, les tables officielles fournissent trois paramètres : L (l'asymétrie de la distribution), M (la médiane) et S (la dispersion). Pour la taille, L vaut 1 et le score z devient (y − M) / (M·S). Pour le poids, lorsque L n'est pas nul, on utilise z = ((y/M)^L − 1) / (L·S).

Les poids très éloignés de la médiane subissent une correction : au-delà de 3 ou en dessous de −3, la valeur est recalculée à partir des courbes SD3 et SD2 (ou de leurs équivalents négatifs). Le percentile est ensuite 100·Φ(z), Φ désignant la loi normale centrée réduite.

### Exemple pas à pas

Prenons un garçon de 1 mois qui pèse 3,3 kg et mesure 50 cm. Pour le poids, le score z est de -2,19 et le percentile de 1,43. Pour la taille, le score z est de -2,43 et le percentile de 0,76. Les deux valeurs sont basses : c'est typiquement le genre de résultat à apporter au carnet de santé et à discuter lors de la consultation, sans en tirer de conclusion seul.

À l'opposé, un garçon de 6 mois avec 6,5 kg et 66 cm obtient un score z de -1,8 pour le poids (percentile 3,62) et de -0,76 pour la taille (percentile 22,4).

### Ce que le calculateur ne fait pas

- Il couvre uniquement la période de la naissance à 5 ans, avec l'âge en mois révolus.
- Il photographie un seul instant : la croissance s'apprécie sur plusieurs mesures successives.
- Il ne tient pas compte d'une naissance prématurée ni d'une maladie.
- Les courbes de l'OMS décrivent une croissance dans de bonnes conditions ; elles servent de repère, pas d'objectif.
- Une erreur de mois ou de mesure fausse le résultat : vérifiez vos données avant de vous inquiéter.

Notez le résultat et montrez-le à votre pédiatre lors du prochain rendez-vous.
