---
tema: calc-vectores-fr
titulo: Vecteurs en 2D et 3D : somme, longueurs et angle en un calcul
h1: Calculatrice de vecteurs : produit scalaire, norme et angle
titulo_seo: Calculatrice de vecteurs : produit scalaire et angle 3D
descripcion: Saisissez les coordonnées de deux vecteurs du plan ou de l'espace : somme, normes, produit scalaire, angle et test d'orthogonalité avec exemples.
entradilla: Deux ou trois coordonnées par vecteur suffisent pour obtenir leur somme, leurs normes, leur produit scalaire et l'angle qu'ils forment.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Les quatre opérations

En repère orthonormé, tout se lit sur les coordonnées :

- **somme** : on additionne composante par composante ;
- **norme** : racine carrée de la somme des carrés ;
- **produit scalaire** : somme des produits des coordonnées de même rang ;
- **angle** : cos θ = a·b / (|a|·|b|).

Le produit scalaire est un nombre, pas un vecteur.

### Un exemple dans l'espace

Avec a = (1 ; 2 ; 3) et b = (4 ; 5 ; 6), la somme est (5 ; 7 ; 9). Le produit scalaire vaut 1×4 + 2×5 + 3×6 = **32,00**. Les normes sont 3,74 et 8,77, celle de la somme 12,45. L'angle obtenu, **12,93°**, montre que les deux flèches pointent presque dans la même direction.

On remarque que la norme de la somme est légèrement inférieure à 3,74 + 8,77 : l'égalité n'aurait lieu que pour des vecteurs colinéaires de même sens.

### Orthogonalité et signe

Le signe du produit scalaire renseigne immédiatement sur l'angle. Positif, l'angle est aigu ; négatif, il est obtus ; nul avec deux vecteurs non nuls, les vecteurs sont **orthogonaux**.

- (2 ; -2 ; 1) et (1 ; 2 ; 2) donnent 0,00 : angle de 90,00°, et chacun mesure 3,00.
- (2 ; 0) et (-5 ; 0) donnent -10,00 : ils sont opposés, à 180,00°.
- (1 ; 0) et (1 ; 1), complétés par une troisième coordonnée nulle, forment un angle de 45,00°.

### Cas où l'angle n'existe pas

Le vecteur nul a une norme égale à 0 : son produit scalaire avec tout autre vecteur vaut 0,00, mais diviser par sa norme est impossible, et aucun angle ne peut être défini. Ne concluez donc pas à une perpendicularité dans ce cas.

Les résultats sont arrondis à deux décimales. Un angle affiché à 90,00° avec des coordonnées décimales peut cacher un très petit écart : pour démontrer une orthogonalité, vérifiez que le produit scalaire exact est nul. La calculatrice ne fournit pas le produit vectoriel et suppose un repère orthonormé ; dans une base quelconque, les formules par coordonnées ne sont plus valables.
