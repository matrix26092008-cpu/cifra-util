---
tema: calc-transformador-electrico
titulo: Relación de transformación: tensiones, espiras y corrientes
h1: Calculadora de transformador: tensión, espiras y corriente
titulo_seo: Calculadora de transformador eléctrico: espiras y voltios
descripcion: Halla la tensión del secundario o las espiras que necesita un transformador ideal, con la corriente del primario, la potencia y si eleva o reduce.
entradilla: Introduce los datos del primario y del secundario y comprueba al momento cómo cambian la tensión y la intensidad en un transformador ideal.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-25
---

Un transformador son dos bobinados que comparten un núcleo. Lo que manda es cuántas vueltas de hilo tiene cada uno: de esa proporción sale todo lo demás.

### Dos igualdades

La primera liga tensiones y espiras: Vp / Vs = Np / Ns. La segunda dice que, sin pérdidas, la potencia que entra es la que sale: Vp · Ip = Vs · Is. De ahí se deduce que si la tensión baja, la intensidad disponible sube en la misma medida, y al revés.

La herramienta trabaja en dos sentidos. Puedes darle las espiras de ambos lados para obtener la tensión de salida, o indicar la tensión que quieres y dejar que calcule las vueltas del secundario.

### Un reductor desde la red

Partimos de 230 V en el primario, 1.000 espiras arriba, 50 abajo y una carga que pide 2 A.

1. La relación de transformación es 20 a 1.
2. La tensión secundaria queda en **11,50 V**.
3. La corriente del primario es de apenas 0,10 A.
4. La potencia que pasa de un lado a otro son 23 VA.

### El caso contrario

Con 12 V de entrada, 100 espiras en el primario y 2.000 en el secundario se llega a 240 V. Para entregar 0,5 A por la salida, el primario tiene que absorber 10 A: elevar la tensión no regala potencia.

### Cuando buscas las espiras

Si tienes 920 vueltas a 230 V y quieres 12 V, necesitas 48 en el secundario. No siempre sale tan limpio: para sacar 9 V con 1.000 espiras de primario la cuenta da 39,13, y en un bobinado real hay que elegir un número entero, lo que desplaza un poco la tensión final.

### Dónde deja de valer el modelo

- Hay pérdidas en el hierro y en el cobre, de modo que el primario consume algo más de lo calculado.
- Al conectar carga, la tensión de salida cae respecto a la de vacío.
- Cada aparato tiene una potencia nominal que no debe superarse.
- La corriente de la carga es un dato que escribes tú: la calculadora no la deduce del aparato que conectes.

Úsala para estudiar o para comprobar un ejercicio. Dimensionar o montar un equipo conectado a la red exige criterios de seguridad que estas dos fórmulas no contienen, y la intervención de alguien cualificado.
