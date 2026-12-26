---
tema: calc-ecuacion-exponencial-fr
titulo: Faire descendre l’inconnue de l’exposant grâce au logarithme
h1: Équation exponentielle : résolution avec le logarithme népérien
titulo_seo: Équation exponentielle : la résoudre avec le logarithme
descripcion: Résolvez a·b^(kx) + c = d pas à pas : isolez la puissance, vérifiez son signe, puis utilisez le logarithme népérien pour obtenir la valeur de x.
entradilla: Indiquez les coefficients et la base ; le calculateur isole la puissance et dit s’il existe une solution réelle.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Lorsque x se cache dans un exposant, aucune addition ni division ne permet de l’atteindre directement. Le logarithme joue ce rôle, à condition de préparer l’équation a·b^(k·x) + c = d.

### La méthode en trois gestes

1. Retrancher c des deux membres.
2. Diviser par a, ce qui donne b^(k·x) = q avec q = (d − c)/a.
3. Si q est strictement positif, appliquer ln : k·x·ln b = ln q, d’où x = ln q / (k·ln b).

L’étape du signe ne se saute pas. Une puissance de base positive ne peut valoir ni zéro ni un nombre négatif.

### Un exemple complet

Prenons 3·2^x + 1 = 25. On obtient 2^x = 8, et comme 8 est la troisième puissance de 2, x = 3. Avec 5·10^(2x) = 50 000, la puissance isolée vaut 10 000 ; l’exposant 2x est égal à 4 et la solution est 2.

### Quand la réponse n’est pas entière

Pour e^x = 10, x = ln 10, soit environ 2,30. Pour 2^x = 10, le quotient des logarithmes donne environ 3,32. Gardez l’écriture exacte avec ln dans la rédaction et n’arrondissez qu’à la dernière ligne.

### Base inférieure à un, coefficients négatifs

L’équation 2·0,5^x = 16 conduit à 0,5^x = 8, puis à x = -3 : une base comprise entre 0 et 1 fait décroître la puissance, d’où cette solution négative. Autre cas, -2·3^(-x) + 20 = 2. La puissance vaut 9, donc -x = 2 et x = -2. Les signes de a et de k n’empêchent rien tant que q reste positif.

### Les cas sans solution

Dans 4·3^x + 7 = 7, on arrive à 3^x = 0. Dans 2·5^x + 10 = 4, à 5^x = -3. Ni l’une ni l’autre n’admet de solution réelle. À l’opposé, 6·4^(3x) = 6 donne une puissance égale à 1, obtenue pour x = 0.

### Ce que l’outil ne fait pas

Il traite une seule exponentielle, avec une inconnue présente à un seul endroit. Les équations qui mêlent deux bases différentes, une exponentielle et un polynôme, ou qui demandent un changement de variable du second degré, relèvent d’une autre démarche. Les inéquations ne sont pas prises en charge non plus : leur sens peut s’inverser selon le signe de ln b.
