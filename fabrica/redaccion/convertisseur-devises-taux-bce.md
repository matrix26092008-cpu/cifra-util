---
tema: calc-conversor-divisas-bce-fr
titulo: Convertir des devises avec les taux de la BCE
h1: Convertisseur de devises aux taux de référence de la BCE
titulo_seo: Convertisseur de devises aux taux de référence de la BCE
descripcion: Convertissez un montant entre deux devises avec le taux de référence de la Banque centrale européenne à la date choisie, en taux croisé via l'euro.
entradilla: Saisissez le montant, la devise de départ, celle d'arrivée et une date : le calcul s'appuie sur le taux de référence publié par la BCE.
periodo_datos: 2026-12
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Chaque jour ouvré, la Banque centrale européenne publie pour chaque devise un taux de référence exprimé par rapport à l'euro. C'est la base de ce convertisseur : un repère officiel et comparable d'un jour à l'autre, différent du cours affiché au guichet d'une banque.

### Pourquoi l'on passe par l'euro

Les taux de la BCE sont toujours « unités de la devise pour 1 euro ». Il n'existe donc pas de taux direct entre la livre et le yen, par exemple. L'outil procède en deux temps : il ramène le montant en euros en divisant par le taux de départ, puis il multiplie par le taux d'arrivée. L'euro vaut toujours 1.

### Quelques calculs réels

- **100 EUR en USD** le 21 décembre 2026 : taux de 1,07, résultat **107,07**.
- **100 USD en EUR** le même jour : **93,40 euros**.
- **250 GBP en JPY** avec les taux de la mi-décembre : 298,87 euros intermédiaires, puis **51 665,91 JPY**.
- **50 000 JPY en CHF** avec les taux de novembre : 286,78 euros, puis **264,50 CHF**.
- **1 234,56 AUD en CAD** : 747,45 euros au passage et **1 153,39 CAD**.
- **500 CHF en EUR** sans date : avec le taux le plus récent, **538,97 €**.

### Ce que contient le résultat

Outre le montant converti, vous voyez le montant en euros, les deux taux utilisés, la date effective du taux et le taux direct entre les deux devises. Si vous choisissez la même devise au départ et à l'arrivée, comme 1 000 USD en USD, vous retrouvez la même somme et un taux de 1.

### Petits et gros montants

L'outil accepte des sommes allant du centime au million. Avec 0,01 SEK en NOK, le résultat reste 0,01 ; avec un million de roupies indiennes en wons sud-coréens, on obtient 14 158 707,27 KRW, en passant par 9 386,08 euros.

### Ce qu'il n'est pas

Le résultat est **indicatif** : banques, bureaux de change et cartes appliquent leurs propres taux et commissions, de sorte que ce que vous paierez ou recevrez sera différent. Si aucun taux n'est publié à la date choisie, le dernier disponible est utilisé. Les taux sont arrondis à l'affichage, mais le calcul interne garde plus de précision.

Utilisez-le pour comparer des devis, vérifier une facture en devise ou estimer un budget de voyage.
