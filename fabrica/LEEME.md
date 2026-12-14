# La fábrica

Produce páginas nuevas de forma controlada. Cada estación es un script independiente; la
fábrica se ejecuta **una vez** cada vez que la lanzas (no hay bucles ni tareas programadas).

```
data/demanda.csv ─► 1 Radar ─► 2 Selector ─► 3 Brief ─► 4 Datos ─► 5 Construcción ─► 6 Calidad ─► 7 Empaquetado ─► paquetes/<fecha>/<slug>/
                                                                         │  ▲
                                                     encargos/<slug>.md ◄┘  └─ redaccion/<slug>.md (texto de la IA)
```

| Estación | Qué hace | Puede rechazar por |
|---|---|---|
| 1 Radar | Lee `data/demanda.csv` (tu copia de Search Console o Google Trends) y agrupa las consultas por tema | — (las filas inválidas se descartan y se anotan) |
| 2 Selector | Ordena por demanda; máx. **5 páginas nuevas/día** y máx. **40 % por categoría** (= 2/día) | tema ya hecho, cupo, límite de categoría, tema bloqueado (pensiones/impuestos sin fórmula verificada) |
| 3 Brief | Define el **dato único** de la página | sin dato propio |
| 4 Datos | Valida las fuentes oficiales y prepara el recorte de datos de cada pieza | datos sin metadatos o descarga demasiado antigua |
| 5 Construcción | Monta la página con la plantilla común y el texto redactado | — (sin texto: deja un *encargo* y la pieza espera) |
| 6 Calidad (bloqueante) | 10 comprobaciones: fuente y fecha, aviso, tests, cifras del texto, texto único, duplicados, longitud, términos, HTML seguro, fórmulas BOE/AEAT | cualquiera que falle; el motivo queda en `registro.json` y `calidad.json` |
| 7 Empaquetado | Copia la página aprobada a `paquetes/<fecha>/<slug>/` con su ficha. **No publica** | — |

## Uso diario

```bash
# 1. Pega tus consultas en data/demanda.csv (columnas: fecha,consulta,impresiones,clics,visitas,interes_trends,origen)
#    También vale el CSV de «Consultas» que exporta Search Console tal cual.
.venv/bin/python fabrica/ejecutar.py                  # lote nuevo
# 2. Si alguna pieza queda «esperando_redaccion», pide a la IA que escriba fabrica/redaccion/<slug>.md
#    siguiendo fabrica/encargos/<slug>.md, y continúa:
.venv/bin/python fabrica/ejecutar.py --continuar
# 3. Revisa paquetes/<fecha>/ y publica tú lo que quieras.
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
- **Sin red**: ninguna estación descarga nada salvo `--descargar` (solo dominios oficiales).
- La IA solo redacta: la selección, los datos, la maquetación y el control son scripts normales.

## Ficheros

- `config.json` — límites y umbrales · `temas_manuales.json` — temas de pensiones/impuestos
- `formulas_verificadas.json` — registro de fórmulas verificadas (vacío) · `redaccion/` — textos
- `registro.json` — historial de piezas con motivos · `estado.json` — lo que leerá el panel (Fase 3)
- `trabajo/<lote>/<pieza>/` — brief, datos, página, informe de calidad · `paquetes/` — listo para publicar
