---
tema: calc-integral-definida-polinomio-fr
titulo: Intégrale et aire : deux résultats à ne pas confondre
h1: Calculateur d’intégrale d’un polynôme et d’aire sous la courbe
titulo_seo: Intégrale d’un polynôme entre a et b et calcul d’aire
descripcion: Calculez l’intégrale d’un polynôme entre deux bornes et l’aire réellement comprise entre la courbe et l’axe des abscisses, avec les changements de signe.
entradilla: Une intégrale nulle ne veut pas dire qu’il n’y a aucune surface. L’outil affiche côte à côte la valeur algébrique et l’aire géométrique.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

En terminale, l’intégrale d’une fonction continue se définit à partir d’une primitive : ∫ab P(x) dx = F(b) − F(a). Pour un polynôme, F s’obtient en augmentant chaque exposant d’une unité puis en divisant par ce nouvel exposant.

### Ce qui distingue l’aire

Là où la courbe passe sous l’axe, sa contribution est comptée négativement. L’aire, elle, additionne des valeurs positives : on découpe l’intervalle aux points où P change de signe, puis on prend la valeur absolue de F(v) − F(u) sur chaque morceau.

### Un cas qui montre l’écart

Étudions x² − 4 sur l’intervalle de 0 à 3, saisi « 1 0 -4 ». La courbe coupe l’axe en x = 2.

- Avant ce point, la fonction est négative : la portion représente une surface de 5,33.
- Après, elle est positive, pour 2,33.

L’intégrale est la différence entre la partie positive et la partie négative : **−3**. L’aire est leur somme : **7,67**. Si un exercice demande la surface hachurée, répondre −3 serait faux, puisqu’une aire n’est jamais négative.

### Quand les morceaux se compensent

Avec x³ − 6x² + 11x − 6 entre 0 et 4, on rencontre trois changements de signe, en 1, 2 et 3. L’intégrale vaut 0, alors que l’aire atteint 5. Les portions situées de part et d’autre de l’axe s’annulent exactement dans le calcul algébrique.

### L’ordre des bornes

Inverser a et b change le signe du résultat. Pour x², on obtient 9 en allant de 0 à 3 et −9 en allant de 3 à 0, tandis que l’aire reste égale à 9. Deux bornes identiques donnent forcément zéro.

### Ce que l’outil ne fait pas

Il accepte uniquement des polynômes, décrits par leurs coefficients du plus haut degré à la constante. L’aire calculée est celle qui sépare la courbe de l’axe horizontal : pour la surface comprise entre deux courbes, saisissez la différence des deux polynômes après l’avoir simplifiée vous-même.

Les résultats sont arrondis à deux décimales. Une valeur telle que 0,67 pour (x − 1)² entre 0 et 2 correspond à une fraction que vous avez intérêt à conserver sous forme exacte dans votre copie.
