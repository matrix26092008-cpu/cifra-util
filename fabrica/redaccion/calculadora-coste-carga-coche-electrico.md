---
tema: calc-coste-carga-coche-electrico
titulo: Cuánto cuesta cargar un coche eléctrico según km, consumo y precio
h1: Coste de carga de un coche eléctrico: calculadora por kilómetros
titulo_seo: Coste de carga de un coche eléctrico: calculadora en €
descripcion: Calcula cuánto te cuesta cargar el coche eléctrico para los kilómetros que haces: consumo, pérdidas de carga y precio del kWh que tú escribes.
entradilla: Indica los kilómetros, el consumo de tu coche y lo que pagas por kWh, y verás el coste total de la carga y el de cada 100 km.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.5, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-17
---

Para saber si un coche eléctrico compensa o cuánto te va a costar el mes que viene, basta con tres datos: cuántos kilómetros vas a recorrer, cuánto consume tu coche y a qué precio te sale el kWh. Esta calculadora los combina y te da el coste de la carga, sin suponer ninguna tarifa por ti.

### De los kilómetros a los kWh

El consumo de un coche eléctrico se expresa en kWh cada 100 km. Para unos kilómetros dados, la energía que necesita la batería es km / 100 × consumo. Pero la energía que sale de la red es algo mayor, porque al cargar se pierde una parte en forma de calor. Por eso la calculadora admite un porcentaje de pérdidas opcional:

**kWh de la red = km / 100 × consumo × (1 + pérdidas / 100)**

**Coste = kWh de la red × precio del kWh**

El precio lo escribes tú, tal como figure en tu factura o en la pantalla del punto de recarga. Si lo dejas sin pérdidas, la calculadora asume que toda la energía de la red llega a la batería.

### Un ejemplo con números

Imagina 12.000 km al año con un coche que gasta 16,5 kWh/100 km, un precio de 0,15 € por kWh y un 10 % de pérdidas de carga:

- La batería necesita 1.980 kWh.
- Desde la red se toman 2.178 kWh, es decir, 18,15 kWh cada 100 km.
- El coste es 2.178 × 0,15 = **326,70 €**, unos 2,72 € cada 100 km.

Con un trayecto más corto y sin pérdidas, la cuenta es más directa: 250 km con un coche de 20 kWh/100 km y 0,35 € el kWh suponen 50 kWh y **17,50 €**, o sea 7 € por cada 100 km.

### Qué mueve el resultado

El precio del kWh pesa tanto como el consumo. Con 100 km, 20 kWh/100 km y un 25 % de pérdidas, a 0,1 € el kWh pagarías 2,50 € por 25 kWh de red. Cambia solo el precio y verás cómo el coste se mueve en la misma proporción: prueba con lo que pagas en casa y con lo que cobran en un punto público.

### Límites de la calculadora

- Usa un único precio del kWh para toda la carga; si mezclas hogar y recarga pública, calcula cada parte por separado.
- Solo cuenta la energía: no incluye la instalación de un punto de carga ni ningún otro gasto del coche.
- El consumo real cambia con la velocidad, la temperatura, el desnivel y la carga del vehículo; usa el que ves en tu cuadro de mandos.
- Las pérdidas dependen del cargador y del cable: si no las conoces, déjalas a cero y piensa que el coste real puede ser algo mayor.
