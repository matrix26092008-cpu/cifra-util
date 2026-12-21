---
tema: calc-sensacion-termica-viento-it
titulo: Wind chill: il freddo che senti quando tira vento
h1: Wind chill: temperatura percepita con freddo e vento
titulo_seo: Wind chill: calcolo della temperatura percepita col vento
descripcion: Calcola il wind chill dalla temperatura dell'aria in °C e dalla velocità del vento in km/h, con la formula del servizio meteorologico statunitense.
entradilla: Scrivi temperatura e velocità del vento: lo strumento stima quanto freddo si sente sulla pelle e di quanti gradi si discosta dal termometro.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Stesso termometro, due sensazioni diverse: ferma l'aria fredda scorre sulla pelle senza troppi danni, ma con il vento porta via calore molto più in fretta. Il wind chill misura questo scarto e lo esprime come una temperatura equivalente, utile per scegliere come vestirsi prima di una camminata sulla neve o di una giornata in barca.

### Dati richiesti

Due soli campi: temperatura in gradi Celsius e velocità del vento in chilometri orari. Dietro le quinte lo strumento passa a °F e mph, applica la formula del NWS e rende il risultato in °C, insieme alla differenza rispetto alla temperatura che hai inserito e al valore in °F.

### Formula

L'espressione mette in relazione la temperatura con la velocità del vento elevata a 0,16, attraverso coefficienti fissi. È definita soltanto per temperature fino a 50 °F e per venti superiori a 3 mph: fuori da questi limiti la stima non va considerata attendibile.

### Esempio con -10 °C

Con **-10 °C e vento a 30 km/h** la temperatura percepita è **-19,49 °C**: **9,49 gradi** meno del termometro, ovvero -3,09 °F.

### Altri confronti

- 0 °C e 10 km/h: -3,3 °C percepiti.
- 5 °C e 20 km/h: 1,08 °C.
- 10 °C e 5 km/h: 9,77 °C, appena 0,23 gradi in meno.
- -20 °C e 50 km/h: -35,37 °C, con uno scarto di 15,37 gradi.
- -30 °C e 15 km/h: -41,37 °C.
- -50 °C e 80 km/h: -80,79 °C, il caso più estremo dei nostri controlli.

### Che cosa non include

Il wind chill considera il vento come misurato a circa 10 metri di altezza e non tiene conto di sole, umidità, abbigliamento o attività fisica. Tra i palazzi di una città o su una cresta il vento che senti può essere molto diverso da quello del bollettino. Perciò il valore serve a confrontare condizioni, non a stabilire una soglia di sicurezza.

Se esci con temperature rigide, vestiti a strati, proteggi mani, orecchie e viso e controlla le indicazioni delle autorità locali. Lo strumento aiuta a capire il rischio, la prudenza lo riduce.
