---
tema: calc-conversor-bases-numericas
titulo: Cómo se pasa un número de una base a otra
h1: Conversor de binario, octal, decimal y hexadecimal con pasos
titulo_seo: Conversor binario, octal, decimal y hexadecimal online
descripcion: Convierte números enteros entre las bases 2, 8, 10 y 16 y sigue el desarrollo: suma de potencias para llegar a decimal y divisiones sucesivas para salir.
entradilla: Escribe un número, indica en qué base está y elige la de destino. Verás también sus equivalencias en los otros sistemas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

En cualquier sistema posicional, el valor de una cifra depende del hueco que ocupa. Lo único que cambia entre el binario, el octal, el decimal y el hexadecimal es la base cuyas potencias se cuentan.

### De otra base a decimal

Se multiplica cada cifra por la base elevada a su posición, contando desde cero por la derecha, y se suman los productos. El hexadecimal FF sirve de muestra: 240 más 15 dan **255**.

En base 16 hacen falta seis símbolos además de las diez cifras: A, B, C, D, E y F, que valen de 10 a 15.

### De decimal a otra base

El camino contrario usa divisiones sucesivas. Para escribir 156 en binario se divide entre 2 una y otra vez:

| División entre 2 | Cociente | Resto |
| --- | --- | --- |
| 156 | 78 | 0 |
| 78 | 39 | 0 |
| 39 | 19 | 1 |
| 19 | 9 | 1 |
| 9 | 4 | 1 |
| 4 | 2 | 0 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

Los restos se leen de abajo arriba y forman el número binario: 1, 0, 0, 1, 1, 1, 0, 0. El error típico es copiarlos en el orden en que salieron.

Si se divide entre 16, bastan dos pasos: el resultado es 9C, porque el último resto, 12, se escribe con la letra C.

### Un atajo para comprobar

Cada cifra hexadecimal corresponde a un grupo de cuatro bits, y cada cifra octal a un grupo de tres. En el ejemplo anterior, los cuatro primeros bits valen 9 y los cuatro últimos valen 12, que es C. Agrupando de tres en tres desde la derecha salen las cifras octales 2, 3 y 4.

### Qué admite

Solo enteros no negativos, desde 0 hasta 4.294.967.295, el mayor valor que cabe en 32 bits sin signo. No se aceptan decimales, signo menos ni prefijos como «0x». Las letras pueden escribirse en minúscula. Tampoco se interpreta el complemento a dos ni ningún formato de coma flotante: lo que introduces se lee como un número natural, sin más.
