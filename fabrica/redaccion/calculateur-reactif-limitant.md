---
tema: calc-reactivo-limitante-fr
titulo: Trouver quel réactif s’épuise le premier
h1: Calculateur de réactif limitant et de masse de produit
titulo_seo: Réactif limitant : calculateur d’excès et de produit formé
descripcion: Saisissez les masses, les masses molaires et les nombres stœchiométriques : l’outil désigne le réactif limitant, l’excès restant et la masse formée.
entradilla: Pour une réaction a A + b B → p P, repérez le réactif qui arrête tout, puis la quantité de produit qu’on peut espérer au maximum.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

En première spécialité, la question revient dès qu’on mélange deux espèces : laquelle manquera la première ? La masse la plus faible n’est pas forcément celle du réactif limitant, car les molécules n’ont pas toutes le même poids et l’équation n’en consomme pas forcément autant de chaque sorte.

### La méthode

On convertit chaque masse en quantité de matière, n = m / M, puis on la divise par le nombre stœchiométrique correspondant. Le plus petit des deux quotients donne l’avancement maximal, noté x_max. Le reste en découle :

- produit formé = x_max × p × Mp ;
- reste d’un réactif = masse initiale − x_max × coefficient × M.

### Exemple détaillé

Soit la réaction 2 A + B → 2 C, avec 10 g de A (M ≈ 2,02 g/mol) et 64 g de B (M ≈ 32 g/mol). Le produit C a une masse molaire de 18,02 g/mol.

A représente environ 4,96 mol, à partager par 2. B représente à peu près 2,00 mol, à diviser par 1. C’est ce second quotient qui est le plus petit : **B est limitant**, bien qu’on en ait mis bien plus en grammes.

Il se forme alors 72,06 g de C. La réaction consomme près de 8,06 g de A, et il en reste 1,94 g.

### Le mélange stœchiométrique

Si les deux quotients sont égaux, aucun réactif ne domine. C’est le cas avec à peu près 4,03 g de A et 32 g de B : les deux disparaissent entièrement et l’on obtient 36,03 g de produit.

### Précautions de saisie

L’équation doit être équilibrée avant tout calcul, ce que l’outil ne contrôle pas. Écrivez les masses en grammes et les masses molaires en g/mol. Une erreur sur un seul coefficient peut suffire à désigner le mauvais réactif.

Le résultat est un maximum théorique. En laboratoire, la pureté des réactifs, des réactions parasites ou des pertes au moment de recueillir le solide donnent souvent une masse inférieure. Si vous comparez votre pesée à cette valeur, le rapport entre les deux correspond au rendement de la manipulation.

Pour vérifier un exercice, refaites d’abord le tableau d’avancement à la main, puis confrontez vos valeurs finales à celles affichées.
