---
tema: calc-condensador-carga
titulo: Cómo se reparten carga y tensión en un condensador
h1: Calculadora de condensadores: carga, capacidad, serie y paralelo
titulo_seo: Calculadora de condensadores: carga, energía y asociación
descripcion: Halla la carga, la tensión o la capacidad de un condensador, su energía almacenada y la capacidad equivalente de varios en serie o en paralelo, con ejemplos.
entradilla: Sirve para un solo condensador o para agrupaciones: introduce lo que sabes y obtén capacidad, carga, tensión en cada elemento y energía.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

La idea de partida es corta: la capacidad mide cuánta carga acumula un condensador por cada voltio, C = Q/V. De ahí salen la carga (C por V) y la tensión (Q entre C). La energía guardada es E = ½·Q·V.

### Un solo componente

Con 100 µF conectados a 12 V, la carga es de 1200,00 µC y la energía, 7,20 mJ. Si lo que conoces es la carga, por ejemplo 660 µC en 220 µF, la tensión sale 3,00 V, con 0,99 mJ almacenados.

Vigila los prefijos. Un condensador de 470 nF son 0,47 µF, y a 5 V apenas reúne 2,35 µC. En cambio, 1 mF a 400 V acumula 400.000,00 µC y 80.000,00 mJ, cifras de otro orden que conviene no confundir por un prefijo.

### En serie: misma carga

Cuando van uno detrás de otro, todos adquieren idéntica carga y la tensión se divide entre ellos. Se suman los inversos: 1/C = Σ1/Ci.

Con 6 µF y 3 µF sobre 12 V, el conjunto equivale a **2,00 µF**. Cada uno guarda 24,00 µC; el primero soporta 4,00 V y el segundo 8,00 V. Fíjate en que la mayor tensión cae en la capacidad menor, dato decisivo al elegir la tensión nominal.

Tres piezas iguales de 100 µF a 30 V dan 33,33 µF y 10,00 V en cada una.

### En paralelo: misma tensión

Aquí las capacidades se suman sin más. Si juntas 10, 22 y 68 µF a 5 V obtienes 100,00 µF y 500,00 µC en total, repartidos en 50,00, 110,00 y 340,00 µC. El más grande se lleva la mayor parte.

### Para agrupaciones mixtas

En circuitos serie-paralelo, resuelve primero el grupo más interior, sustitúyelo por su equivalente y repite hasta quedarte con un único condensador. Después deshaz el camino para saber la tensión y la carga de cada uno.

### Lo que la herramienta da por supuesto

Se consideran componentes ideales, ya cargados y en régimen estable. No calcula cuánto tardan en cargarse, algo que depende de la resistencia del circuito, ni las fugas, la tolerancia de fabricación o la polaridad de los electrolíticos. En montajes reales en serie, esas diferencias pueden desequilibrar el reparto de tensiones, así que deja margen respecto al máximo impreso en la cápsula y descarga siempre el circuito antes de tocarlo.
