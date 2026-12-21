---
tema: calc-conversor-potencia-it
titulo: Da kW a CV e hp: la potenza di un motore in ogni unità
h1: Convertitore di kW, CV e hp per la potenza dei motori
titulo_seo: Convertitore kW, CV e hp: potenza con valori esatti
descripcion: Converti una potenza tra watt, chilowatt, cavalli vapore (CV), hp meccanici ed elettrici con la definizione esatta di ogni cavallo e con esempi svolti.
entradilla: Inserisci una potenza, scegli l'unità di partenza e quella di arrivo: vedrai lo stesso valore in watt, chilowatt, CV e nei due tipi di hp.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Nel libretto di un'auto trovi chilowatt e CV, in un catalogo americano trovi hp, e un motore elettrico può riportare entrambi. I numeri non coincidono perché esistono più «cavalli». Il convertitore riporta tutto al watt e ti mostra insieme tutte le equivalenze.

### I tre cavalli e il chilowatt

- **Cavallo vapore metrico (CV)**: 75 kgf·m/s, cioè circa 735,5 W.
- **Horsepower meccanico (hp)**: 550 ft·lbf/s, circa 745,7 W.
- **Horsepower elettrico**: 746 W.
- **Chilowatt**: 1000 W.

Il watt, pari a un joule al secondo, è l'unità SI di potenza nell'opuscolo del BIPM; per i cavalli i valori di riferimento stanno nell'appendice B.8 della guida NIST SP 811.

### Il calcolo

Il valore inserito si moltiplica per i watt della sua unità e si divide per quelli dell'unità di arrivo, senza arrotondamenti intermedi.

### Esempi svolti

- **100 kW** corrispondono a 135,96 CV, 134,10 hp o 134,05 hp elettrici, e a 100.000 W.
- **150 CV** valgono 110,32 kW (110.324,81 W), 147,95 hp e 147,89 hp elettrici.
- **1 hp meccanico** vale 745,70 W, 0,75 kW e 1,01 CV.
- **1 CV** vale 735,50 W, 0,74 kW e 0,99 hp.
- **1 hp elettrico** vale 746,00 W.
- **1500 W** sono 1,50 kW, 2,04 CV e 2,01 hp.
- **0 W** dà 0 in ogni unità.

### Perché conta la definizione

Tra CV e hp la differenza è di circa l'uno per cento. Sembra poco, ma una scheda tecnica con 150 CV indica un po' meno di 150 hp, perché 1 CV equivale a 0,99 hp. Se un testo parla solo di «cavalli», verifica quale definizione usa prima di confrontarlo con un altro.

### Limiti

- Si vedono due decimali, quindi valori piccolissimi possono comparire come 0,00.
- Le potenze negative non sono accettate.
- La potenza al motore e quella alle ruote sono diverse: lo strumento non considera le perdite di trasmissione.
- Condizioni di misura come altitudine o carburante restano fuori dal suo campo.
