---
tema: calc-ley-snell
titulo: Qué hace la luz al cambiar de medio
h1: Ley de Snell: ángulo de refracción y ángulo límite
titulo_seo: Ley de Snell: ángulo de refracción y reflexión total
descripcion: Introduce los índices de refracción y el ángulo de incidencia para saber cómo se desvía un rayo de luz y si aparece reflexión total en la frontera.
entradilla: Al pasar del aire al vidrio o del agua al aire, el rayo cambia de dirección. Con dos índices y un ángulo se sabe cuánto, o si directamente no consigue salir.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
La relación es n1·sen θ1 = n2·sen θ2. Los ángulos se miden respecto de la normal, la recta perpendicular a la superficie de separación, y no respecto de la propia superficie. Ese matiz invierte muchos resultados de examen.

### Entrar en un medio más denso
Un rayo que viaja por un medio de índice 1 incide a 30° sobre otro de índice 1,5. Despejando, sen θ2 = sen 30° / 1,5, y el ángulo refractado es **19,47°**: el rayo se acerca a la normal.

### El camino inverso
Si la luz sale del medio de índice 1,5 hacia el de índice 1 con los mismos 30°, se abre hasta 48,59°. Existe además un ángulo límite, θc = arcsen(n2/n1), que aquí vale 41,81°.

Con 45° de incidencia se ha superado ese umbral. No hay rayo transmitido: toda la luz se refleja, y la calculadora lo señala como reflexión total, devolviendo el propio ángulo de 45°. Es el principio que mantiene la señal dentro de una fibra óptica.

### Casos particulares
Cuando los dos índices coinciden, por ejemplo 1,4 y 1,4, un rayo a 50° sigue recto, sin desviación. Si incide por la normal, con 0°, tampoco cambia de dirección, aunque sí de velocidad. Y en el límite, con n1 = 2, n2 = 1 y 30° de incidencia, el rayo emerge rasante, a 90°.

### Lo que no incluye
El modelo calcula direcciones, no intensidades: no dice qué parte de la luz se refleja y cuál se transmite cuando hay ambas. Tampoco considera que el índice cambia con el color, responsable de la dispersión en un prisma; usa el valor que corresponda a la longitud de onda de tu problema. Se supone una frontera plana y medios homogéneos e isótropos, de modo que cristales birrefringentes o capas con índice gradual quedan fuera. Recuerda también que la reflexión total solo puede darse al ir de un índice mayor a otro menor.
