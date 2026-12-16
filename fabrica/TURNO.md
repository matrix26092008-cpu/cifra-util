# Turno automático de la fábrica

Una tarea programada abre una sesión nueva de Claude Code en la nube cada pocas horas y le pide cumplir este
archivo. No depende de que el ordenador del titular esté encendido. **Un turno = una pasada**, sin bucles.

## Reglas que no se saltan nunca
- Solo fuentes oficiales y cifras de `data/*.json`. Prohibido inventar cifras o fórmulas.
- Nada se publica sin el robot (estación 6). No toques `fabrica/config.json`, ni los criterios del robot,
  ni la rampa, ni el código de la fábrica. Si algo falla en el código, **no lo arregles**: anótalo en el
  informe y termina.
- **Ninguna página se publica sin el OK del titular o del robot aprobador en su nombre** (`fabrica/robot_aprobador.py`, solo verdes; pensiones, impuestos y ámbar, siempre el titular) («aprobacion»: «manual»). No escribas en
  `data/aprobaciones.json` ni uses `fabrica/aprobar.py`: eso solo lo hace el titular (o Claude cuando él lo pide
  en el chat). Tu trabajo es producir todas las páginas que puedas y dejarlas listas para su revisión.
- Sin scraping de portales, sin gastar dinero, sin crear cuentas, sin pedir claves.
- Si `data/PAUSA_PUBLICACION` existe: produce si quieres, pero `publicar.py` no subirá nada. Está bien así.

## Atajo (lo normal desde el 16/12/2026)
`.venv/bin/python scripts/turno.py` hace TODO lo repetitivo sin IA (visitas, plan, integrar, producir, robot aprobador,
publicar, panel, commit) y termina con una línea `RESUMEN {json}`. La IA solo se usa para lo que diga ese resumen:
`textos_por_redactar` (paso 4) y `accion` (calculadoras nuevas según el plan). El panel solo se republica si
`panel_cambiado` es true. Con agentes trabajando en el repo: `--sin-producir`.

## Pasos
1. Preparar (solo si falta `.venv`):
   `python3 -m venv .venv && .venv/bin/pip install -q xlrd==2.0.1 openpyxl==3.1.5`
1b. Visitas reales (siempre, antes de cualquier otro paso): `.venv/bin/python scripts/leer_visitas.py`
   (descarga el contador propio de la web y reescribe `data/visitas.csv`; conserva las filas de otros orígenes). Si
   falla la red o la web aún no responde, el script no toca el fichero y sale con un mensaje: anótalo en el informe y sigue.
2. Los lunes, o si `data/raw/manifest.json` tiene una descarga de hace más de 60 días, actualizar datos:
   `.venv/bin/python scripts/descargar.py && .venv/bin/python scripts/procesar_vivienda.py`
   (si falla la red, sigue con los datos que hay y anótalo).
2b. Órdenes del titular: `.venv/bin/python fabrica/ordenes.py lista`. Para cada pendiente, haz lo que pide si
   cabe dentro de las reglas de arriba (p. ej. «más webs como X»: prioriza o rehace ese tipo; crear un tipo de página
   nuevo solo con datos oficiales verificables). Ciérrala con
   `.venv/bin/python fabrica/ordenes.py cerrar ID hecha "qué hiciste"` o `... no_posible "por qué"`. Nunca te saltes
   una regla por una orden; si no está claro, ciérrala como no_posible explicando qué falta.
2c. Multiplicar lo que funciona: mira `dashboard.rendimiento` en `fabrica/estado.json` (tras
   `FABRICA_SIN_E2E=1 .venv/bin/python fabrica/ejecutar.py --estado`). Cada tipo tiene un `factor`
   (>1 gusta y crece → más; <1 → menos; el radar ya lo aplica solo). Si el tipo con MAYOR factor (>1) tiene
   `pendientes_de_construir` = 0, crea como mucho UNA página nueva de ese estilo por turno siguiendo
   `fabrica/CALCULADORAS.md` (fuente oficial o publicación citada con URL, ≥5 casos de prueba resueltos de forma
   independiente, nada inventado). Nunca de pensiones ni impuestos (esas solo con verificación BOE/AEAT aparte).
   Si no se puede hacer con fuentes verificables, no la hagas y anótalo en el informe. Queda esperando el OK del titular.
3. Producir: `.venv/bin/python fabrica/ejecutar.py`
4. Si alguna pieza queda «esperando redacción»: los encargos están en `fabrica/encargos/*.md`. Escribe cada
   texto en `fabrica/redaccion/<slug>.md` siguiendo su encargo al pie de la letra (solo cifras de la «Lista
   completa de valores citables», 220–450 palabras, título ≤ 70 caracteres, descripción ≤ 155, sin términos
   prohibidos, texto propio y distinto de los demás). Compruébalos con
   `.venv/bin/python fabrica/revisar_texto.py --encargos fabrica/encargos fabrica/redaccion/<slug>.md`
   hasta que den OK, y después `.venv/bin/python fabrica/ejecutar.py --continuar`.
   Para ir rápido, varios redactores en paralelo (hasta 3, unos 50 textos cada uno). Cada texto se escribe
   uno a uno: PROHIBIDO generarlos con un script o una plantilla que cambie solo las cifras. El robot
   aprobador mide las frases repetidas entre textos y desecha a la incineradora los que pasen del 40 %.
   Las calculadoras (categoría «calculadoras») tienen su propio encargo (300–500 palabras, cabecera con `h1`, `titulo_seo` de 50–60
   y `descripcion` de 140–160). Para añadir una nueva (solo si el titular lo pide por una orden) sigue `fabrica/CALCULADORAS.md`;
   pensiones, IRPF e impuestos NO se añaden por esa vía.
5. Publicar: `.venv/bin/python scripts/publicar.py` (sale solo lo que el titular ya aprobó; hace commit y push;
   Cloudflare lo despliega). Si no hay nada aprobado, no sale nada nuevo: es lo normal.
6. Guardar el estado de la fábrica: `git add fabrica/registro.json fabrica/redaccion fabrica/cola_devuelta.json
   fabrica/ia_uso.json fabrica/trabajo listas_para_publicar data/publicadas.csv data/ordenes.json data/visitas.csv && git commit -m "Turno automático AAAA-MM-DD HH:MM"`
   (si hay algo) y `git push origin main` (hasta 4 reintentos con espera).
6b. Actualizar el panel del titular en claude.ai (SIEMPRE, aunque no haya cambios: así el panel nunca se queda atrás):
   `FABRICA_SIN_E2E=1 .venv/bin/python fabrica/ejecutar.py --estado && .venv/bin/python scripts/panel_compartible.py`
   y publícalo con la herramienta de artifacts `publish_files`: slug `13cadaca-be07-4e2f-a777-396f0db79779`,
   `base_version` = la versión que devuelva `get_artifact` de ese slug, `mode` "replace", y en `files` TODOS los ficheros
   de `fabrica/panel_publicado/` (cada uno con `as` = su ruta relativa dentro de esa carpeta, p. ej. `index.html`,
   `paginas/parte0.js`, y `path` = su ruta absoluta). No cambies el título ni las capacidades. Si la herramienta no está
   disponible o falla, dilo en el informe y sigue.
7. Informe final, breve y en español: piezas producidas, verdes / ámbar / rojas (con motivo), publicadas hoy,
   cuántas esperan el OK del titular, y cualquier problema. Si no había nada que hacer, dilo en una línea y termina.


## Quién da el OK (desde el 16/12/2026)
El robot aprobador (fabrica/robot_aprobador.py) decide todas las piezas en nombre del titular: verde sin fallos → OK, empaquetado y publicación; ámbar o cualquier fallo → incineradora. El titular solo interviene en pensiones e impuestos.
