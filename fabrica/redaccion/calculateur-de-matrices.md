---
tema: calc-matrices-fr
titulo: Inverser une matrice sans se tromper de signe
h1: Calculateur de matrices : inverse et déterminant 2×2 et 3×3
titulo_seo: Calculateur de matrices : inverse et déterminant en ligne
descripcion: Calculateur de matrices 2×2 et 3×3 : obtenez le déterminant et la matrice inverse, puis vérifiez vos exercices de maths expertes en quelques secondes.
entradilla: Saisissez les coefficients d'une matrice carrée de taille 2 ou 3. Vous saurez si elle est inversible et, dans ce cas, à quoi ressemble son inverse.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

En terminale, l'option maths expertes fait entrer les matrices inverses au programme. Le principe est simple à énoncer : A⁻¹ est la matrice qui, multipliée par A, redonne l'identité. La trouver à la main demande en revanche de la rigueur.

### Le critère : le déterminant

Une matrice carrée admet une inverse seulement si son déterminant n'est pas nul. Pour la taille 2, il se lit directement :

**det(A) = a11·a22 − a12·a21**

On obtient alors l'inverse en permutant a11 et a22, en changeant le signe de a12 et de a21, puis en divisant chaque coefficient par le déterminant.

Essayez avec la première ligne (1, 2) et la seconde (3, 4). Le déterminant vaut −2,00. L'inverse a pour lignes (−2 ; 1) et (1,50 ; −0,50). Un déterminant négatif ne pose aucun problème : seul zéro bloque le calcul.

### En taille 3 : la comatrice

Chaque cofacteur s'obtient en supprimant une ligne et une colonne, en calculant le petit déterminant restant et en appliquant le signe de sa position, en damier. La formule est ensuite :

A⁻¹ = transposée de la comatrice, divisée par det(A)

Prenons les lignes (1, 2, 3), (0, 1, 4) et (5, 6, 0). Le déterminant est égal à 1,00, si bien que l'inverse ne contient que des entiers : (−24, 18, 5), puis (20, −15, −4), puis (−5, 4, 1). Des coefficients aussi grands en valeur absolue surprennent souvent, alors qu'ils sont parfaitement corrects.

### Le cas diagonal

Si seuls les coefficients de la diagonale sont non nuls, tout devient immédiat. Avec 2, 4 et 5, le déterminant vaut 40,00 et l'inverse est diagonale, avec 0,50, puis 0,25, puis 0,20. Il suffit de prendre l'inverse de chaque nombre.

### Quelques réflexes de vérification

- Calculez A·A⁻¹ sur au moins une ligne.
- N'oubliez pas de transposer la comatrice.
- Avant tout, repérez des lignes proportionnelles : elles annulent le déterminant.

### Ce que l'outil ne fait pas

Il se limite aux tailles 2 et 3. Il ne calcule pas les puissances de matrices, ne multiplie pas deux matrices entre elles et n'accepte aucune lettre à la place d'un coefficient. L'inverse est affichée avec deux décimales : un tiers, par exemple, apparaît sous forme approchée. Dans une copie, conservez donc les fractions et présentez le déterminant à part, pour montrer que vous avez bien vérifié la condition d'inversibilité.
