---
tema: calc-diferencia-horaria
titulo: Qué hora es allí cuando aquí es la que tú indicas
h1: Calculadora de diferencia horaria entre ciudades
titulo_seo: Calculadora de diferencia horaria entre dos ciudades
descripcion: Averigua la hora en otra ciudad y las horas de diferencia con la tuya, teniendo en cuenta el cambio de hora de verano, el cambio de día y la base IANA.
entradilla: Elige ciudad de origen, ciudad de destino, fecha y hora, y obtén la hora local de destino, la diferencia en horas y si cambia el día.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Llamar a un familiar, fijar una videollamada o cuadrar un vuelo exige saber algo más que «son seis horas menos». La diferencia cambia según la época del año, y a veces también el día del calendario. Esta herramienta lo resuelve para una fecha y una hora concretas.

### Qué se introduce

Cuatro datos: la **ciudad de origen**, la **ciudad de destino**, la **fecha** y la **hora** en origen. Con ellos se calcula la hora local de destino, la diferencia en horas, el día relativo (el mismo, el anterior o el siguiente) y un aviso si esa hora existe dos veces o no existe.

### Cómo se calcula

Cada zona tiene un desfase respecto a UTC que depende de la fecha y la hora, según la base de datos IANA. La hora en destino es la hora en origen menos el desfase de origen más el desfase de destino. La diferencia horaria es el desfase de destino menos el de origen. Como los desfases se miden en minutos, hay zonas con medias horas o cuartos de hora.

En España, el Real Decreto 236/2002 fija el horario de verano: empieza el último domingo de marzo y termina el último domingo de octubre, con un adelanto y un retraso de sesenta minutos (en Canarias cambia una hora antes en el reloj). Los desfases de otras zonas salen de IANA.

### Ejemplos resueltos

- **Madrid a Nueva York en invierno**: a las 12:00 en Madrid, el desfase de origen es de 60 minutos y el de destino de −300. La diferencia es de −6 horas y en Nueva York son las 06:00 del mismo día.
- **Madrid a Nueva York a finales de marzo**: Estados Unidos ya ha adelantado el reloj y España aún no, así que la diferencia baja a −5 horas.
- **Madrid a Katmandú**: 285 minutos de diferencia, es decir, 4,75 horas. No es un número entero porque Nepal usa un desfase de 345 minutos respecto a UTC.
- **Madrid a Canarias, un domingo de marzo, una y media de la madrugada**: la diferencia es de −1 hora y allí son las doce y media de la noche.

### El día de octubre que se repite

Cuando una hora local se repite al volver al horario de invierno, la herramienta lo marca como ambigua. Ocurre, por ejemplo, el último domingo de octubre a las dos y media de la madrugada en Madrid: ese día la diferencia con Nueva York es de −6 horas y la hora de destino cae en el día anterior.

### Límites

- La hora de verano depende de las reglas vigentes en la base IANA; si un país cambia las suyas, conviene revisar el resultado.
- Una hora inexistente, saltada al adelantar el reloj, no tiene equivalente exacto.
- Para trámites con efectos legales o billetes, confirma el horario con la fuente oficial.
