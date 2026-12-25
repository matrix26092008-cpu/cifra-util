---
tema: calc-conversor-velocidad-angular-fr
titulo: Exprimer une rotation en tr/min, rad/s ou hertz
h1: Convertisseur tr/min en rad/s, degrés par seconde et Hz
titulo_seo: Convertisseur tr/min en rad/s : vitesse de rotation et Hz
descripcion: Convertissez une vitesse de rotation entre tours par minute, radians par seconde, degrés par seconde et hertz, en conservant le sens grâce au signe.
entradilla: La plaque d’un moteur parle en tours par minute, les formules de mécanique en radians par seconde. Voici le passage de l’un à l’autre.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Une même rotation se décrit de plusieurs façons selon le métier. L’atelier compte les tours, le cours de physique mesure des angles, l’électronique raisonne en fréquence.

### La règle de passage

Tout s’exprime d’abord en tours par seconde. On obtient les tr/min en multipliant par 60, les rad/s en multipliant par 2π, les degrés par seconde en multipliant par 360. Le hertz, lui, se confond ici avec le tour par seconde.

En combinant les deux premières relations, on retrouve la formule connue ω = 2π·N/60, où N est en tours par minute.

### Exemple : un arbre à 3 000 tr/min

À ce régime, l’arbre effectue 50 tours chaque seconde, donc 50,00 Hz. Sa vitesse angulaire vaut **314,16 rad/s**, ce qui représente 18 000 degrés par seconde.

Dans un exercice de mécanique écrit avec ω en radians par seconde, c’est donc ce nombre qu’il faut reporter, et non les 3 000 tours par minute lus sur la fiche.

### Dans l’autre sens

Un capteur indique 1 rad/s ? Cela ne fait que 9,55 tr/min, ou 57,30 °/s. Une platine qui avance de 90 degrés par seconde tourne à 15 tr/min, soit 0,25 Hz et environ 1,57 rad/s.

### Le rôle du signe

Une valeur négative est acceptée et conservée. Elle sert à indiquer le sens opposé à celui que vous avez pris comme référence. Ainsi, −45 tr/min correspondent à −270 °/s et à peu près −4,71 rad/s.

### Hertz et rad/s ne sont pas synonymes

Les deux sont parfois écrits « par seconde », ce qui entretient la confusion. Un hertz désigne un cycle complet par seconde, tandis qu’un radian n’est qu’une fraction de tour : à 1 Hz correspondent 2π rad/s, environ 6,28.

L’outil change uniquement d’unité. Il ne dit rien du régime qu’une machine, une roue ou un roulement peut supporter, et il ne calcule pas la vitesse linéaire au bord d’un disque, qui dépend en plus du rayon.
