# Calculadoras de la fábrica

La fábrica produce calculadoras con el mismo circuito que las páginas de vivienda:
catálogo → brief → datos → construcción → **control de calidad bloqueante** → esperan el OK del titular → publicación.
Categoría del catálogo: `calculadoras` (página en `/calculadoras/<slug>/`; índice en `/calculadoras/`).

## Piezas de cada calculadora

| Qué | Dónde |
|---|---|
| Tema (catálogo) | `fabrica/temas_manuales.json`: `id` (`calc-…`), `categoria: "calculadoras"`, `tipo: "calculadora"`, `formula` (id del registro), `slug`, `titulo_provisional`, `palabras_clave` |
| Registro de la fórmula | `fabrica/formulas_calculadoras.json` (NO `formulas_verificadas.json`, que es solo para pensiones e impuestos) |
| Módulo de referencia en Python | `fabrica/formulas/<modulo>.py` con `calcular(**entrada)` (número principal) y `detalle(**entrada)` (dict con todas las salidas) |
| La MISMA lógica en JavaScript | `fabrica/calculadoras/<id>/puro.js` (sin DOM: define `calcular(e)` y `detalle(e)`; si usa datos, lee la variable global `DATOS`) |
| Formulario y pantalla | `fabrica/calculadoras/<id>/formulario.html` y `ui.js` (ayudas comunes en `calculadoras/comun_ui.js`) |
| Textos fijos de la página | `fabrica/calculadoras/<id>/meta.json`: `nombre_corto`, `app_categoria`, `aviso_titulo`, `aviso_texto`, `nota_metodo` (debe incluir «Tu caso concreto puede variar.»), `formula_html` |
| Texto redactado (300–500 palabras) | `fabrica/redaccion/<slug>.md` (lo escribe una IA o una persona a partir del encargo en `fabrica/encargos/<slug>.md`) |
| Pruebas | `tests/test_calculadoras.py` |

La plantilla común de la página es `fabrica/plantillas/calculadora.html`; la construye la estación 5
(`construir_calculadora`). Los datos oficiales que necesite (como en la calculadora de vivienda) se incrustan en la
página como JSON (`<script id="calc-datos">`): **sin fetch, sin recursos externos, sin cookies**.

## Cómo añadir una calculadora nueva (cuando el titular lo pide por una orden)

1. **Fuente.** Solo fuentes oficiales (Banco de España, CNMV, Ministerio de Vivienda, INE, BOE, AEAT…). Si no existe fuente
   oficial (p. ej. el 1RM), vale una publicación científica con cita completa y enlace estable (DOI): el registro lo marca como
   `tipo_fuente: "publicacion_cientifica"` y la página dice «no organismo oficial». Prohibido inventar cifras o fórmulas.
   Comprueba la fuente de verdad (abre la página o el DOI) antes de citarla.
2. **Registro.** Añade la entrada a `formulas_calculadoras.json`: `id`, `descripcion`, `fuente`, `url_fuente` (https; dominio de
   `dominios_oficiales`, o `doi.org` para publicaciones), `tipo_fuente`, `formula` (texto), `verificado_el`, `modulo`,
   `avisos_obligatorios` (frases que la página debe contener, p. ej. «La rentabilidad no está garantizada»), `casos_prueba`
   y, si usa datos de `data/`, `usa_datos` (conjunto que se incrusta como `DATOS`: `"vivienda"` —también `true` o la lista de ficheros de vivienda— o `"ipc_espana"`; uno nuevo se añade en `lib/calculadoras.py`: `datos_calculadora`). Si hace falta un dominio nuevo, añádelo a `dominios_oficiales` solo si es oficial.
3. **Casos de prueba (≥ 5).** Cada uno: `entrada`, `esperado` (número principal), `esperado_detalle` (opcional, el resto de salidas)
   y `origen` (de dónde sale). **El esperado sale de un cálculo INDEPENDIENTE** (un ejemplo oficial, un valor conocido, una
   simulación mes a mes, aritmética a mano), **nunca copiado del propio módulo**. Incluye casos límite (tipo 0, sin dato…).
4. **Módulo Python** `fabrica/formulas/<modulo>.py` y **JavaScript** `puro.js` con la misma lógica. Validan la entrada
   (Python lanza `ValueError`; JS devuelve `{error: "..."}`).
5. **Pantalla.** `formulario.html`, `ui.js` y `meta.json`. Reglas: sin valores por defecto inventados (los ejemplos precargados
   se rotulan como ejemplo; los gastos o porcentajes que decide el usuario van vacíos o a 0), aviso orientativo visible,
   nota de método con «Tu caso concreto puede variar.».
6. **Tema** en `temas_manuales.json` (ver tabla) con `palabras_clave` para que el radar lo asigne.
7. El **radar** (e1) incluye siempre las calculadoras del catálogo; el **selector** (e2) las bloquea (sin gastar cupo) si la
   fórmula no está registrada completa. Ejecuta `ejecutar.py`; la estación 5 dejará un encargo en `fabrica/encargos/<slug>.md`.
8. **Texto** `fabrica/redaccion/<slug>.md` con la cabecera del encargo (`tema`, `titulo`, `h1` ≤ 70 caracteres,
   `titulo_seo` de **50 a 60**, `descripcion` de **140 a 160**, `entradilla`, `periodo_datos`, `redactado_por`, `fecha`).
   300–500 palabras, propio, con la fórmula, un **ejemplo resuelto con los números de un caso de prueba** y los límites. Solo puede
   citar cifras de los casos de prueba y de la fórmula/fuente (la lista va en el encargo), enteros hasta 12 y años. Compruébalo con
   `.venv/bin/python fabrica/revisar_texto.py --encargos fabrica/encargos fabrica/redaccion/<slug>.md` (valida también las longitudes de SEO).
9. `ejecutar.py --continuar`. Si el robot da VERDE, la pieza **espera el OK del titular** (`aprobacion: "manual"`); con ROJO se
   rechaza con el motivo. Nada se publica sin OK.
10. Añade tests en `tests/test_calculadoras.py` (al menos que un caso erróneo da rojo, ya cubierto de forma genérica).

## Control de calidad (estación 6) para calculadoras

Todo fallo de estas comprobaciones es **ROJO** (no hay ámbar):
- `formula_calc`: la fórmula está registrada con fuente + URL permitida + tipo, ≥ 5 casos y `verificado_el`; los casos dan el
  esperado (tolerancia 0,01) en el módulo Python.
- `js_calc`: los mismos casos, ejecutados con **node** sobre el JavaScript de la PÁGINA, dan el esperado y lo mismo que Python.
- `fuente_oficial` (la página enlaza la fuente; si es publicación científica lo dice), `fecha_vigencia` (fecha de comprobación,
  y trimestre y fechas de la fuente si usa datos), `nota_metodo` (nota de método + avisos propios), `aviso`, `seo`
  (title 50–60, description 140–160, un H1, canonical, Open Graph, JSON-LD), `cifras`, `longitud`, `terminos`, `html_seguro`
  (sin recursos externos ni huecos de plantilla), `texto_unico`, `sin_duplicados`, `tests`.

## Lo que NO se añade por esta vía

**Pensiones, IRPF e impuestos** no son calculadoras de esta categoría: requieren verificación aparte contra el BOE o la AEAT
(`formulas_verificadas.json`, vigencia, artículo, casos oficiales) y la aprobación obligatoria del titular. No registres aquí
fórmulas de esos ámbitos aunque «sean solo una calculadora».

## Datos que cambian

La calculadora de vivienda incrusta los últimos 8 trimestres de `data/vivienda_valor_tasado*.json` y usa siempre el último. Sus casos
de prueba llevan `periodo`, así que siguen siendo válidos mientras ese trimestre esté entre los incrustados; cuando salga
de la ventana el robot dará rojo y habrá que renovar los casos con valores del último trimestre (leídos a mano del fichero oficial).
