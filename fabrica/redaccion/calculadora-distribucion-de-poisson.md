---
tema: calc-distribucion-poisson
titulo: Qué probabilidad hay de que algo pase k veces
h1: Calculadora de la distribución de Poisson: puntual y acumulada
titulo_seo: Calculadora de distribución de Poisson: P(X = k) y más
descripcion: Calcula P(X = k), «como mucho», «al menos» y «más de» en una distribución de Poisson, con su media, varianza y desviación típica y ejemplos comentados.
entradilla: Necesitas solo dos datos: el promedio de sucesos por intervalo, λ, y el número de veces k por el que preguntas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

Imagina un mostrador al que llegan de media 4 personas por cuarto de hora. ¿Qué opciones hay de que no aparezca ninguna? Con λ = 4 y k = 0, la probabilidad es de 0,02: ocurre, pero muy pocas veces. La contraria, que llegue más de ninguna, vale 0,98.

### La fórmula

P(X = k) = e^(−λ)·λ^k/k!

Aquí k solo admite enteros desde 0, e es la base de los logaritmos naturales y k! el factorial. La esperanza y la varianza son ambas iguales a λ, un rasgo que sirve para sospechar si tus datos encajan: calcula la media y la varianza de la muestra y compáralas.

### Cuatro preguntas distintas

El lenguaje del enunciado decide qué casilla mirar.

- «Exactamente k»: probabilidad puntual.
- «Como mucho k» o «no más de k»: acumulada hasta k.
- «Al menos k»: incluye k y todo lo que viene después.
- «Más de k»: deja k fuera.

Con λ = 1 y k = 1 se ve bien la diferencia: justo un suceso tiene probabilidad **0,37**, como mucho uno 0,74, al menos uno 0,63 y más de uno 0,26.

### Cuando el promedio es pequeño o grande

Para λ = 0,5, observar 2 sucesos vale 0,08 y quedarse en 2 o menos, 0,99. Para λ = 5, acertar exactamente con el promedio tiene 0,18, y no superarlo, 0,62.

Si subes a λ = 100, el valor central cae hasta 0,04. No indica que sea improbable rondar la media, sino que hay muchos conteos cercanos entre los que repartirse; la desviación típica es 10,00.

### Cuidado con las unidades del intervalo

λ tiene que referirse al mismo tramo que la pregunta. Un promedio por hora no sirve tal cual para preguntar por media jornada: primero hay que escalarlo en proporción al tiempo.

El modelo pide además sucesos independientes y un ritmo constante. Las averías que se provocan unas a otras, o las llamadas tras un anuncio en televisión, no cumplen esas condiciones, y el resultado sería engañoso aunque la cuenta esté bien hecha. Tampoco conviene usarlo cuando existe un máximo bajo de ensayos con probabilidad alta de éxito; en ese caso la binomial describe mejor la situación. Las probabilidades se presentan redondeadas a dos decimales.
