---
tema: calc-valor-futuro-aportaciones-fr
titulo: Épargne régulière : capital final avec intérêts composés
h1: Simulateur d'épargne avec versements réguliers et intérêts
titulo_seo: Simulateur d'épargne : versements réguliers et intérêts
descripcion: Calculez le capital final d'une épargne avec capital de départ, versements réguliers, intérêts composés, en début ou en fin de période, et durée choisie.
entradilla: Indiquez votre capital, vos versements, leur rythme, la durée et le taux. Vous obtenez le capital final, la somme versée et la part des intérêts.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Mettre un peu de côté chaque mois, chaque trimestre ou chaque année : le résultat final dépend du rythme, de la durée et du taux. Ce simulateur calcule le **capital final** d'un capital de départ complété par des **versements réguliers**, avec des intérêts composés à la même fréquence.

### Ce que vous renseignez

- Le **capital de départ**, éventuellement nul.
- Le **montant de chaque versement**.
- La **fréquence** : annuelle, semestrielle, trimestrielle ou mensuelle.
- Le **taux annuel** en pourcentage et la **durée** en années.
- Le **moment** du versement : en début ou en fin de période.

### La formule

Notons m le nombre de versements par an, i = t / (100 · m) le taux par période et N = m · années. Pour des versements en fin de période :

**capital final = C · (1 + i)^N + V · ((1 + i)^N − 1) / i**

En début de période, la part des versements est multipliée par (1 + i). Si i vaut 0, la formule se réduit à C + V · N. La base est celle du programme de mathématiques de terminale professionnelle (calculs commerciaux et financiers) : cn = c0 (1 + t)^n. La Banque de France rappelle, dans ses ressources pédagogiques, que les intérêts composés s'ajoutent au capital et produisent eux-mêmes des intérêts.

### Cas chiffrés

- **Sans intérêts** : 100 € par mois pendant 10 ans donnent 12 000 €, soit exactement la somme versée.
- **1 200 € par an à 5 %**, 10 ans, en fin de période : 15 093,47 €. Vous avez versé 12 000 € et les intérêts rapportent 3 093,47 €.
- **1 000 € au départ et 100 € par mois à 6 %**, 5 ans : 8 325,85 € en fin de période, dont 1 325,85 € d'intérêts.
- **Le même plan en début de période** : 8 360,74 €, soit 1 360,74 € d'intérêts. Chaque versement travaille un mois de plus.
- **5 000 € et 500 € par trimestre à 3,5 %**, 20 ans : 67 617,05 €, pour 45 000 € versés et 22 617,05 € d'intérêts.
- **2 000 € par semestre à 4 %**, 8 ans, en début de période : 38 024,14 €, avec 32 000 € versés et 6 024,14 € d'intérêts.

### Limites

- Le taux est supposé constant pendant toute la durée.
- Impôts, frais et inflation ne sont pas pris en compte.
- Les produits d'épargne réels peuvent créditer leurs intérêts selon d'autres règles.
- Il s'agit d'un calcul à partir de vos hypothèses, pas d'une prévision de rendement.
