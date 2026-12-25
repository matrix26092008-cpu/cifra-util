---
tema: calc-conversor-caudal
titulo: Del catálogo de la bomba a las unidades de tu plano
h1: Conversor de caudal: m³/h, L/s, L/min y gpm
titulo_seo: Conversor de caudal: de m³/h a L/s, L/min y galones gpm
descripcion: Pasa un caudal entre m³/s, m³/h, litros por segundo o por minuto, galones estadounidenses o imperiales y pies cúbicos por minuto, con ejemplos claros.
entradilla: Una ficha técnica en gpm, un proyecto en litros por segundo y un contador en metros cúbicos por hora pueden hablar del mismo caudal.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

### La cuenta por dentro

Cada unidad tiene un valor fijo en metros cúbicos por segundo. El conversor lleva tu dato a esa base y desde ahí lo reparte a la unidad de destino. Así, con 36 m³/h basta saber que una hora son 3600 s para obtener **10,00 L/s**, que son 600 L/min.

### Dos galones distintos

Es el error más caro al leer catálogos. Un galón por minuto de Estados Unidos equivale a 3,79 L/min, o 0,06 L/s. El imperial, habitual en documentación británica, es mayor: 4,55 L/min, lo que corresponde a 1,20 gpm estadounidenses. Si el fabricante escribe solo «gpm», averigua su procedencia antes de dimensionar nada.

### Referencias que conviene tener a mano

| Origen | Equivalencia |
|---|---|
| 1 ft³/min | 28,32 L/min y 1,70 m³/h |
| 1 gpm de EE. UU. | 0,23 m³/h |
| 1 m³/s | 3600 m³/h |

Para ventilación es frecuente el pie cúbico por minuto, abreviado cfm; uno solo equivale a 0,47 L/s o a 7,48 galones estadounidenses por minuto.

### Antes de dar el número por bueno

Fíjate en el redondeo: 1 m³/s son 15.850,32 gpm de EE. UU., pero en el sentido contrario las cifras pequeñas quedan recortadas a dos decimales y pueden parecer cero. En ese caso elige una unidad menor como destino, por ejemplo L/min.

El resultado expresa volumen por unidad de tiempo. No dice cuántos kilos pasan, porque haría falta la densidad del líquido o del gas. Con aire comprimido y otros gases, además, un mismo valor significa cosas diferentes según la presión y la temperatura de referencia; las fichas suelen indicar esas condiciones y aquí no se corrigen. Por último, convertir no verifica que la bomba o el ventilador den ese caudal en tu instalación: eso depende de su curva y de las pérdidas de carga, que hay que estudiar aparte. No se admiten valores negativos.
