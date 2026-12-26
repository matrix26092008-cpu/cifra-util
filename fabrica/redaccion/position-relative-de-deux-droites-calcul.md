---
tema: calc-posicion-relativa-rectas-fr
titulo: Droites sécantes, parallèles ou confondues : la méthode
h1: Position relative de deux droites : calcul, intersection et angle
titulo_seo: Position relative de deux droites : calcul et angle
descripcion: Déterminez si deux droites du plan sont sécantes, parallèles ou confondues à partir de leurs équations cartésiennes, avec point d’intersection et angle.
entradilla: Saisissez les coefficients des équations ax + by + c = 0. Le calcul indique la position des deux droites et, si elles se coupent, où et sous quel angle.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

En seconde, on apprend à étudier deux droites à partir de leurs équations. La question se règle en un seul calcul, complété parfois par une vérification de proportionnalité.

### Le déterminant des vecteurs directeurs

Pour les droites a₁x + b₁y + c₁ = 0 et a₂x + b₂y + c₂ = 0, on calcule **det = a₁b₂ − a₂b₁**.

- Si det est différent de zéro, les droites sont **sécantes**.
- Si det vaut zéro, elles sont **parallèles** ou **confondues**.

Dans le second cas, comparez les constantes. Quand une équation s’obtient en multipliant l’autre par un même nombre, terme constant compris, les deux écritures désignent une seule droite.

### Exemple détaillé

Prenons 2x − y − 1 = 0 et x + y − 5 = 0.

Le déterminant vaut 3 : les droites se coupent. Les coordonnées du point commun sont données par x = (b₁c₂ − b₂c₁)/det et y = (a₂c₁ − a₁c₂)/det, ce qui conduit à x = 2 et y = 3.

Vous pouvez le contrôler de tête : 2 × 2 − 3 − 1 donne bien zéro, tout comme 2 + 3 − 5.

L’angle entre les deux droites se déduit de tan θ = |det|/|a₁a₂ + b₁b₂|. Ici, on obtient environ 71,57°.

### Quand l’angle est droit

Si la somme a₁a₂ + b₁b₂ est nulle, les droites sont perpendiculaires. Le quotient ne peut plus être formé, mais la réponse est immédiate : 90°. C’est le cas pour x = 4, écrit x − 4 = 0, et la droite y + 1 = 0, qui se rencontrent au point (4 ; −1).

### Deux situations sans intersection unique

Avec x + 2y − 4 = 0 et 2x + 4y + 6 = 0, le déterminant est nul et les constantes ne suivent pas la proportion des autres coefficients : les droites sont strictement parallèles. Avec x − 3y + 2 = 0 et −2x + 6y − 4 = 0, tout est multiplié par −2, elles sont confondues.

### Précautions de saisie

Une équation réduite y = mx + p doit d’abord être réécrite sous forme cartésienne, en surveillant les signes. Les coefficients a et b d’une même droite ne peuvent pas être tous deux nuls. L’outil reste dans le plan : la position relative de droites de l’espace, qui peuvent n’être ni parallèles ni sécantes, demande une autre démarche. Enfin, des coefficients arrondis peuvent faire basculer un cas presque parallèle vers un déterminant exactement nul.
