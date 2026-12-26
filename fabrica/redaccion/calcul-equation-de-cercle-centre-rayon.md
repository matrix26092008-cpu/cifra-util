---
tema: calc-ecuacion-circunferencia-fr
titulo: Passer d'une écriture du cercle à l'autre
h1: Équation de cercle : trouver le centre et le rayon
titulo_seo: Équation d’un cercle : centre, rayon, forme développée
descripcion: Écrivez l'équation d'un cercle à partir de son centre et de son rayon, ou retrouvez ces deux éléments depuis la forme développée x² + y² + Dx + Ey + F = 0.
entradilla: Selon l'énoncé, partez du centre et du rayon ou des coefficients D, E et F. L'outil donne l'autre écriture et signale les équations qui ne sont pas des cercles.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un cercle est l'ensemble des points situés à une même distance r d'un centre de coordonnées (h ; k). En traduisant cette définition avec la distance entre deux points, on obtient :

**(x − h)² + (y − k)² = r²**

### Du centre vers la forme développée

Prenez le centre (2 ; −3) et le rayon 5. L'équation s'écrit (x − 2)² + (y + 3)² = 25. En développant les deux carrés et en ramenant tout dans le premier membre, il vient :

x² + y² − 4x + 6y − 12 = 0

On lit donc D = −4, E = 6 et F = −12.

### Le chemin inverse

À partir de la forme développée, deux formules évitent de compléter les carrés à la main : h = −D/2 et k = −E/2, puis r = √(h² + k² − F).

Essayez avec x² + y² + 2x − 8y + 8 = 0. Le centre est (−1 ; 4) et le rayon vaut 3,00. En classe, la rédaction attendue passe souvent par la complétion du carré : regroupez les termes en x, puis ceux en y, et ajoutez la même quantité des deux côtés.

### Le signe sous la racine

Le nombre h² + k² − F décide de la nature de l'ensemble.

- Strictement positif : il s'agit bien d'un cercle.
- Nul : l'équation ne désigne qu'un seul point.
- Négatif : aucun point du plan ne convient.

Dans les deux derniers cas, l'outil refuse de fournir un rayon.

### Deux pièges fréquents

Le premier concerne les signes : (y + 3)² correspond à une ordonnée du centre égale à −3. Le second concerne le membre de droite, qui est r² et non r. Un rayon non entier est permis : avec le centre (−4 ; 1) et r = 1,5, on trouve F = 14,75.

### Ce qui sort du cadre

Les coefficients de x² et de y² doivent valoir 1. Si votre équation commence par 2x² + 2y², divisez d'abord tous les termes par 2. Une équation contenant un produit xy, ou des coefficients différents devant les carrés, ne décrit pas un cercle et ne se traite pas ici. Le rayon saisi doit être strictement positif.
