---
tema: calc-potencias-raices-fr
titulo: Puissances d'exposant entier et racines d'indice quelconque
h1: Calculatrice de puissances et de racines
titulo_seo: Calculatrice de puissances et racines avec encadrement
descripcion: Calculez une puissance d'exposant positif, nul ou négatif et une racine carrée, cubique ou n-ième, avec l'encadrement par deux entiers consécutifs.
entradilla: Choisissez puissance ou racine, saisissez les valeurs et lisez le résultat, l'indication d'exactitude et l'encadrement entier de la racine.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Élever un nombre à une puissance et en extraire une racine sont deux opérations réciproques. Cette calculatrice traite les deux et, pour les racines, vous dit si le résultat est un entier ou entre quels entiers consécutifs il se situe, un encadrement que le programme du cycle 4 demande justement de savoir faire pour la racine carrée.

### Du côté des puissances

Pour un exposant n positif, le nombre a est multiplié n fois par lui-même. Un exposant nul donne 1 si a n'est pas nul. Un exposant négatif donne l'inverse de la puissance positive correspondante : a puissance moins n vaut 1 divisé par a puissance n.

Résultats obtenus :

- 2 puissance 10 : 1 024.
- 12 au carré : 144.
- 1,5 au carré : 2,25.
- (-2) au cube : -8, le signe se conserve avec un exposant impair.
- 7 puissance 0 : 1.
- 0 puissance 5 : 0.
- 3 puissance -3 : 1 divisé par 27, soit 0,04 en deux décimales.

### Du côté des racines

La racine n-ième de x est le nombre y tel que y puissance n égale x. L'indice est au moins 2 et, s'il est pair, x ne peut pas être négatif.

- Racine carrée de 144 : 12, exacte.
- Racine cubique de 27 : 3 ; racine cubique de -8 : -2.
- Racine cinquième de 32 : 2 ; racine dixième de 1 024 : 2 également.
- Racine septième de 1 : 1 ; racine carrée de 0 : 0.
- Racine carrée de 2,25 : 1,50, décimale mais pas entière.
- Racine carrée de 2 : 1,41, entre 1 et 2.
- Racine carrée de 50 : 7,07, entre 7 et 8.

### Lire les informations complémentaires

Pour chaque racine, l'outil précise si elle est exacte, donne les deux entiers qui l'encadrent et propose une vérification en remettant le résultat à la puissance de l'indice. Avec une valeur arrondie comme 7,07, la vérification ne redonne pas exactement 50, car seules deux décimales sont visibles.

### Limites

- L'exposant doit être entier.
- Zéro ne peut pas porter un exposant négatif.
- Une racine d'indice pair d'un nombre négatif n'existe pas dans les réels.
- Les très grands résultats peuvent perdre en précision.
