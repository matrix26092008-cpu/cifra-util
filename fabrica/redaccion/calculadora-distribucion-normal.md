---
tema: calc-distribucion-normal
titulo: Cómo tipificar una variable y leer su probabilidad
h1: Calculadora de distribución normal y tipificación z
titulo_seo: Calculadora de distribución normal: probabilidad y valor z
descripcion: Calcula probabilidades en una distribución normal: P(X ≤ x), P(a ≤ X ≤ b) y la tipificación z a partir de la media y la desviación típica que tú indiques.
entradilla: Con la media, la desviación típica y uno o dos valores obtienes la probabilidad acumulada y la de un intervalo, sin buscar en la tabla de la normal.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-24
---

En Bachillerato la normal suele llegar acompañada de una tabla llena de decimales. Esta calculadora hace la consulta por ti, pero conviene entender qué busca, porque en un examen te pedirán justificar cada paso.

### Qué hay que introducir

- **μ**, la media, que marca dónde está el centro de la campana.
- **σ**, la desviación típica, que fija lo ancha o estrecha que es.
- **x**, el valor cuya probabilidad acumulada quieres.
- **a** y **b**, los extremos del intervalo.

### Tipificar antes de calcular

Restar la media y dividir entre la desviación típica convierte cualquier normal en la estándar:

z = (x − μ)/σ

Después, P(X ≤ x) = Φ(z), donde Φ es la función de distribución de la normal de media 0 y desviación 1. Para un tramo se restan dos acumuladas: la del extremo derecho menos la del izquierdo.

### Un ejemplo con una escala de puntuaciones

Supón un test cuyas notas siguen una normal de media 100 y desviación típica 15. ¿Qué proporción queda en 130 puntos o menos? ¿Y entre 85 y 115?

Para la primera pregunta, z = (130 − 100)/15 = 2,00. La probabilidad es 0,98, así que casi todo el grupo se sitúa por debajo de esa puntuación.

Para la segunda, los extremos tipificados son −1,00 y 1,00. El área entre ellos vale 0,68. Fíjate en que no hace falta conocer las unidades originales una vez tipificado: cualquier intervalo de una desviación a cada lado de la media da lo mismo.

### Trucos de simetría

La campana es igual a ambos lados de μ. Por eso la probabilidad de no superar la media es 0,50, y la de pasar de z = 1,00 (0,16 en la estándar) coincide con la de quedar por debajo de −1,00. Para un «mayor que», resta la acumulada a 1. Y como la variable es continua, da igual escribir menor o menor o igual.

### Lo que no resuelve

La calculadora da por bueno que tu variable es normal; no lo contrasta. Tampoco hace el camino inverso, es decir, hallar el valor que deja por debajo una probabilidad dada, ni aproxima una binomial con corrección de continuidad por su cuenta. Si el enunciado te da la varianza, calcula antes su raíz cuadrada. Con valores muy alejados del centro, el redondeo a dos decimales puede mostrar 0,00 o 1,00: no significa que el suceso sea imposible o seguro.
