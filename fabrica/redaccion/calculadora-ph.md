---
tema: calc-ph
titulo: La acidez en una escala de potencias de diez
h1: Calculadora de pH y pOH a partir de la concentración
titulo_seo: Calculadora de pH: de la concentración al pOH y a la inversa
descripcion: Convierte la concentración de iones oxonio en pH y pOH, o recupera los moles por litro a partir del pH. Con ejemplos, pKw ajustable y límites del modelo.
entradilla: Un pH de 3 no es «un poco» más ácido que uno de 4, sino diez veces más concentrado en oxonio. Aquí puedes recorrer la escala en ambos sentidos.
periodo_datos: no_aplica
redactado_por: IA (claude-sonnet-5-6)
fecha: 2026-12-25
---
El pH se define como el logaritmo decimal cambiado de signo de la concentración de H3O+, dividida por una concentración patrón. A la inversa, [H3O+] = 10^(−pH) mol/L. El pOH se obtiene restando el pH al pKw.

### De concentración a pH
Una disolución con 10⁻³ mol/L de oxonio tiene **pH 3,00** y pOH 11,00. Con una concentración de 2 × 10⁻⁵ mol/L el pH es 4,70 y el pOH 9,30. No hace falta que salga un entero.

Si la concentración es 0,5 mol/L, el pH baja a 0,30, con un pOH de 13,70.

### De pH a concentración
Un pH de 2 corresponde a 0,01 mol/L, y un pH de 0 a 1 mol/L. Aunque sorprenda, existen valores negativos: un pH de -1 equivale a 10 mol/L, con pOH 15,00. La idea de que la escala empieza en cero y acaba en 14 es una simplificación válida para disoluciones diluidas.

### El papel del pKw
La suma pH + pOH vale 14 alrededor de 25 grados, pero el producto iónico del agua depende de la temperatura. Puedes cambiar el pKw: con 0,25 mol/L y pKw 13,99, el pH es 0,60 y el pOH 13,39. Por la misma razón, el punto neutro no siempre está en 7.

### Qué asume el cálculo
Se trabaja con concentraciones, no con actividades. En disoluciones muy concentradas, como las de los extremos anteriores, la diferencia puede ser notable y un electrodo no marcará exactamente lo calculado.

Además, la herramienta necesita la concentración de oxonio ya conocida. Si tienes un ácido débil, primero hay que resolver su equilibrio con la constante Ka; si tienes un ácido fuerte muy diluido, debe tenerse en cuenta el oxonio que aporta la propia agua, o saldrán valores sin sentido, como un ácido con pH básico. Para bases, calcula el pOH a partir de los hidróxidos y réstalo del pKw.
