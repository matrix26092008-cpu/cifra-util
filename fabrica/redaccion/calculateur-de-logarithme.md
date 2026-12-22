---
tema: calc-logaritmo-fr
titulo: Retrouver l'exposant : logarithmes népérien, décimal et autres
h1: Calculateur de logarithme : ln, log et toute base
titulo_seo: Calculateur de logarithme : ln, log décimal et base b
descripcion: Calculez un logarithme en base 10, e, 2 ou autre : formule de changement de base, propriétés algébriques, exemple détaillé et courbe de la fonction obtenue.
entradilla: Saisissez un réel strictement positif et choisissez la base. Le logarithme s'affiche avec, en complément, le ln, le log décimal et le log binaire.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-22
---

En terminale, le logarithme népérien est présenté comme la fonction réciproque de l'exponentielle. Les autres bases suivent le même principe : log_b(x) désigne le nombre y tel que b^y = x.

### Des petits nombres aux exposants négatifs

Prenez x = 0,25 en base 2. Le calculateur renvoie -2,00 : il faut diviser 1 par 2 à deux reprises pour atteindre ce quart. Pour le même x, le logarithme népérien vaut -1,39 et le logarithme décimal -0,6.

Ces valeurs négatives n'ont rien d'anormal. Dès que la base dépasse 1, tout nombre compris entre 0 et 1 possède un logarithme négatif, et 1 marque la frontière avec un logarithme nul.

### La formule de changement de base

log_b(x) = ln(x) / ln(b)

C'est elle qui sert lorsque vous choisissez une base personnelle. Elle suppose x > 0, b > 0 et b différent de 1.

### Les propriétés algébriques

- ln(a × c) = ln(a) + ln(c)
- ln(a ÷ c) = ln(a) − ln(c)
- ln(a^n) = n × ln(a)
- ln(1) = 0 et ln(e) = 1

La troisième est la plus utile pour les inéquations du type « à partir de quel rang une suite géométrique passe-t-elle sous un seuil ? ». On applique le ln aux deux membres, puis on isole n. Attention : si la raison est comprise entre 0 et 1, son logarithme est négatif, et la division change le sens de l'inégalité.

### ln, log, lb : qui est qui ?

La notation ln désigne la base e, proche de 2,72. La touche log des calculatrices correspond à la base 10, très employée en chimie et en acoustique. La base 2 intervient en informatique, lorsqu'on compte des doublements.

### Ce que l'outil ne fait pas

Il se limite aux réels. Pour zéro ou un nombre négatif, le logarithme n'existe pas et un message vous demande de corriger la saisie. Il donne une valeur décimale arrondie, et non l'écriture exacte sous forme de ln que votre professeur peut attendre sur une copie. Il ne résout pas non plus l'équation à votre place : posez-la, transformez-la, puis servez-vous de la page pour la valeur numérique. La courbe affichée place votre point et montre d'un coup d'œil si la fonction croît ou décroît.
