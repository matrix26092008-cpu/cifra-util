---
tema: calc-regresion-lineal-fr
titulo: Ajuster une droite à un nuage de points et juger le lien
h1: Régression linéaire : droite des moindres carrés et corrélation
titulo_seo: Calculatrice de régression linéaire et de corrélation
descripcion: Entrez vos couples (x, y) pour obtenir la droite des moindres carrés, le coefficient de corrélation r, son carré et une estimation de y pour un x choisi.
entradilla: Pente, ordonnée à l'origine, coefficient de corrélation et estimation à partir d'une série à deux variables.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Ce que calcule l'outil

Parmi toutes les droites y = a + b·x, la méthode des moindres carrés retient celle qui rend minimale la somme des carrés des écarts verticaux aux points. La pente vaut **b = Sxy / Sxx** et l'ordonnée à l'origine **a = ȳ − b·x̄** ; la droite passe donc par le point moyen. Le coefficient **r = Sxy / √(Sxx·Syy)** mesure la qualité de l'alignement, entre -1 et 1.

### Exemple pas à pas

Saisissez les couples (1 ; 2), (2 ; 4), (3 ; 5), (4 ; 4) et (5 ; 5).

- pente : **0,60** ;
- ordonnée à l'origine : 2,20 ;
- r = 0,77 et r² = 0,60 ;
- estimation pour x = 6 : 5,80.

La tendance est croissante, mais les points restent assez dispersés autour de la droite.

### Lire r sans se tromper

Des points parfaitement alignés et montants donnent r = 1,00 ; s'ils descendent, comme (1 ; 10), (2 ; 8), (3 ; 6), (4 ; 4), on obtient une pente de -2,00 et r = -1,00.

Un r nul ne signifie pas absence de relation. Les points (-1 ; 1), (0 ; 0), (1 ; 1) dessinent une forme en V : la pente est 0,00 alors que y dépend clairement de x. Tracez toujours le nuage avant de conclure.

À l'inverse, un r élevé ne garantit pas un bon modèle. Pour les carrés 1, 4, 9 et 16 associés à x de 1 à 4, r atteint 0,98, pourtant la relation est courbe ; la droite prévoit 20,00 pour x = 5 au lieu de 25.

### Précautions

Si toutes les valeurs de y sont égales, la droite est horizontale mais r n'est pas défini, faute de dispersion. Si tous les x sont identiques, aucune pente ne peut être calculée.

Les estimations hors de l'intervalle observé relèvent de l'extrapolation et deviennent vite hasardeuses. Un seul point atypique peut déplacer fortement la droite. Enfin, une corrélation, même forte, ne prouve pas qu'une variable cause l'autre : un troisième facteur peut les faire varier ensemble.
