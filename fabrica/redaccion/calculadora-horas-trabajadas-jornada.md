---
tema: calc-horas-trabajadas
titulo: Horas trabajadas al día y a la semana entre entrada y salida
h1: Horas trabajadas: calculadora de jornada con entrada y salida
titulo_seo: Horas trabajadas al día y a la semana: calculadora
descripcion: Pon la hora de entrada, la de salida y el descanso, y calcula las horas efectivas al día y a la semana frente a las 9 diarias y 40 semanales del Estatuto.
entradilla: Con tu hora de entrada, la de salida, los minutos de descanso y los días que trabajas por semana, sabrás cuántas horas efectivas haces y si rozas los topes.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.5, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-17
---

Entras a una hora, sales a otra y por medio paras a comer. ¿Cuánto es eso en horas de trabajo efectivo? La respuesta parece fácil, pero con minutos sueltos, turnos que cruzan la medianoche y semanas de cuatro o seis días, es cómodo que lo haga una calculadora.

### Cómo funciona

1. Calcula el tiempo bruto entre la entrada y la salida. Si la salida es anterior a la entrada, entiende que has cruzado la medianoche, porque la resta se hace módulo 24 horas.
2. Resta el descanso que no cuenta como trabajo.
3. Divide por 60 para obtener horas al día.
4. Multiplica por los días que trabajas a la semana.

En resumen: **horas al día = (minutos brutos − descanso) / 60** y **horas a la semana = horas al día × días**.

### Las referencias

El resultado se compara con dos referencias del Estatuto de los Trabajadores. El artículo 34.3 dice que las horas ordinarias de trabajo efectivo no podrán ser más de nueve diarias, salvo que un convenio o un acuerdo establezcan otra distribución. El artículo 34.1 fija una duración máxima de cuarenta horas semanales de promedio en cómputo anual. Fíjate en que esa segunda referencia es un promedio anual: una semana concreta por encima de 40 no implica por sí sola un incumplimiento, y la calculadora solo te avisa de que la superas.

### Casos resueltos

- **Entras a las nueve de la mañana, sales a las cinco de la tarde, 30 minutos de descanso, 5 días**: 480 minutos brutos, 450 al día, es decir, 7,5 horas y 37,5 a la semana. No superas ninguna referencia.
- **De las ocho de la mañana a las seis de la tarde con una hora de descanso, 5 días**: 600 minutos brutos y 540 efectivos, o sea 9 horas al día. Son justo las nueve diarias, sin pasarlas, pero suman 45 semanales, por encima de 40.
- **Turno de noche, de las diez a las seis de la mañana, con 30 minutos de descanso, 5 días**: ocho horas brutas, 7,5 efectivas y 37,5 semanales.
- **De las nueve a las ocho y cuarto de la noche, 45 minutos de descanso, 4 días**: 675 minutos brutos y 630 efectivos, 10,5 horas diarias. Sobrepasa las nueve, y 42 semanales pasan de 40.
- **De las ocho y cuarto a la una menos cuarto, sin descanso, 5 días**: 270 minutos, 4,5 horas al día y 22,5 a la semana.

### Límites

- Los minutos de descanso son los que tú declaras: la calculadora no sabe si tu pausa es o no tiempo de trabajo.
- Cuenta un único tramo de entrada y salida al día, sin jornadas partidas con dos tramos distintos.
- El promedio anual de 40 horas no se puede comprobar con una sola semana.
- No sustituye al registro de jornada de tu empresa ni a tu convenio. Si dudas de tus horas, consulta con la representación de los trabajadores.
