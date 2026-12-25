---
tema: calc-crecimiento-exponencial-fr
titulo: Doubler ou fondre de moitié : lire une évolution à taux constant
h1: Calculatrice de croissance exponentielle et de demi-vie
titulo_seo: Calculatrice de croissance exponentielle et de demi-vie
descripcion: Calculez une valeur qui augmente ou diminue d’un même pourcentage à chaque période, avec le temps de doublement ou la demi-vie et un exemple détaillé.
entradilla: Une quantité qui gagne ou perd toujours le même pourcentage ne suit pas une droite. Cet outil donne la valeur atteinte et la durée nécessaire pour doubler ou diviser par deux.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### Un coefficient que l’on répète

Appliquer une hausse de 10 % revient à multiplier par 1,10. La refaire trois fois ne revient pas à ajouter trois fois 10 %, car chaque étape part d’un montant déjà agrandi. La relation s’écrit N = N0 × (1 + r)^t pour une croissance, et N = N0 × (1 − r)^t pour une décroissance. N0 désigne la valeur de départ, r le taux par période écrit sous forme décimale, t le nombre de périodes.

### Exemple : une population de 1 000 individus

Partons de 1 000, avec un taux de 10 % et trois périodes. La calculatrice affiche **1 331,00**, soit un gain de 331,00. Sur la même page figure le temps de doublement, environ 7,27 périodes. Il s’obtient par ln 2 / ln(1 + r) et ne dépend pas de l’effectif initial : que l’on parte de mille individus ou d’un seul, il faut la même durée.

### Le sens inverse : la demi-vie

En mode décroissance, avec 800 au départ et une perte de 50 % par période, il reste 100,00 après trois périodes. La demi-vie vaut alors exactement 1,00 période, puisque la moitié disparaît à chaque tour. Pour un taux de 20 % appliqué deux fois à 200, on obtient 128,00, et la demi-vie passe à 3,11 périodes. La formule est ln 2 divisé par −ln(1 − r).

### Ce qu’il faut vérifier avant de saisir

- Le taux et la durée doivent parler la même unité : un taux annuel avec des années, un taux horaire avec des heures.
- Une durée fractionnaire est acceptée : 100 augmenté au rythme de 21 % pendant 0,5 période donne 110,00.
- Avec un taux nul, rien ne bouge et aucun doublement n’arrive.

### Limites du modèle

Le calcul suppose un pourcentage rigoureusement identique d’une période à l’autre. Une épidémie, une colonie de bactéries ou un placement finissent souvent par rencontrer des freins : ressources, saturation, changement de taux. La projection sur une longue durée devient alors très optimiste. Le modèle géométrique, dit de Malthus, reste une première approximation ; il ne remplace ni un modèle logistique ni des mesures réelles.
