---
tema: calc-conversor-potencia
titulo: De kW a CV y a hp: la potencia de un motor en cada unidad
h1: Conversor de kW, CV y hp para la potencia de un motor
titulo_seo: Conversor de kW a CV y hp con definiciones exactas
descripcion: Convierte potencia entre vatios, kilovatios, caballos de vapor (CV), hp mecánicos y eléctricos con la definición exacta de cada caballo y ejemplos resueltos.
entradilla: Escribe una potencia, elige su unidad y la de destino, y verás el mismo valor en vatios, kilovatios, CV y los dos tipos de hp.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

La ficha de un coche europeo da kW y CV, un manual americano habla de hp y una etiqueta de motor eléctrico puede mezclar todo. Los números no coinciden porque «caballo» no es una sola unidad. Este conversor reduce cada una a vatios y te muestra la equivalencia completa.

### Qué es cada caballo

- **CV (caballo de vapor métrico)**: 75 kgf·m/s, que equivalen a unos 735,5 W.
- **hp mecánico**: 550 ft·lbf/s, aproximadamente 745,7 W.
- **hp eléctrico**: 746 W.
- **kW**: 1000 W.

El vatio es la unidad legal de potencia en España (Real Decreto 2032/2009: un julio por segundo), y los valores de los caballos siguen el apéndice B.8 de la guía NIST SP 811.

### El método

Cada valor se multiplica por los vatios de su unidad y se divide por los de la unidad de destino. No hay redondeos intermedios.

### Ejemplos resueltos

- **100 kW** son 135,96 CV, 134,10 hp mecánicos o 134,05 hp eléctricos, además de 100.000 W.
- **150 CV** son 110,32 kW (110.324,81 W), 147,95 hp y 147,89 hp eléctricos.
- **1 hp mecánico** son 745,70 W, 0,75 kW y 1,01 CV.
- **1 CV** son 735,50 W, 0,74 kW y 0,99 hp.
- **1 hp eléctrico** son 746,00 W.
- **1500 W** son 1,50 kW, 2,04 CV y 2,01 hp.
- **0 W** dan 0 en todas las unidades.

### Por qué importa el tipo de caballo

La diferencia entre CV y hp ronda el uno por ciento. Es poco, pero en una ficha técnica un coche de 150 CV tiene algo menos de 150 hp, porque 1 CV equivale a 0,99 hp. Si un documento solo dice «caballos», conviene comprobar a cuál se refiere antes de comparar.

### Limitaciones

- Se muestran dos decimales, por lo que cifras muy pequeñas pueden salir como 0,00.
- No se admiten potencias negativas.
- La potencia en el motor y la potencia en las ruedas no son lo mismo; el conversor no tiene en cuenta pérdidas de transmisión.
- Las condiciones de medición, como altitud o combustible, quedan fuera de su alcance.
