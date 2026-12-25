---
tema: calc-transformateur-fr
titulo: Spires, tensions et courants d'un transformateur monophasé
h1: Rapport de transformation : calcul d'un transformateur idéal
titulo_seo: Rapport de transformation d'un transformateur : calcul
descripcion: Calculez la tension secondaire ou le nombre de spires d'un transformateur idéal, le courant primaire et la puissance, avec exemples abaisseur et élévateur.
entradilla: À partir de la tension primaire et des enroulements, trouvez la sortie du transformateur, ou le nombre de spires secondaires pour une tension voulue.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Deux bobinages autour d'un même circuit magnétique suffisent à changer une tension alternative. Tout se joue sur la proportion entre le nombre de spires du primaire, Np, et celui du secondaire, Ns.

### La règle des spires

Pour un appareil idéal, Vp / Vs = Np / Ns. S'il y a moins de spires en sortie, la tension baisse : on parle d'abaisseur. S'il y en a davantage, elle monte et le transformateur est élévateur. À nombre égal, la sortie reproduit l'entrée, avec une simple isolation entre les deux circuits.

La puissance se conserve, Vp · Ip = Vs · Is. Le courant évolue donc à l'inverse de la tension.

### Un abaisseur branché sur 230 V

Prenez 1 000 spires au primaire et 50 au secondaire, avec 2 A demandés par la charge. La tension de sortie est de **11,50 V** et la puissance transmise de 23,00 W. Côté réseau, il ne circule que 0,10 A.

### Un montage élévateur

Avec 12 V en entrée, 100 spires et 2 000 spires, on obtient 240,00 V. Pour fournir 0,5 A au secondaire, le primaire doit pourtant absorber 10,00 A sous sa faible tension, soit 120,00 W des deux côtés. Gagner des volts ne crée aucune énergie.

### Chercher le nombre de spires

Le second mode part de la tension souhaitée. Pour passer de 230 V à 12 V avec 920 spires au primaire, il en faut 48,00 au secondaire. Le résultat n'est pas toujours entier : viser 9 V avec 1 000 spires primaires donne 39,13. Il faut alors bobiner un nombre rond et recalculer la tension réellement obtenue.

### À grande échelle

La même relation décrit une chute de 20 000 V à 400,00 V avec 5 000 et 100 spires. Un courant secondaire de 100 A correspond alors à 2,00 A au primaire et à 40 000,00 W.

### Les limites de l'idéal

Aucun appareil réel n'a un rendement parfait : le cuivre chauffe, le fer dissipe une partie de l'énergie et la tension baisse quand la charge augmente. Pour mesurer le rapport réel, on relève les deux tensions à vide ; le rendement, lui, demande les puissances d'entrée et de sortie en charge.

Enfin, un transformateur ne fonctionne pas en continu. Sans variation du flux magnétique, rien n'est induit au secondaire, et le bobinage primaire risque de surchauffer. Ce calcul ne dimensionne ni le noyau ni la section des fils.
