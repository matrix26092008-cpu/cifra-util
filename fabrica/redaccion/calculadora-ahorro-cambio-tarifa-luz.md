---
tema: calc-ahorro-cambio-tarifa-luz
titulo: Cuánto ahorras al cambiar de tarifa de luz y en cuánto tiempo
h1: Calculadora de ahorro al cambiar de tarifa de luz
titulo_seo: Calculadora de ahorro al cambiar de tarifa de la luz
descripcion: Compara tu tarifa de electricidad actual con otra a partir de la potencia, el consumo anual y los precios, y calcula el ahorro anual, el mensual y el neto.
entradilla: Escribe tu potencia, tu consumo anual y los precios de potencia y energía de las dos tarifas: verás el ahorro anual, el mensual y lo que tardas en cubrir una penalización.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Una oferta que baja el precio del kilovatio hora no siempre te sale más barata: si a cambio sube el término de potencia, o si te cobran una penalización por irte, el balance cambia. Esta calculadora pone las dos tarifas una frente a otra con tus propios datos de consumo.

### Qué datos necesitas

- **Potencia contratada**, en kW.
- **Consumo anual**, en kWh.
- Para cada tarifa, el **precio del término de potencia** (€/kW y día) y el **precio del término de energía** (€/kWh), tal como figuran en tu factura o en la oferta.
- Una **penalización** por cambio, en euros, si la hay; puedes dejarla en cero.

Los precios los escribes tú: la herramienta no consulta ofertas ni sabe qué comercializadora te conviene.

### Cómo se calcula

El coste anual de cada tarifa es P · p_pot · 365 + E · p_ene, donde P es la potencia, p_pot el precio de la potencia por día, E el consumo anual y p_ene el precio de la energía. Es la misma estructura de facturación que describe la Circular 3/2020 de la CNMC: potencia contratada por su precio, prorrateada por días, más energía consumida por su precio.

El ahorro anual es el coste actual menos el coste nuevo. El ahorro neto resta la penalización. Los meses para recuperar la penalización se obtienen dividiendo la penalización entre el ahorro de un mes, es decir, entre el ahorro anual dividido por 12.

### Ejemplo resuelto

Potencia de 4,6 kW y consumo de 3000 kWh al año. Tu tarifa actual cobra 0,10 € por kW y día y 0,15 € por kWh; la nueva, 0,09 € y 0,12 €. El coste actual es de 617,90 € y el nuevo de 511,11 €: ahorras 106,79 € al año, unos 8,90 € al mes, un 17,28 %.

Si la nueva tarifa trae una penalización de 60 €, el ahorro neto del primer año baja a 46,79 € y tardas 6,74 meses en recuperarla.

### Cuando el cambio no compensa

Con 5,75 kW y 4200 kWh, pasar de 0,07 € a 0,09 € de potencia y de 0,12 € a 0,13 € de energía encarece la factura: el coste pasa de 650,91 € a 734,89 € y el resultado es de −83,97 €. Un precio de energía menor no basta si la potencia sube.

### Límites

- Solo cuenta potencia y energía; no incluye impuestos, alquiler de contador ni otros conceptos de la factura.
- Usa un único precio de energía, sin tramos horarios.
- Supone que tu consumo del próximo año será igual al que indicas.
- Las ofertas cambian: revisa las condiciones antes de decidir.
