---
tema: calc-maquina-termica
titulo: Cuánto trabajo saca un motor del calor que recibe
h1: Calculadora de rendimiento de una máquina térmica y de Carnot
titulo_seo: Calculadora de rendimiento de máquina térmica y Carnot
descripcion: Calcula el rendimiento de un motor térmico con el calor absorbido y el trabajo, o el máximo de Carnot a partir de las temperaturas del foco caliente y frío.
entradilla: Un motor nunca convierte en trabajo todo el calor que toma. Aquí puedes medir cuánto aprovecha y cuál es el techo que marcan sus temperaturas.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

Un motor térmico toma calor de un foco caliente, entrega una parte como trabajo y cede el resto a un foco frío. El rendimiento compara lo que obtienes con lo que has tenido que aportar:

**η = W / Q₁ = (Q₁ − Q₂) / Q₁**

Aquí Q₁ es el calor absorbido, Q₂ el calor cedido y W el trabajo. Las tres magnitudes deben ir en la misma unidad de energía.

### Modo por calor y trabajo

Supón que el motor recibe 1000 unidades de calor y produce 300 de trabajo. El rendimiento es del 30,00 %. Las 700 restantes pasan al foco frío, de modo que el 70,00 % de la energía no se convierte en trabajo.

Con 2500 de calor y 1000 de trabajo se llega al 40,00 %, y el calor cedido es de 1500. Y si hay 600 de entrada pero el trabajo es 0, el rendimiento es nulo: todo el calor atraviesa la máquina.

### Modo Carnot

El ciclo de Carnot fija el límite teórico para una máquina que trabaje entre dos temperaturas dadas:

**η máx = 1 − T₂ / T₁**

T₁ es la del foco caliente y T₂ la del frío, ambas en kelvin. Si escribes grados Celsius sin convertirlos, la división no tiene sentido físico.

- Entre 500 K y 300 K el máximo es del 40,00 %.
- Entre 800 K y 200 K sube al 75,00 %.
- Con los dos focos a 350 K queda en 0,00 %, porque sin salto térmico no se puede extraer trabajo de forma cíclica.

### Cómo comparar ambos resultados

Los dos modos responden preguntas distintas. El primero describe lo que hace un motor concreto según su balance de energía. El segundo indica lo que ninguno podría superar entre esas temperaturas. Si en un ejercicio de Tecnología e Ingeniería obtienes un rendimiento real mayor que el de Carnot para los mismos focos, revisa los datos: seguramente hay una temperatura en la escala equivocada o el trabajo y el calor están intercambiados.

### Qué queda fuera

La herramienta no modela el funcionamiento interno del motor, ni rozamientos, ni la potencia en el tiempo. Tampoco calcula frigoríficos ni bombas de calor, cuya eficiencia se define de otra manera. Trabaja con los dos balances anteriores y supone que las temperaturas de los focos se mantienen constantes durante el ciclo.
