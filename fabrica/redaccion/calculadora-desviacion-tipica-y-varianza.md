---
tema: calc-desviacion-tipica
titulo: Cuánto se dispersan tus datos: varianza y desviación típica
h1: Calculadora de desviación típica y varianza
titulo_seo: Calculadora de desviación típica y varianza paso a paso
descripcion: Pega tu lista de datos y obtén media, suma de cuadrados, varianza y desviación típica, poblacional o muestral, con tabla de desviaciones y gráfico de puntos.
entradilla: Escribe tus números separados por espacios o punto y coma y compara al momento la versión poblacional con la muestral.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-21
---

Dos grupos de notas pueden compartir la misma media y parecerse muy poco: en uno todos sacan algo parecido y en otro hay sobresalientes y suspensos. La desviación típica pone número a esa diferencia, expresada en las mismas unidades que los datos.

### El recorrido del cálculo

1. Se halla la media, sumando los valores y dividiendo entre cuántos son.
2. A cada dato se le resta la media y la diferencia se eleva al cuadrado.
3. Se suman esos cuadrados.
4. La suma se divide entre n o entre n − 1: eso es la varianza.
5. La raíz cuadrada de la varianza es la desviación típica.

### Ejemplo con ocho datos

Toma la serie 2; 4; 4; 4; 5; 5; 7; 9, que ya viene cargada en la calculadora. La media es 5 y la suma de cuadrados, 32. Si esos ocho valores son todo lo que quieres describir, divides entre 8: varianza 4 y desviación 2.

Si, en cambio, son una muestra de un conjunto mayor, divides entre 7. La varianza sube a 4,57 y la desviación a 2,14. Esta segunda versión, que en algunos manuales aparece como cuasivarianza y cuasidesviación típica, compensa que una muestra suele recoger menos variedad que la población de la que sale.

### ¿Cuál elijo?

Usa la poblacional cuando tengas a todos los individuos, por ejemplo las estaturas de los miembros de un equipo y solo te interese ese equipo. Usa la muestral cuando a partir de unos cuantos casos pretendas decir algo sobre muchos más. Con pocos datos la distancia entre ambas se nota; a medida que crece la lista, se va cerrando.

### Lo que ves en pantalla

Aparecen las dos varianzas y las dos desviaciones, un diagrama de puntos con la media y una franja de una desviación a cada lado, y una tabla con las diferencias y sus cuadrados para las primeras 12 observaciones. Sirve para localizar qué valores aportan más dispersión.

### Precauciones

Hacen falta al menos dos números, y la coma se interpreta como decimal, así que no la uses para separar datos. Un solo valor muy alejado puede inflar mucho el resultado, porque las distancias entran al cuadrado. La desviación tampoco informa de la forma de la distribución: conviene mirar el gráfico antes de sacar conclusiones, y comparar dispersiones solo entre series medidas en las mismas unidades.
