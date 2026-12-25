---
tema: calc-bayes-fr
titulo: Inverser une probabilité conditionnelle sans se tromper
h1: Calculatrice de la formule de Bayes avec deux événements
titulo_seo: Formule de Bayes : calculatrice de probabilité inversée
descripcion: Saisissez P(A), P(B|A) et P(B|non A) pour obtenir P(B) et P(A|B) : formule de Bayes, probabilités totales et exemple d’un test de dépistage expliqué.
entradilla: Un test positif ne dit pas à lui seul si la personne est atteinte. La formule de Bayes remet la fréquence de départ dans le calcul.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### Trois données à fournir

La calculatrice demande P(A), la probabilité de l’hypothèse avant toute observation, puis P(B|A), la chance d’observer B quand A est vrai, et enfin P(B|non A), la chance d’observer B quand A est faux. Les trois s’écrivent entre 0 et 1.

Elle reconstitue d’abord la probabilité totale de l’observation :

**P(B) = P(B|A) × P(A) + P(B|non A) × (1 − P(A))**

Puis elle renverse le conditionnement :

**P(A|B) = P(B|A) × P(A) / P(B)**

### Le cas du dépistage

Supposons une maladie présente chez 0,01 des personnes, un test qui la détecte avec une probabilité de 0,99 et qui se trompe sur les sujets sains avec une probabilité de 0,05. La probabilité d’un résultat positif est d’environ 0,06. Parmi ces positifs, la part des malades n’est que de **0,17**.

Le résultat surprend, car 0,99 semblait presque certain. Mais les personnes saines sont tellement plus nombreuses que leurs fausses alertes dépassent largement les vrais cas. Confondre P(A|B) avec P(B|A) est l’erreur la plus fréquente dans ce genre d’exercice.

### Quand l’observation n’apprend rien

Entrez 0,3 pour P(A), puis 0,5 pour chacune des deux autres cases : la réponse reste 0,30. Un signal aussi probable avec ou sans l’hypothèse ne modifie pas votre opinion. À l’inverse, avec 0,5 au départ, 0,8 et 0,2, on passe de l’incertitude complète à 0,80.

### Précautions

- Si P(A) vaut 0 ou 1, aucune observation ne peut le faire changer.
- Lorsque P(B) est nul, la division est impossible et la probabilité inversée n’est pas définie.
- L’outil traite deux cas seulement, A et son contraire. Pour trois hypothèses ou davantage, il faut étendre la somme au dénominateur.
- Les valeurs saisies sont supposées justes. Une fréquence de départ estimée au hasard donnera un résultat aussi fragile qu’elle, même affiché avec deux décimales.
- Les arrondis à l’écran peuvent masquer de très petits écarts, comme une valeur affichée 0,00 qui n’est pas rigoureusement nulle.
