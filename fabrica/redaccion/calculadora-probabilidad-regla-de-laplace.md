---
tema: calc-probabilidad-laplace
titulo: De casos favorables a la unión de dos sucesos
h1: Calculadora de probabilidad con la regla de Laplace
titulo_seo: Regla de Laplace: calculadora de probabilidad de sucesos
descripcion: Calcula la probabilidad de dos sucesos independientes, su contrario, la unión y la intersección a partir de los casos favorables y posibles de cada uno.
entradilla: Cuenta los casos de cada suceso y decide qué quieres saber: que ocurran los dos, al menos uno, ninguno o solo uno de ellos.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Laplace propone una cuenta sencilla: si todos los resultados de un experimento son igual de probables, la probabilidad de un suceso es el número de casos favorables dividido entre el de casos posibles.

### Cuando hay dos sucesos

Si son independientes, es decir, si saber que ha pasado uno no cambia la probabilidad del otro, se cumple:

- Intersección: P(A∩B) = P(A)·P(B).
- Unión: P(A∪B) = P(A) + P(B) − P(A∩B).
- Contrario: P(no A) = 1 − P(A).

### Ejemplo con un experimento compuesto

Sea A un suceso con 2 casos favorables de 6 y B otro con 1 de 2. Entonces A tiene un 33,33 % y B un 50,00 %. Que ocurran ambos, 16,67 %. Que ocurra al menos uno, **66,67 %**. Que no ocurra ninguno, 33,33 %, y que ocurra exactamente uno, 50,00 %.

Observa que unión y «ninguno» son contrarios, así que entre los dos completan el total.

### Con una baraja y con bolas

Para 13 favorables de 52 y 4 de 52, considerados en extracciones independientes, la intersección es 1,92 % y la unión 30,77 %. Con 4 de 40 y 10 de 40, la unión sale 32,50 % y la intersección 2,50 %.

### Sucesos seguros e imposibles

Si A es imposible, como 0 casos de 6, la unión se queda en la probabilidad de B. Si es seguro, 6 de 6, la unión vale 100,00 % y la intersección coincide con la probabilidad de B, por ejemplo 25,00 % con 1 de 4.

### Cuándo no vale

La regla pide resultados equiprobables: un dado trucado no la cumple. Y la fórmula del producto exige independencia. Al sacar dos cartas sin devolver la primera al mazo, la segunda depende de lo que salió antes y hay que usar probabilidad condicionada, que aquí no se calcula. Revisa también que los casos favorables nunca superen a los posibles.
