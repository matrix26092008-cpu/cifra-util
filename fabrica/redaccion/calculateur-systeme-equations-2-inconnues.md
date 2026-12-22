---
tema: calc-sistema-ecuaciones-2x2-fr
titulo: Résoudre un système de seconde avec le déterminant
h1: Système d'équations à 2 inconnues : le calculateur en ligne
titulo_seo: Système d'équations à 2 inconnues : solveur en ligne
descripcion: Résolvez un système de deux équations linéaires à deux inconnues ou une équation du premier degré, avec déterminant et cas particuliers signalés.
entradilla: Saisissez les coefficients : vous obtenez le couple solution, ou l'indication qu'il n'en existe aucun, ou bien une infinité.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Au lycée, un système sert souvent à traduire un problème concret : deux renseignements, deux grandeurs à retrouver. La difficulté tient moins au calcul qu'à la mise en forme des deux lignes.

### La forme attendue

Écrivez chaque équation sous la forme a1·x + b1·y = c1, puis a2·x + b2·y = c2. Si un terme est absent, son coefficient est nul. Une ligne comme 4y = 2 se saisit donc avec 0 devant x.

### Le rôle du déterminant

Le nombre D = a1·b2 − a2·b1 indique si le couple solution est unique. Quand D n'est pas nul, on obtient x = Dx/D et y = Dy/D.

Voici un cas volontairement simple, avec un coefficient décimal : 0,5x = 1 et 4y = 2. Le déterminant vaut 0,5·4 − 0·0 = **2**. On trouve ensuite Dx = 4 et Dy = 1, d'où **x = 2** et **y = 0,5**. Chaque équation ne contenant qu'une inconnue, vous pouvez vérifier le résultat de tête.

Un autre, plus courant : x + y = 10 et x − y = 2 ont pour solution x = 6 et y = 4, avec un déterminant égal à −2.

### Si le déterminant est nul

Graphiquement, les deux droites ont alors le même coefficient directeur, ou sont toutes deux verticales.

- x + y = 1 avec 2x + 2y = 5 : droites parallèles distinctes, **aucune solution**.
- x + y = 1 avec 2x + 2y = 2 : droites confondues, **une infinité de couples** conviennent.

Une ligne absurde du type 0x + 0y = 3 rend également le système impossible.

### L'option équation seule

Pour a·x + b = c, l'outil isole l'inconnue : 2x + 3 = 11 donne x = 4. Lorsque a vaut zéro, deux issues sont possibles : 0x + 5 = 5 est toujours vraie, 0x + 5 = 7 ne l'est jamais.

### Limites à garder en tête

Le calculateur ne traite ni les carrés, ni les produits d'inconnues, ni les systèmes à trois variables. Il ne détaille pas la substitution ni la combinaison linéaire, que votre professeur peut exiger sur la copie : servez-vous-en pour contrôler votre réponse après l'avoir cherchée. Une fraction au développement illimité, saisie sous forme décimale arrondie, donnera un résultat approché. Pour un problème rédigé, pensez enfin à conclure par une phrase avec les unités, et vérifiez que la solution est plausible.
