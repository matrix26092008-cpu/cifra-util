---
tema: calc-entalpia-reaccion-fr
titulo: La loi de Hess mise en chiffres
h1: Calculateur d’enthalpie de réaction (ΔH)
titulo_seo: Enthalpie de réaction : calculateur avec la loi de Hess
descripcion: Calculez l’enthalpie standard d’une réaction à partir des enthalpies de formation ou des énergies de liaison, et voyez si elle libère ou absorbe de la chaleur.
entradilla: Entrez les coefficients stœchiométriques et les données tabulées ; le signe du résultat indique le sens de l’échange thermique.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Il n’est pas nécessaire de réaliser une transformation au calorimètre pour estimer la chaleur qu’elle met en jeu. Des tables suffisent, et deux méthodes sont proposées ici selon les valeurs dont vous disposez.

### Avec les enthalpies de formation

ΔH = Σ n·ΔfH(produits) − Σ n·ΔfH(réactifs)

Chaque enthalpie de formation est pondérée par le coefficient de l’espèce dans l’équation équilibrée. Voici un calcul avec deux réactifs et deux produits :

- réactifs : 1 × (−74,6) et 2 × 0, soit −74,60 ;
- produits : 1 × (−393,51) et 2 × (−285,83), soit −965,17.

La différence vaut **−890,57 kJ/mol**. Le signe négatif désigne une réaction exothermique : le système cède de l’énergie au milieu extérieur.

### Avec les énergies de liaison

L’ordre s’inverse, et c’est la principale source d’erreurs :

ΔH = Σ n·E(liaisons rompues) − Σ n·E(liaisons formées)

On rompt par exemple une liaison de 400 et une autre de 200, puis on en forme deux de 450. Le bilan est 600 − 900 = −300,00 kJ/mol. Si les liaisons rompues coûtaient davantage que ce que restituent les nouvelles, le résultat serait positif et la réaction endothermique, comme dans le cas où l’on obtient 200,00.

### Bien remplir les cases

Équilibrez l’équation avant tout : les coefficients multiplient directement les données. Un coefficient fractionnaire comme 0,5 est accepté. Une ligne laissée vide, ou de coefficient nul, est simplement ignorée. Les énergies de liaison sont toujours saisies en valeurs positives.

### Limites à connaître

Le résultat dépend entièrement des valeurs que vous recopiez : vérifiez l’état physique indiqué dans la table, car un liquide et un gaz n’ont pas la même enthalpie de formation. La méthode par les liaisons repose sur des énergies moyennes et concerne des espèces gazeuses ; elle donne un ordre de grandeur, moins précis que celle fondée sur la formation. Enfin, ΔH seul ne dit ni à quelle vitesse la réaction se produit, ni si elle démarre spontanément.
