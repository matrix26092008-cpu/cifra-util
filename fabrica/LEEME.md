# La fábrica

Produce páginas nuevas de forma controlada. Cada estación es un script independiente; la
fábrica se ejecuta **una vez** cada vez que la lanzas (no hay bucles ni tareas programadas).

```
data/demanda.csv ─► 1 Radar ─► 2 Selector ─► 3 Brief ─► 4 Datos ─► 5 Construcción ─► 6 Calidad ─► (TU OK en el panel) ─► 7 Empaquetado ─► listas_para_publicar/<slug>/
                                                                         │  ▲
                                                     encargos/<slug>.md ◄┘  └─ redaccion/<slug>.md (texto de la IA)
```

| Estación | Qué hace | Puede rechazar por |
|---|---|---|
| 1 Radar | Lee `data/demanda.csv` (tu copia de Search Console o Google Trends) y agrupa las consultas por tema | — (las filas inválidas se descartan y se anotan) |
| 2 Selector | Ordena por demanda (los temas que devolviste, primero); máx. **5 páginas nuevas/día** y máx. **40 % por categoría** (= 2/día) | tema ya hecho, cupo, límite de categoría, tema bloqueado (pensiones/impuestos sin fórmula verificada) |
| 3 Brief | Define el **dato único** de la página | sin dato propio |
| 4 Datos | Valida las fuentes oficiales y prepara el recorte de datos de cada pieza | datos sin metadatos o descarga demasiado antigua |
| 5 Construcción | Monta la página con la plantilla común y el texto redactado | — (sin texto: deja un *encargo* y la pieza espera; si se alcanza un **tope de IA**, ni siquiera crea el encargo) |
| 6 Calidad (bloqueante) | 10 comprobaciones: fuente y fecha, aviso, tests, cifras del texto, texto único, duplicados, longitud, términos, HTML seguro, fórmulas BOE/AEAT | cualquiera que falle; el motivo queda en `registro.json` y `calidad.json` |
| 7 Aprobación y empaquetado | Aplica **tus decisiones** (`data/aprobaciones.json`): aprobar → copia la página y su ficha a `listas_para_publicar/<slug>/`; rechazar / pedir cambios → el tema vuelve a la cola con tu comentario. **No publica** | — |

## Uso diario

```bash
# 1. Pega tus consultas en data/demanda.csv (columnas: fecha,consulta,impresiones,clics,visitas,interes_trends,origen)
#    También vale el CSV de «Consultas» que exporta Search Console tal cual.
.venv/bin/python fabrica/ejecutar.py                  # lote nuevo
# 2. Si alguna pieza queda «esperando_redaccion», pide a la IA que escriba fabrica/redaccion/<slug>.md
#    siguiendo fabrica/encargos/<slug>.md, y continúa:
.venv/bin/python fabrica/ejecutar.py --continuar
# 3. Abre fabrica/index.html (el panel), decide cada página y guarda data/aprobaciones.json (ver «Aprobación humana»)
.venv/bin/python fabrica/ejecutar.py                  # aplica tus decisiones (estación 7)
# 4. Mira listas_para_publicar/ y publica tú lo que quieras.
.venv/bin/python fabrica/ejecutar.py --estado         # solo refresca el panel (tras tocar publicadas.csv / visitas.csv)
.venv/bin/python fabrica/pausa.py on|off|estado        # pausa de emergencia
.venv/bin/python fabrica/ejecutar.py --demanda fabrica/demo/demanda_demo.csv --espacio fabrica/demo/espacio   # demo aislada
```

## Reglas que garantiza

- **Cifras**: cada número del texto redactado debe existir en los datos oficiales de la pieza
  (se admiten años y enteros hasta 12). Un número inventado rechaza la pieza.
- **Texto único**: similitud de Jaccard de 4-gramas ≤ 0,30 con cualquier otra página aprobada.
  Un clon con el nombre cambiado da > 0,8 y se rechaza (hay un test).
- **Pensiones e impuestos**: bloqueados hasta que la fórmula figure en `formulas_verificadas.json` con
  URL del BOE/AEAT, artículo, vigencia y casos de prueba, y sus datos estén en `data/`.
- **Nada se publica sin tu OK**: pasar el control de calidad no basta; hace falta tu «aprobar» en el panel.
- **Sin red**: ninguna estación descarga nada salvo `--descargar` (solo dominios oficiales).
- La IA solo redacta: la selección, los datos, la maquetación y el control son scripts normales.

## Panel y aprobación humana (Fase 3 · pendiente de tu OK)

El panel es `fabrica/index.html`: ábrelo con doble clic (sin servidor). Lee `fabrica/estado.js`, que la fábrica
reescribe (de forma atómica) cada vez que actualiza `estado.json`. Si `estado.js` no existe, el panel enseña solo la demo.

Paso a paso:

1. `.venv/bin/python fabrica/ejecutar.py` (o con `--demanda ...`). Las páginas que pasan el control de calidad
   quedan **«aprobada» por la máquina y esperando tu OK**. No se empaqueta nada.
2. Abre `fabrica/index.html`: cada página trae ficha (fuente, fecha del dato, resultado del control), un extracto y un
   enlace a la página generada. Decide: **Aprobar**, **Rechazar** (comentario opcional) o **Pedir cambios** (comentario obligatorio).
3. Pulsa **Exportar decisiones** y guarda el fichero como `data/aprobaciones.json`
   (formato `{"version":1,"generado":...,"decisiones":[{"id","slug","lote","titulo","decision","comentario","fecha"}]}`).
4. `.venv/bin/python fabrica/ejecutar.py`. La estación 7 aplica lo decidido:
   - **aprobar** → `listas_para_publicar/<slug>/` (página + `ficha.json`). Publicar lo haces tú.
   - **rechazar / cambios** → la página sale del lote y su tema vuelve a la cola (`fabrica/cola_devuelta.json`).
     En la siguiente tanda el selector le da **prioridad** (respetando 5/día y 40 % por categoría) y el encargo de
     redacción incluye **literalmente tu comentario** como instrucción. El texto que rechazaste no se reutiliza.
   - sin decisión → la página sigue esperando; la estación no falla.
5. Mira `listas_para_publicar/`. Tras publicar, apúntalo en `data/publicadas.csv`.

Reglas de `aprobaciones.json`: el fichero con `"demo": true` se ignora entero (con aviso); JSON inválido o versión
desconocida → aviso de tipo «error» y no se hace nada; la decisión se busca por (`lote`, `slug`) y las de lotes o páginas
desconocidos se ignoran (y se cuentan); si hay varias para la misma página gana la de **fecha más reciente**. Repetir la
pasada es seguro: una decisión ya aplicada no se vuelve a aplicar. El fichero no se crea solo: lo descargas tú.

### Topes de IA

`config.json` → `"ia": {"tope_dia": 10, "tope_semana": 40}`. **Una tarea = un encargo de redacción a la IA** (se anota
en `fabrica/ia_uso.json`, que no se versiona: `{fecha, pieza, tipo}`). La **semana son los últimos 7 días naturales
incluyendo hoy** (ventana móvil; no depende del día de la semana en que ejecutes). Antes de crear un encargo nuevo, la
estación 5 comprueba ambos topes: si se alcanzan **no crea el encargo**, la pieza queda esperando, se anota un aviso
`pausa_tope` en el panel y se reintenta en la siguiente ejecución. Reescribir un encargo ya contado no gasta tope.
Si `ia_uso.json` estuviera corrupto, por prudencia tampoco se crean encargos (y se avisa).

### Dashboard: publicadas y visitas (las rellenas tú a mano)

La fábrica no publica ni mide nada. Para que el dashboard del panel tenga datos, rellena dos CSV (con cabecera):

```csv
# data/publicadas.csv  — una fila por página que HAS publicado
slug,url,fecha_publicacion
precio-vivienda-municipio-madrid,https://tu-dominio.es/vivienda/precio-vivienda-municipio-madrid/,2026-12-20

# data/visitas.csv  — visitas diarias por página (contador propio y anónimo de la web, que descarga scripts/leer_visitas.py; o clics de Search Console)
fecha,url_o_slug,visitas,origen
2026-12-21,https://tu-dominio.es/vivienda/precio-vivienda-municipio-madrid/,14,search_console
2026-12-21,precio-vivienda-municipio-madrid,3,alojamiento
```

Validación: se **ignoran** las filas con fecha mal formada (se espera `AAAA-MM-DD`), visitas que no sean un entero ≥ 0 o
una URL que no sea `https`; cada una genera un aviso «error» con el número de línea. `visitas_30d` cuenta los últimos 30
días naturales incluyendo hoy (`FABRICA_HOY` si está definida). `url_o_slug` puede ser una URL https, un slug o una ruta del contador (`/vivienda/x/`; el primer segmento `en-us`, `de`, `fr` o `it` da el país/idioma). Se cruza con `publicadas.csv` y con los slugs
conocidos para poner título y categoría. Tras editar los CSV: `.venv/bin/python fabrica/ejecutar.py --estado`.
**Nunca analítica con cookies.**

## Ficheros

- `config.json` — límites y umbrales · `temas_manuales.json` — temas de pensiones/impuestos
- `formulas_verificadas.json` — registro de fórmulas verificadas (vacío) · `redaccion/` — textos
- `registro.json` — historial de piezas con motivos y decisiones · `estado.json` / `estado.js` — lo que lee el panel (no se versionan)
- `ia_uso.json` — tareas de IA gastadas · `cola_devuelta.json` — temas que devolviste, con tus comentarios (no se versionan)
- `trabajo/<lote>/<pieza>/` — brief, datos, página, informe de calidad · `../listas_para_publicar/` — aprobadas por ti
- `../data/aprobaciones.json` (lo descargas del panel) · `../data/publicadas.csv` · `../data/visitas.csv` (los rellenas tú)
- `estado.py` — `--estado`: recalcula el estado sin ejecutar estaciones
