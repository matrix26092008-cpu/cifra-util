# Cifra Útil — herramientas con datos oficiales

Web estática de herramientas sobre vivienda, pensiones e impuestos en España, y (fase 2) una
«fábrica» que las produce de forma controlada. Se publica gratis en Cloudflare Pages con un solo comando (`scripts/publicar.py`).

## Estado

| Fase | Contenido | Estado |
|---|---|---|
| 1 | Prototipo: comparador de precio del m² (vivienda y suelo) | hecho |
| 2 | Fábrica por estaciones (ver `fabrica/LEEME.md`) | hecho |
| 3 | Panel visual de la fábrica y aprobación humana (`fabrica/index.html`) | hecho |
| 4 | Publicación automática (Cloudflare Pages), aviso legal, privacidad, sitemap | falta conectar cuentas y datos del titular |

## Estructura

```
fuentes/fuentes.json        registro de fuentes oficiales, dominios permitidos y licencias
data/raw/                   ficheros oficiales descargados (no versionados) + manifest.json (sha256, fechas)
data/*.json                 datos procesados: CADA cifra con fuente, URL y periodo
data/alias_municipios.json  7 nombres de la fuente que no coinciden con el INE (revisados a mano)
data/informes/              diagnóstico del cruce de municipios
scripts/descargar.py        descarga SOLO de dominios oficiales (máx. 3 intentos por fichero)
scripts/procesar_vivienda.py  Excel -> JSON, sin corregir ni imputar cifras
scripts/validar_datos.py    falla si alguna cifra no tiene fuente, URL o periodo
scripts/construir.py        genera sitio/ (HTML autónomos, sin dependencias ni red)
web/plantilla/              plantilla común (huecos de anuncio y banner de cookies DESACTIVADOS)
web/herramientas/           código de cada herramienta
tests/                      tests con celdas reales de la fuente (Python) y del cálculo (Node)
ejemplos/ejemplos.csv       plantilla vacía para tus anotaciones manuales. NO se publica.
data/publicadas.csv         lo que HAS publicado (slug,url,fecha_publicacion): lo rellenas tú
data/visitas.csv            visitas por página (fecha,url_o_slug,visitas,origen): lo rellena scripts/leer_visitas.py con el contador propio y anónimo de la web (worker/), sin cookies
data/aprobaciones.json      tus decisiones exportadas del panel (no se crea solo)
listas_para_publicar/       páginas aprobadas (automática o manualmente); forman parte de la web publicada
fabrica/                    la fábrica de páginas y su panel (fabrica/index.html); ver fabrica/LEEME.md
sitio/                      la web tal cual se publica (Cloudflare Pages sirve esta carpeta)
scripts/publicar.py         fábrica → construir → comprobar → commit → push, en un solo comando
```

## Uso

```bash
python3 -m venv .venv && .venv/bin/pip install xlrd==2.0.1 openpyxl==3.1.5   # una vez
.venv/bin/python scripts/descargar.py          # baja los datos oficiales (necesita red)
.venv/bin/python scripts/procesar_vivienda.py  # genera data/*.json
./comprobar.sh                                 # valida, construye y pasa los tests (sin red)
```

Abre `sitio/index.html` en el navegador.

## Publicar (un solo comando)

```bash
.venv/bin/python scripts/publicar.py
```

Ejecuta la fábrica, reconstruye `sitio/`, valida datos y tests, comprueba el sitio (sin recursos externos, con
canónico y datos legales), anota las páginas nuevas en `data/publicadas.csv`, hace commit y `git push`.
Cloudflare Pages publica la carpeta `sitio/` en un minuto. Si algo falla, no sube nada.

Configuración una sola vez:
1. `web/plantilla/config.json`: `url_base` (p.ej. `https://cifra-util.pages.dev`) y `titular` (nombre y email;
   NIF y domicilio son obligatorios si activas anuncios).
2. Repositorio en GitHub como `origin` y, en Cloudflare: Workers & Pages → Create → Pages → conectar el
   repositorio; framework «None», build command vacío, output directory `sitio`.

Aprobación: con `"aprobacion": "automatica"` (fabrica/config.json) se publica todo lo que supera el control de
calidad; tus decisiones en `data/aprobaciones.json` mandan si existen. Con `"manual"`, solo lo que apruebes.

## Fase 3: panel y aprobación (modo manual)

Flujo con `"aprobacion": "manual"`:

1. `.venv/bin/python fabrica/ejecutar.py` — la fábrica prepara páginas; las que pasan el control de calidad esperan tu OK.
2. Abre `fabrica/index.html` en el navegador (doble clic) y decide cada página: aprobar, rechazar o pedir cambios.
3. **Exportar decisiones** y guarda el fichero como `data/aprobaciones.json`.
4. `.venv/bin/python fabrica/ejecutar.py` otra vez: lo aprobado se copia a `listas_para_publicar/<slug>/`;
   lo rechazado o con cambios vuelve a la cola con tu comentario (prioridad en la siguiente tanda).
5. Publica tú lo que quieras (copia a `sitio/<categoría>/<slug>/` y sube) y apúntalo en `data/publicadas.csv`.
   Si quieres ver visitas en el dashboard, añade filas a `data/visitas.csv` (Search Console «clics» o estadísticas sin
   cookies de tu alojamiento) y ejecuta `.venv/bin/python fabrica/ejecutar.py --estado`.

Topes de IA (`fabrica/config.json`): 10 tareas al día y 40 en los últimos 7 días (una tarea = un encargo de redacción);
al alcanzarlos la fábrica no crea más encargos y lo avisa en el panel. Detalle y formatos en `fabrica/LEEME.md`.

## Reglas de datos

- Solo fuentes oficiales (MIVAU vía su Boletín Estadístico, INE). Nada de portales inmobiliarios.
- Celdas «n.r», «n.s.», «.» (y las erratas «n,s,» y «,») se guardan como `null` con su código original.
- Las variaciones interanuales recalculadas coinciden (±0,1) con las publicadas por el Ministerio: lo comprueba un test.
- La estimación es solo `m² × €/m² medio de la zona`, mostrada siempre con su fórmula y el aviso
  «Referencia orientativa, no es una tasación».

## Condiciones de reutilización (resumen; detalle en `sitio/fuentes-y-licencias.html`)

- **Ministerio de Vivienda y Agenda Urbana**: reutilización libre, también comercial. Obligatorio citar
  «Origen de los datos: Ministerio de Vivienda y Agenda Urbana», indicar la fecha de última actualización,
  no desnaturalizar los datos ni sugerir patrocinio del Ministerio.
- **INE**: reutilización libre, también comercial, de lo que tenga como fuente original el INE. Citar
  «Elaboración propia con datos extraídos del sitio web del INE: www.ine.es», fecha de actualización,
  no desnaturalizar ni sugerir patrocinio.
