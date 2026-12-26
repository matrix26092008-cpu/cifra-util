---
tema: calc-presion-hidrostatica
titulo: Cuánto aprieta un líquido según lo hondo que estés
h1: Presión total a una profundidad en un líquido en reposo
titulo_seo: Presión total y profundidad en un líquido: calculadora
descripcion: Obtén la presión total dentro de un líquido a partir de densidad, profundidad y presión en la superficie, o despeja la profundidad desde una lectura.
entradilla: Suma la presión que soporta la superficie libre a la del propio líquido, o haz el camino inverso para saber a qué profundidad se ha medido.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un punto sumergido aguanta dos cosas a la vez: lo que ya pesa sobre la superficie del líquido, p0, y la columna de líquido que tiene encima. La segunda parte es la presión hidrostática, ρ·g·h, y sumadas dan la presión total:

**p = p0 + ρ·g·h**

Con la densidad en kg/m³, la gravedad en m/s² y la profundidad en metros, el producto sale en pascales. La calculadora trabaja en kilopascales, así que p0 debe introducirse en esa unidad.

### Un caso paso a paso

Toma un líquido de densidad 1025 kg/m³, una presión superficial de 101,3 kPa, g = 9,8 m/s² y 30 m de profundidad. El término del líquido asciende a 301,35 kPa. Al añadir lo que había arriba, la presión total queda en 402,65 kPa. Aquí la columna pesa bastante más que la contribución de la superficie, algo que no ocurre a poca profundidad.

### Manométrica o absoluta

Si dejas p0 en 0, el resultado recoge únicamente el efecto del líquido. Es lo que conviene cuando el enunciado pide la presión hidrostática a secas. Por ejemplo, con densidad 13600 kg/m³, g = 9,81 m/s² y una altura de 0,76 m se obtienen 101,40 kPa. Antes de dar por buena una cifra, mira cuál de las dos presiones te preguntan.

En la superficie misma, con h = 0, no hay columna que sumar y la total coincide con p0: 101,33 kPa en el caso de referencia.

### Despejar la profundidad

El segundo modo reordena la igualdad:

h = (p − p0) / (ρ·g)

Con agua de densidad 1000 kg/m³, p0 = 100 kPa, g = 10 m/s² y una lectura de 200 kPa, la diferencia es de 100 kPa y corresponde a 10 m. La presión medida no puede ser inferior a la de la superficie; si lo fuera, el punto no estaría dentro del líquido y conviene revisar los datos.

### Supuestos

El cálculo vale para un líquido quieto, de densidad igual en toda la columna. No contempla corrientes, oleaje ni fluidos que se compriman apreciablemente, como un gas en una capa de gran espesor. La forma del recipiente y la cantidad total de líquido no intervienen: importa la distancia vertical hasta la superficie libre, no el recorrido que haya que hacer para llegar al punto. La gravedad es editable, de modo que puedes usar el valor exacto que marque tu ejercicio y evitar diferencias de redondeo.
