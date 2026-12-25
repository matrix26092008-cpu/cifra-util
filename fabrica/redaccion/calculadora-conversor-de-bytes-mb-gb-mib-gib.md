---
tema: calc-conversor-almacenamiento-datos
titulo: Por qué un disco de 1 TB aparece con menos de mil
h1: Conversor de bytes: MB, GB, TB y MiB, GiB, TiB
titulo_seo: Conversor de bytes: MB, GB, MiB y GiB con ejemplos
descripcion: Convierte entre bits, bytes, kB, MB, GB, TB y las unidades binarias KiB, MiB, GiB y TiB, y entiende por qué un disco parece encoger en el ordenador.
entradilla: Escribe una cantidad, elige la unidad de partida y la de llegada. Sirve tanto para capacidades de almacenamiento como para tamaños de archivo.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Dos familias de prefijos

Los prefijos decimales van de mil en mil: un kB son 10³ bytes, un MB son 10⁶ y un GB son 10⁹. Los binarios van en potencias de dos: un KiB son 1024 bytes, un MiB son 1024 KiB y así sucesivamente. La «i» intercalada es la pista para distinguirlos.

El conversor pasa siempre por el byte y, desde ahí, a la unidad de destino.

### El disco que «pierde» capacidad

Un fabricante que anuncia 1 TB habla en decimal. Si el sistema lo divide en potencias de dos, muestra 931,32 GiB, o 0,91 TiB. No falta nada: es la misma cantidad medida con una regla más grande. Con un soporte de 500 GB ocurre igual y la cifra queda en 465,66 GiB.

Algunos programas escriben «GB» cuando en realidad calculan en binario, de ahí buena parte de la confusión.

### Otras conversiones útiles

- 1 GiB equivale a 1073,74 MB.
- 1 MiB contiene 8.388.608 bits.
- 1536 KiB son 1,50 MiB.
- 4 TiB suben a 4,40 TB.
- 100 bits dan 12,50 bytes.

### Bits y bytes no son lo mismo

Un byte son 8 bits, y confundirlos hace esperar una descarga ocho veces más rápida de lo posible. Las velocidades de conexión suelen darse en megabits por segundo (con b minúscula), mientras que los archivos se miden en megabytes (B mayúscula). Para estimar una descarga, divide primero la velocidad entre 8.

### Lo que no incluye

Aquí solo se cambian unidades. No se calcula el espacio que ocupan el sistema de archivos, las particiones de recuperación o los programas preinstalados, que también reducen lo disponible en un equipo nuevo. Tampoco se estiman tiempos de transferencia ni compresión. Si el resultado es muy pequeño, el redondeo a dos decimales puede mostrar cero aunque la cantidad no lo sea; en ese caso, elige una unidad de destino menor.
