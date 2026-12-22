---
tema: calc-escala-plano-mapa
titulo: Escalas en planos y mapas: pasar del papel al terreno
h1: Calculadora de escala de planos y mapas 1:N
titulo_seo: Calculadora de escala de planos y mapas: medidas reales
descripcion: Convierte centímetros de un plano o mapa en metros reales, halla cuánto dibujar o averigua la escala 1:N a partir de dos medidas. También en pulgadas.
entradilla: Una regla y el número de la escala bastan para saber cuánto mide de verdad lo que ves dibujado. Aquí puedes hacer el camino en los dos sentidos.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-22
---

Al leer «1:50» en la esquina de un plano, lo que se indica es que cada unidad dibujada equivale a 50 unidades iguales en la realidad. Un centímetro de papel son 50 centímetros de pared. La complicación práctica es que medimos el dibujo en centímetros y queremos la habitación en metros, así que hay que añadir un cambio de unidad.

### Las tres preguntas posibles

- **Cuánto mide en realidad:** real = plano × N / 100
- **Cuánto tengo que dibujar:** plano = real × 100 / N
- **Qué escala es:** N = real × 100 / plano

En las tres, el plano va en centímetros y la medida real en metros; el 100 es el número de centímetros que caben en un metro. Si eliges pulgadas y pies, ese factor pasa a ser 12.

### Ejemplo con un mapa

Entre dos puntos de un mapa a escala 1:25.000 mides 4 cm. Multiplicas 4 por 25.000 y divides entre 100: la distancia es de **1.000 m**. Ten presente que es la distancia en línea recta sobre el papel; un camino con curvas habrá que medirlo por tramos y sumarlos.

### Ejemplo al revés

Quieres representar un frente de 5 m en un dibujo a 1:50. La operación es 5 × 100 / 50 y da **10 cm**. Con ese resultado puedes comprobar antes de empezar si el dibujo cabrá en la hoja.

### Cuando no sabes la escala

Si una puerta que en realidad mide 1 m aparece con 2 cm, la escala es 1 × 100 / 2, es decir, **1:50**. Es un buen recurso para un plano sin rotular: busca un elemento del que tengas la medida tomada en el sitio.

En el sistema anglosajón funciona igual: 2 pulgadas a 1:48 son 8 pies.

### Qué no hace

Los resultados valen para longitudes. Las superficies crecen con el cuadrado de N, de modo que no multipliques metros cuadrados directamente por el número de la escala. Tampoco puede saber si tu copia está reducida o ampliada: una fotocopia o una impresión ajustada a la página cambia las medidas aunque el rótulo siga diciendo lo mismo. En ese caso, fíate de la barra gráfica, si la hay, o vuelve a calcular la escala con una cota conocida. Por último, una desviación pequeña al medir se multiplica por N, algo muy visible en mapas.
