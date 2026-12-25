---
tema: calc-conversor-caudal-fr
titulo: Passer des m³/h aux L/s sans se tromper de facteur
h1: Convertisseur de débit : m³/h, litres par seconde et gallons
titulo_seo: Convertisseur de débit m³/h en L/s, L/min et gallons/min
descripcion: Convertissez un débit entre m³/h, L/s, L/min, m³/s, gallons américains ou impériaux par minute et pieds cubes par minute, avec des exemples expliqués.
entradilla: Une pompe est souvent donnée en m³/h alors que le calcul demande des litres par seconde. Ce convertisseur fait le lien entre les unités usuelles.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Un débit volumique exprime un volume écoulé pendant une durée. Changer d’unité, c’est donc modifier à la fois la mesure du volume et celle du temps, ce qui explique les confusions fréquentes entre les deux.

### Le principe du calcul

Chaque unité est d’abord traduite en m³/s, l’unité de base. La valeur d’arrivée est égale à la valeur de départ multipliée par le facteur de l’unité d’origine, puis divisée par celui de l’unité visée. Les facteurs des gallons et du pied cube proviennent du guide du NIST.

### De 36 m³/h aux litres

Partons d’un débit de 36 m³/h. Une heure compte 3600 secondes et un mètre cube vaut 1000 litres : le résultat est de **10 L/s**, soit 600 L/min, ou encore 0,01 m³/s.

Cette ligne sert de point de repère : un débit dix fois plus faible ou plus fort en m³/h se traduit par le même facteur dix sur la valeur en L/s, puisque la conversion est proportionnelle.

### Deux gallons différents

Le gallon américain et le gallon impérial n’ont pas la même contenance, et une fiche technique écrite en « gpm » ne précise pas toujours lequel elle emploie.

- Un gallon américain par minute représente 3,79 L/min.
- Un gallon impérial par minute en représente 4,55, soit 1,2 gallon américain par minute.

Vérifiez l’origine du matériel avant de choisir : l’écart se répercute sur tout le dimensionnement.

### Pieds cubes par minute

L’unité cfm apparaît surtout pour la ventilation sur du matériel anglo-saxon. Un pied cube par minute correspond à 0,47 L/s, c’est-à-dire 1,7 m³/h.

### Ce qui n’est pas pris en compte

Le convertisseur traite des volumes, jamais des masses. Pour obtenir des kilogrammes par seconde, il faudrait connaître la masse volumique du fluide. Avec un gaz, cette masse volumique dépend fortement de la pression et de la température, si bien que deux débits identiques en volume peuvent transporter des quantités de matière différentes.

Il ne calcule pas non plus la vitesse dans une canalisation, qui suppose de connaître la section de passage. Enfin, les résultats sont arrondis : un très petit débit exprimé en m³/s peut s’afficher avec peu de chiffres significatifs, et mieux vaut alors lire la valeur en litres.
