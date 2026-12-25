---
tema: calc-cuartiles-rango-intercuartilico
titulo: Tres métodos de cuartiles, y por qué no coinciden
h1: Calculadora de cuartiles y rango intercuartílico (RIC)
titulo_seo: Calculadora de cuartiles y rango intercuartílico online
descripcion: Obtén Q1, mediana, Q3 y rango intercuartílico de tu lista de datos con diagrama de caja, eligiendo entre tres métodos usados en clase y en software.
entradilla: Pega tus datos, selecciona el método que pida tu libro y mira dónde se concentra la mitad central de la distribución.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### Qué miden

Los cuartiles son tres cortes que reparten los datos ordenados en cuatro partes. El segundo es la mediana. El rango intercuartílico, Q3 − Q1, indica la anchura que ocupa la mitad central y apenas se altera por un valor extremo.

### El mismo conjunto, respuestas distintas

Con la lista 1, 3, 6, 7, 10, 12, 14, 15, 22 y 120, la mediana es 11. Los cuartiles cambian según la regla:

- **Mitades** (mediana de cada mitad): Q1 = 6, Q3 = 15, rango 9.
- **Posición (n+1)·p**, interpolando: Q1 = 5,25, Q3 = 16,75, rango 11,50.
- **Posición n·p**: en este caso, 6 y 15 de nuevo.

Ninguna de las tres está mal. Lo que importa es decir cuál has usado y no mezclar criterios al comparar dos grupos.

Observa que el 120 no influye en la caja, aunque dispararía la media y el rango total.

### Listas cortas

Las diferencias se notan más con pocos datos. Para 1, 2, 3, 4, 5, la regla n·p da Q1 = 2 y Q3 = 4, mientras que por mitades salen 1,50 y 4,50. Si todos los valores son iguales, como cuatro sietes, el rango intercuartílico es cero.

No hace falta ordenar antes: la herramienta lo hace por ti.

### Leer el diagrama de caja

La caja va de Q1 a Q3 y la línea interior marca la mediana. Si esta queda pegada a un borde, la parte central es asimétrica. Los puntos alejados merecen revisión: pueden ser un error de transcripción o un caso real e interesante, y eliminarlos sin más no es buena práctica.

### Límites

Solo admite datos individuales; si tienes una tabla por intervalos, el cálculo es otro. Tampoco pondera frecuencias automáticamente, así que repite cada valor tantas veces como aparezca. Y ten presente que una hoja de cálculo puede emplear una cuarta convención y devolver cifras algo diferentes.
