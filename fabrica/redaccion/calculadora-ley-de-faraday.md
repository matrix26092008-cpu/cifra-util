---
tema: calc-induccion-faraday
titulo: Flujo que cambia, tensión que aparece en la bobina
h1: Calculadora de la ley de Faraday: fem inducida
titulo_seo: Calculadora ley de Faraday: flujo magnético y fem media
descripcion: Obtén el flujo magnético y la fuerza electromotriz media inducida al cambiar el campo, el área o el flujo de una bobina en un intervalo de tiempo.
entradilla: Indica el número de espiras, qué magnitud varía y en cuánto tiempo, y lee la fem con su signo.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---
Un imán quieto junto a un circuito no genera nada. Para que haya fuerza electromotriz tiene que modificarse el flujo que atraviesa las espiras, ya sea por el campo, por la superficie o por la orientación.

### Lo que se calcula

Primero el flujo de cada espira, Φ = B·A·cos θ, y después la fem media: ε = −N·(Φ2 − Φ1)/Δt. El ángulo θ se mide entre el campo y la perpendicular a la superficie, no respecto al plano.

### Cambia el campo

Una bobina de 100 espiras y 100 cm² de sección, orientada de frente (θ = 0), pasa de 0 a 0,5 T en 0,1 s. El producto N·ΔΦ es 0,50 Wb, por lo que ε = −5 V.

Ahora 200 espiras de 0,05 m² inclinadas 60 grados, mientras B cae de 0,8 a 0,2 T en 20 ms: la fem sube a 150 V, positiva porque el flujo disminuye.

### Cambia la superficie

En un campo de 400 mT, 50 espiras cuya área se reduce de 200 a 50 cm² en 0,5 s producen 0,6 V.

### Se conoce el flujo

Para una espira que va de 3 a 7 mWb en 2 ms, el resultado es −2 V; su módulo, 2 V.

### Cuando sale cero

Con θ = 90 grados las líneas de campo rozan la espira sin atravesarla, así que el flujo es nulo aunque B suba hasta 1 T. Y si el flujo se mantiene en 0,02 Wb, no hay inducción ni siquiera con 500 vueltas.

### Interpretar el resultado

La cifra es un promedio del intervalo. Si el cambio no es uniforme, la fem en un instante concreto puede ser mayor o menor, y para hallarla habría que derivar la expresión del flujo.

Tampoco se obtiene la intensidad de la corriente: para eso divide la fem entre la resistencia del circuito, dato que no se pide aquí. Se supone además que el campo es igual en toda la superficie. En los ejercicios, presta atención a las unidades: trabajar con cm² como si fueran m² es un desliz que altera el resultado en un factor de 100 al cuadrado.
