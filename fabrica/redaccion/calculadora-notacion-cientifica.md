---
tema: calc-notacion-cientifica
titulo: Pasar números enormes o diminutos a notación científica y volver
h1: Calculadora de notación científica y cifras significativas
titulo_seo: Notación científica: calculadora con cifras significativas
descripcion: Convierte un decimal a notación científica o una mantisa con su potencia de 10 al número normal, y comprueba cuántas cifras significativas tiene el resultado.
entradilla: Escribe un número, o una mantisa con su exponente, y la calculadora te da la otra forma junto con el recuento de cifras significativas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Cuando un número lleva una fila interminable de ceros, la notación científica lo resume en dos datos: una mantisa que va de 1 a menos de 10 y un exponente entero de la base 10. Esta herramienta hace la conversión en ambos sentidos y cuenta las cifras significativas.

### Cómo se obtiene

Un número x se escribe como m × 10 elevado a k. El exponente k es la parte entera por defecto del logaritmo decimal del valor absoluto de x; la mantisa es x dividido entre 10 elevado a k. Las cifras que quedan en la mantisa son las significativas. Este contenido figura en el currículo de la ESO (Real Decreto 217/2022) dentro del sentido numérico, bajo la idea de trabajar con números grandes y pequeños en notación exponencial y científica.

### Casos resueltos

- **45.000**: mantisa 4,5 y exponente 4, con 2 cifras significativas.
- **300.000.000**: mantisa 3 y exponente 8; solo hay 1 cifra significativa.
- **7.000.000.000**: mantisa 7, exponente 9.
- **-602.200.000.000.000.000.000.000**: mantisa -6,02 y exponente 23, con 4 cifras significativas.
- **9,99**: no hay que mover la coma, el exponente es 0 y las 3 cifras cuentan.
- **10**: mantisa 1 y exponente 1. El número **1** tiene exponente 0.

### En sentido contrario

En el segundo modo indicas la mantisa y el exponente. Si pones 45 con exponente 3, el resultado es 45.000,00 y la calculadora te lo normaliza como 4,5 × 10 elevado a 4. Con 0,5 y exponente 2 sale 50,00, que en forma correcta es 5 × 10 elevado a 1. Con -3,2 y exponente 5 resulta -320.000,00, y con 2,5 y exponente 0 se queda en 2,50. Una mantisa de 4,5 con exponente -4 genera un valor tan pequeño que, al mostrarse solo dos decimales, aparece como 0,00, aunque el exponente -4 sigue visible.

### Qué no hace

- El cero no tiene forma científica porque su logaritmo no existe.
- Los ceros finales de un entero como 45.000 no se cuentan como significativos. Si lo son, indícalo escribiendo la mantisa completa.
- Con muchísimas cifras la precisión interna es finita, así que los últimos dígitos pueden no ser fiables.
- No redondea a un número de cifras que tú elijas ni calcula errores de medida.
