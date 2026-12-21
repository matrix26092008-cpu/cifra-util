---
tema: calc-tiempo-descarga
titulo: Cuánto tarda en descargarse un archivo según tu conexión
h1: Calculadora de tiempo de descarga de archivos
titulo_seo: Calculadora de tiempo de descarga: tamaño y velocidad
descripcion: Calcula cuánto tarda en descargarse un archivo según su tamaño (MB, GB, TB, MiB, GiB) y la velocidad de tu conexión (Mbit/s, Gbit/s o MB/s).
entradilla: Escribe el tamaño del archivo, la velocidad de tu conexión y, si quieres, la eficiencia real. Obtendrás el tiempo en segundos y en horas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Los archivos se miden en bytes y las conexiones en bits por segundo, y eso se presta a confusión: una línea de 100 Mbit/s no descarga 100 MB cada segundo. Esta calculadora hace la conversión y te dice cuánto durará la descarga.

### Datos necesarios

- El **tamaño** del archivo y su unidad: MB, GB, TB, MiB o GiB.
- La **velocidad** y su unidad: Mbit/s, Gbit/s o MB/s.
- La **eficiencia** en porcentaje: qué parte de la velocidad contratada se aprovecha de verdad.

### Fórmula

Tiempo en segundos = tamaño en bits / velocidad efectiva en bit/s. El tamaño en bits es el tamaño × los bytes de la unidad × 8, y la velocidad efectiva es la velocidad × eficiencia / 100.

### Unidades y prefijos

Un byte son 8 bits. Los prefijos decimales son MB = 10^6 bytes, GB = 10^9 y TB = 10^12. Los binarios son MiB = 2^20 bytes y GiB = 2^30. Un Mbit/s equivale a 10^6 bit/s. Son las definiciones del NIST.

### Primer ejemplo

Un archivo de 1 GB con 100 Mbit/s y eficiencia del 100 % se descarga a 12,5 MB/s efectivos y tarda **80 segundos**. Si en lugar de 1 GB son 1 GiB, el archivo es mayor y sube a 85,9 segundos.

### Más casos

- 50 GB a 600 Mbit/s: 75 MB/s efectivos y 666,67 segundos, unas 0,19 horas.
- 100 MB a 1 MB/s: 100 segundos.
- 1 TB a 1 Gbit/s: 125 MB/s, 8.000 segundos y 2,22 horas.
- 700 MiB a 20 Mbit/s con eficiencia del 80 %: apenas 2 MB/s efectivos y 367 segundos.
- 1 MiB a 8 Mbit/s: 1,05 segundos.
- 4,7 GB a 50 Mbit/s con la mitad de eficiencia: 1.504 segundos y 0,42 horas.

### Por qué importa la eficiencia

En la práctica, el servidor, el wifi o la red compartida limitan lo que ves. Bajar la eficiencia al 80 % o al 50 % ofrece una estimación más realista que suponer el 100 %.

### Límites

El cálculo supone una velocidad estable y no incluye pausas, esperas del servidor ni sobrecarga de los protocolos. Para archivos muy pequeños el resultado se redondea a cero. Úsalo como orden de magnitud, no como cronómetro.
