---
tema: calc-resistencias-serie-paralelo
titulo: Varias resistencias convertidas en una sola
h1: Resistencias en serie y paralelo: valor equivalente
titulo_seo: Resistencias en serie y paralelo: resistencia equivalente
descripcion: Obtén la resistencia equivalente de dos a seis resistencias conectadas en serie o en paralelo, compara ambas conexiones y revisa ejemplos en ohmios.
entradilla: Con las mismas piezas, la forma de conectarlas cambia por completo el valor resultante. Introduce entre dos y seis y compara.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La resistencia equivalente es la que podría sustituir a todo el grupo sin que la fuente note diferencia.

### Dos reglas
En **serie**, los componentes van uno detrás de otro, recorre todos la misma corriente y los valores se suman: R = R1 + R2 + … + Rn.

En **paralelo**, comparten los dos extremos, soportan la misma tensión y se suman los inversos: 1/R = 1/R1 + 1/R2 + … + 1/Rn. No olvides invertir el resultado al final.

### Tres resistencias de taller
Con 100, 220 y 330 Ω en serie se obtienen **650,00 Ω**. Las mismas en paralelo quedan en 56,90 Ω, menos que la más pequeña. Esta es una comprobación rápida útil: en paralelo el equivalente siempre baja del menor valor, y en serie siempre supera al mayor.

### Atajos para verificar
Cuatro resistencias iguales de 10 Ω en paralelo dan 2,50 Ω, la cuarta parte de una; en serie, 40 Ω. Para dos distintas sirve el producto partido por la suma: 6 Ω y 3 Ω resultan en 2 Ω. Con 12, 4 y 6 Ω en paralelo también salen 2,00 Ω, y en serie 22 Ω.

### Valores muy dispares
Al unir 4,7 Ω con 1000 Ω, la serie da 1004,70 Ω, casi la grande, mientras que el paralelo da 4,68 Ω, casi la pequeña. Es decir, una domina en cada caso.

### Lo que queda fuera
Solo se admiten agrupaciones puras. En un circuito mixto, reduce primero cada bloque y vuelve a introducir los parciales. Hay montajes, como el puente de Wheatstone desequilibrado, que no se descomponen en series y paralelos y exigen las leyes de Kirchhoff.

El cálculo usa valores nominales: un componente real tiene tolerancia, cambia algo con la temperatura y tiene una potencia máxima que no conviene rebasar. Para corriente alterna con bobinas o condensadores se trabaja con impedancias, que son números complejos y no se tratan aquí.
