---
tema: calc-tasa-variacion-media-fr
titulo: La pente d’une sécante, avant de parler de dérivée
h1: Calculatrice de taux de variation et de droite sécante
titulo_seo: Taux de variation : calculatrice et équation de sécante
descripcion: Calculez le taux de variation d’un polynôme entre deux abscisses et l’équation de la sécante correspondante, avec les images f(x₁) et f(x₂) et les écarts.
entradilla: Entrez les coefficients de votre polynôme puis les deux abscisses pour obtenir la pente moyenne sur l’intervalle.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

En classe de première, le nombre dérivé se construit à partir d’un quotient très concret : la variation de f rapportée à celle de x. C’est ce quotient que l’on évalue ici.

### Définition

τ = (f(x₂) − f(x₁)) / (x₂ − x₁)

Il s’agit du coefficient directeur de la droite passant par les points de la courbe d’abscisses x₁ et x₂. Son équation réduite s’écrit y = τ·x + f(x₁) − τ·x₁.

### Application à une fonction cube

Soit f(x) = x³, que l’on saisit « 1 0 0 0 », entre x₁ = 2 et x₂ = −1.

- Les images sont f(2) = 8 et f(−1) = −1.
- L’écart des abscisses vaut −3, donc un nombre négatif.
- Le quotient donne **τ = 3,00**.
- L’ordonnée à l’origine est 2, d’où la sécante y = 3x + 2.

Remarquez que les abscisses sont données « à l’envers » sans conséquence : numérateur et dénominateur changent de signe ensemble.

### Trois lectures à retenir

- Pour une fonction affine, le taux ne dépend pas de l’intervalle choisi : avec f(x) = 2x − 5 entre −1 et 4, on retrouve la pente 2.
- Pour une fonction constante égale à 7, il est nul et la sécante se confond avec la droite y = 7.
- Pour f(x) = 0,5x² + 1 entre 2 et 6, les images 3 et 19 conduisent à un taux de 4,00.

### Saisie et limites

Rangez les coefficients du degré le plus élevé au terme constant, en écrivant un zéro pour chaque puissance absente. Le degré maximal est 6. Les deux abscisses doivent différer, sinon le dénominateur s’annule.

Le résultat résume le comportement sur tout l’intervalle et peut masquer des montées suivies de descentes. Il ne remplace pas le nombre dérivé, que l’on obtient en faisant tendre x₂ vers x₁. Seuls les polynômes sont pris en charge.
