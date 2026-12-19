# Ideas de calculadoras (cola para que la fábrica no pare)

El turno horario coge de aquí la siguiente tanda cuando no hay calculadoras en curso. Cada tanda la hace un agente
siguiendo `fabrica/CALCULADORAS.md` (fuente oficial o DOI comprobado, ≥5 casos independientes). Si una no se puede
verificar, se marca `[descartada: motivo]` y no se hace. Nunca pensiones, IRPF ni impuestos por esta vía.

**Prioridad por visitas:** si un grupo de calculadoras recibe visitas reales (contador propio, sin contar las pruebas de
Claude), la siguiente tanda es de ese grupo: variantes por país/idioma, por comunidad autónoma o calculadoras vecinas.

## Primera tanda (en curso, 16/12/2026)
- prestamos: tae_desde_tin, prestamo_personal, amortizacion_anticipada, ratio_endeudamiento
- ahorro: deposito_plazo_fijo, ahorro_objetivo, inflacion_ipc, interes_legal_dinero
- salud: indice_masa_corporal, calorias_diarias, frecuencia_cardiaca_maxima, agua_diaria
- deporte/hogar: ritmo_carrera, consumo_electrico, coste_combustible_viaje, rentabilidad_alquiler

## Siguientes
- [ ] Variantes en en-us, de, fr e it de las de la primera tanda que salgan en verde (con la fuente oficial de cada país)
- [x] euribor_revision_hipoteca (Euríbor oficial del Banco de España, serie descargada con scripts/descargar_euribor_bde.py): hecha en la tanda 3 (fabrica/nuevas/euribor_revision_hipoteca.json; usa_datos euribor_bde)
- [x] hipoteca_variable_vs_fija (BdE, Portal del Cliente Bancario «Hipoteca a tipo fijo o variable» y simulador hipotecario): hecha como hipoteca_fija_vs_variable (fabrica/nuevas/hipoteca_fija_vs_variable.json; compara cuota fija con Euríbor+diferencial y da el Euríbor de equilibrio; reutiliza la cuota francesa de hipoteca_cuota_francesa)
- [ ] cuota_alquiler_vs_compra (con datos oficiales de valor tasado) [descartada alquiler_vs_compra (17/12/2026): ninguna fuente oficial abierta define esa comparación (el Portal del Cliente Bancario y el Documento Ocasional 2432 del Banco de España no la tratan: solo dan la cuota y el esfuerzo del alquiler); la cuota ya la da hipoteca_cuota_francesa y sumar gastos que escribe el usuario no aporta una fórmula verificable]
- [x] vacaciones_proporcionales (Estatuto de los Trabajadores, art. 38, BOE): hecha en la tanda 2 (fabrica/nuevas/vacaciones_proporcionales.json)
- [x] dias_entre_fechas y plazos en días naturales (Código Civil art. 5, BOE): hecha en la tanda 3 (fabrica/nuevas/dias_entre_fechas.json)
- [x] porcentaje_variacion / regla de tres (INE, Manual básico de estadística, cap. 6): hecha en la tanda 3 (fabrica/nuevas/porcentaje_variacion.json)
- [x] velocidad_media_viaje (tiempo/velocidad con paradas; DGT: descanso cada 2 h o 200 km, comprobado en revista.dgt.es): hecha en la tanda 2 (fabrica/nuevas/velocidad_media_viaje.json; necesita el dominio revista.dgt.es)
- [x] huella de consumo de agua del hogar: cubierta por gasto_agua_hogar
- [x] calorias_actividad (Compendium 2024, DOI 10.1016/j.jshs.2023.10.010, 47 actividades con MET y código comprobados): hecha en la tanda 2 (fabrica/nuevas/calorias_actividad.json)
- [ ] peso de discos / barra para el gimnasio (aritmética)
- [x] tarjeta_revolving (simulador del Portal del Cliente Bancario del BdE): hecha en la tanda 2 (fabrica/nuevas/tarjeta_revolving.json)
- [ ] coste real de un préstamo con comisiones (TAE, BdE)
- [ ] crecimiento de un fondo indexado con inflación (CNMV)
- [x] rentabilidad_bruta_alquiler: hecha (fabrica/nuevas/rentabilidad_bruta_alquiler.json) (solo bruta: alquiler anual / precio, definición del Banco de España, Documentos Ocasionales 2432)
- [ ] cuánto cuesta un hijo (solo con estudio oficial verificable)

## Ampliación (16/12/2026: «cada día exponencialmente más, de todos los tipos que se te ocurran»)
Cada una solo si hay fuente oficial o DOI verificable; si no, `[descartada: motivo]`.
### Dinero y hogar
- [ ] coste_luz_electrodomestico [descartada: duplicado exacto de consumo_electrico (misma fórmula, misma fuente IDAE y mismos datos de entrada)]
- [x] consumo_calefaccion_bomba_calor (IDAE, «Metodología de cálculo de ahorro de energía final… bombas de calor», 23/06/2025, PDF abierto y leído: tablas 1 y 2 y fórmulas CEFref/CEFpost): hecha (fabrica/nuevas/consumo_calefaccion_bomba_calor.json; sin refrigeración ni precios)
- [ ] placas_solares_ahorro / placas_solares_produccion (IDAE / PVGIS) [descartada (17/12/2026): PVGIS no publica una fórmula de producción que se pueda aplicar a mano: el manual abierto (joint-research-centre.ec.europa.eu) solo define pérdidas del sistema por defecto del 14 % y la potencia pico en STC, y la irradiación en el plano depende de la base de datos de radiación que solo calcula la herramienta; pvgis.ec.europa.eu no resuelve desde este entorno; inventar horas de sol o un rendimiento sería prohibido]
- [x] gasto_agua_hogar (INE, «Estadística sobre el Suministro y Saneamiento del Agua. Año 2024», nota de prensa ESSA2024 abierta: 128 l/hab/día y tabla por comunidades): hecha (fabrica/nuevas/gasto_agua_hogar.json; cifras en el módulo, hay que actualizarlas cuando el INE publique otro año)
- [x] reparto_gastos_compartidos (Código Civil arts. 393 y 395, BOE, presunción de partes iguales; saldos y pagos para saldar): hecha (fabrica/nuevas/reparto_gastos_compartidos.json)
- [x] precio_por_unidad (RD 3423/2000, BOE-A-2000-24118, art. 2.b y 3, texto consolidado abierto): hecha (fabrica/nuevas/precio_por_unidad.json)
- [x] descuento_y_recargo_precio (INE, Manual básico de estadística cap. 6 ap. 5 y 9: base del porcentaje y no sumar porcentajes sucesivos, PDF leído; hasta 4 ajustes, sin impuestos): hecha (fabrica/nuevas/descuento_y_recargo_precio.json; se solapa solo en parte con porcentaje_variacion modo «aplicar», que no encadena pasos) · [ ] IVA incluido/excluido [descartada: son impuestos, fuera de esta vía]
- [x] propina_division_cuenta (aritmética; respaldo: INE, Manual básico de estadística cap. 6; no recomienda ningún %): hecha (fabrica/nuevas/propina_division_cuenta.json)
- [x] regla_72 (Investor.gov/SEC, apartado Rule of 72, abierto; compara con ln2/ln(1+r)): hecha (fabrica/nuevas/regla_72.json)
- [x] valor_futuro_aportaciones (Finanzas para Todos: Cf = C0(1+r/n)^(nt), PDF abierto; variante con periodicidad anual/semestral/trimestral/mensual y aportación al inicio o final, distinta de interes_compuesto_aportaciones, que es solo mensual al final): hecha (fabrica/nuevas/valor_futuro_aportaciones.json)
- [ ] coste_oportunidad_alquiler_vs_inversion (CNMV)
- [ ] ahorro_cambio_tarifa_movil (aritmética)
### Coche y viajes
- [x] consumo_l_100km y km/l ↔ mpg (NIST SP 811 B.8 y HB 44; fueleconomy.gov no respondía): hecha como consumo_combustible_conversion (fabrica/nuevas/consumo_combustible_conversion.json; necesita el dominio www.nist.gov)
- [ ] coste_kilometro_coche (combustible + mantenimiento declarados por el usuario) [descartada (19/12/2026): no hay fuente oficial que defina el coste por kilómetro de un turismo particular; las búsquedas en DGT, IDAE, MITECO y Transportes solo dan el Observatorio de costes del transporte de viajeros en autocar (Ministerio de Transportes, costes €/km de autocares, no de turismos), precios de combustible por 100 km (MITECO) y kilómetros del parque (DGT); los métodos de amortización, seguro y mantenimiento por km solo constan en medios, aseguradoras y comparadores, que no valen como fuente]
- [x] coche_electrico_coste_carga como coste_carga_coche_electrico (IDAE, Guía Práctica de la Energía: coste = kWh × €/kWh; sin consumos de referencia porque el IDAE no los publica en lo que se pudo abrir; coches.idae.es no accesible): hecha (fabrica/nuevas/coste_carga_coche_electrico.json)
- [ ] distancia_frenado (DGT) [descartada: la DGT no publica ninguna fórmula ni tabla de distancia de frenado; solo da ejemplos sueltos y que no cuadran entre sí (revista DGT 2013: detención de 98 m a 120 km/h en seco; revista DGT 2020: 33 m de reacción + casi 81 m de frenado = 114 m), con tiempo de reacción de 0,75 s en la guía «La velocidad» y de 1 s en los reportajes; para frenar haría falta inventar un coeficiente de rozamiento]
- [x] emisiones_co2_trayecto (MITECO, Factores de emisión 2007-2025 V6, kg CO2e/km del año 2025 por tipo de vehículo; fichero oficial .xlsx abierto y leído celda a celda): hecha (fabrica/nuevas/emisiones_co2_trayecto.json; necesita el dominio www.miteco.gob.es)
- [ ] cambio_horario_jet_lag / diferencia horaria (IANA tz)
### Salud y deporte
- [ ] peso_ideal [descartada (19/12/2026): duplicado de indice_masa_corporal, que ya da el rango de peso saludable por talla (IMC 18,5 a 25 × talla², peso_min y peso_max); la ficha OMS «Obesity and overweight» (abierta) solo da sobrepeso ≥ 25 y obesidad ≥ 30; las fórmulas de peso ideal (Devine, Robinson…) no se han abierto con DOI]  (idea original: fórmulas publicadas con DOI) · grasa_corporal_navy [descartada: no se pudo abrir la fuente primaria (informes NHRC 84-11/84-29 de Hodgdon y Beckett, sin DOI; DTIC devuelve 403) y los coeficientes solo constan en webs secundarias]  · cintura_altura (NICE)
- [ ] semanas_embarazo y fecha probable de parto (regla de Naegele, SEGO/ACOG) — solo informativa [descartada (19/12/2026): ninguna fuente oficial o con DOI abierta enuncia la regla; la GPC de embarazo del Ministerio de Sanidad (PDF abierto) no la recoge, los resúmenes de Baskett y Nagele (BJOG 2000, DOI 10.1111/j.1471-0528.2000.tb11661.x) y de ACOG CO 700 (DOI 10.1097/AOG.0000000000002046) no dan la fórmula y sus textos completos están bloqueados; solo se comprobó en OMS (iris.who.int, «Neonatal and perinatal mortality», 2006) que la gestación se cuenta desde el primer día de la última regla y que 280-286 días son 40 semanas, lo que no basta para la regla de Naegele]
- [ ] pasos_a_km · calorias_caminar (Compendium 2024) [descartada: calorías al caminar ya las cubre calorias_actividad (códigos de caminar); el Compendium no trae longitud de paso ni pasos por km, y convertir pasos a km exigiría una longitud de paso sin fuente oficial o DOI abierto]
- [ ] vo2max_estimado (Cooper, DOI) [descartada: Cooper 1968 (JAMA 203:201-204, DOI 10.1001/jama.1968.03140030033008) no se puede abrir (JAMA devuelve 403) y la fórmula (distancia − 504,9)/44,73 solo se ha visto citada en artículos secundarios] · zonas_frecuencia_cardiaca (Karvonen) [descartada: duplicado de frecuencia_cardiaca_maxima, que ya da los latidos al 50-90 % de la reserva con Karvonen; el artículo de 1957 no tiene DOI]
- [ ] sueño_ciclos (solo con fuente sanitaria oficial)
- [x] proteina_diaria (EFSA, tabla 3 del Summary report abierto: PRI 0,83 y AR 0,66 g/kg, embarazo y lactancia): hecha (fabrica/nuevas/proteina_diaria.json; necesita el dominio www.efsa.europa.eu) · [x] alcohol_unidades (Ministerio de Sanidad: 1 UBE = 10 g, límites 20 g/día hombres y 10 g/día mujeres, informe 2020 abierto; densidad del etanol 0,7893 g/cm³ de PubChem/NIH): hecha (fabrica/nuevas/alcohol_unidades.json; necesita el dominio www.sanidad.gob.es)
- [ ] peso_discos_barra [descartada: la fuente de pesos de barra y discos (IWF, iwf.sport) devuelve 403 y no se pudo abrir ni comprobar] · 1rm variantes de fórmula (Epley, Brzycki con DOI)
### Trabajo y estudios
- [x] nota_media_ponderada · nota_necesaria_examen (RD 1125/2003 art. 5.3, BOE): hecha (fabrica/nuevas/nota_media_ponderada.json)
- [x] nota_selectividad_pau como nota_acceso_universidad (RD 534/2024, BOE-A-2024-11858, arts. 14, 15 y 22, texto consolidado abierto; ponderaciones las escribe el usuario): hecha (fabrica/nuevas/nota_acceso_universidad.json)
- [x] horas_trabajadas y horas extra (aritmética; ET arts. 34 y 35, BOE-A-2015-11430, texto consolidado abierto): hechas como dos calculadoras (fabrica/nuevas/horas_trabajadas.json y horas_extra.json)
- [x] salario_hora_anual (ET arts. 34 y 31, BOE, abiertos y comprobados): hecha (fabrica/nuevas/salario_hora_anual.json)
- [x] preaviso_y_finiquito_dias (solo días, ET BOE; sin impuestos): hecha como preaviso_dias (fabrica/nuevas/preaviso_dias.json; ET arts. 49.1.c, 49.1.d, 53.1.c y 53.2, texto consolidado BOE abierto; sin finiquito ni importes)
- [x] dias_habiles como dias_habiles_entre_fechas (BOE-A-2025-21667 y BOE-A-2026-21254, anexos abiertos; solo festivos comunes a las 19 columnas, 2026 y 2027; festivos propios del usuario): hecha (fabrica/nuevas/dias_habiles_entre_fechas.json)
### Matemáticas y conversiones
- [x] conversor_unidades (SI, BIPM + NIST) · temperatura · longitud · peso · volumen: hecha (fabrica/nuevas/conversor_unidades.json; necesita los dominios www.bipm.org y www.nist.gov); cocina pendiente
- [ ] porcentaje_de_un_numero [descartada: duplicado de porcentaje_variacion, cuyo modo «parte» (total · p/100, «cuánto es el 20 % de una cantidad») y «aplicar» (aumento/descuento porcentual) ya lo cubren, con la misma fuente INE] · aumento_porcentual [descartada: ya está en porcentaje_variacion, modo «aplicar»] · media_mediana_moda (INE)
- [x] area_perimetro_figuras (RD 157/2022 y RD 217/2022, BOE) · volumen_figuras (RD 217/2022) · teorema_pitagoras («relación pitagórica», RD 217/2022): hechas (fabrica/nuevas/area_perimetro_figuras.json, volumen_figuras.json, teorema_pitagoras.json)
- [x] edad_exacta (Código Civil art. 5.1, de fecha a fecha): hecha (fabrica/nuevas/edad_exacta.json)
- [ ] dias_hasta_fecha [descartada: duplicado de dias_entre_fechas, que ya calcula los días entre cualquier par de fechas, incluida «hoy → fecha» si el usuario pone hoy, y figura con la búsqueda «cuántos días faltan para una fecha»] · [x] semana_del_año como semana_del_anio (ISO 8601, texto reproducido en NIST FIPS PUB 4-1, cláusula 3.17, PDF abierto y comprobado; la norma ISO original es de pago y devuelve 403): hecha (fabrica/nuevas/semana_del_anio.json; necesita el dominio nvlpubs.nist.gov)
- [x] numeros_romanos (RD 126/2014, BOE: «La numeración romana»; reglas de escritura = convención estándar, no del BOE): hecha (fabrica/nuevas/numeros_romanos.json) · [ ] base_binaria_hex [descartada (19/12/2026): el único recurso oficial abierto (INTEF, Aula en Abierto, «El código binario») explica el binario posicional y los bytes, pero no la conversión a octal ni hexadecimal; las páginas de Procomún que sí la tratan devuelven 500/bloqueo del cortafuegos del INTEF desde este entorno y no pudieron leerse]
### Por país (variantes)
- [x] Variantes en-us, de, fr, it de calorias_actividad (libras/kg en en-us): hechas (fabrica/nuevas/calorias_actividad__<loc>.json); ya existían las de imc, 1rm, ritmo_carrera, frecuencia_cardiaca_maxima y calorias_diarias; agua_diaria y proteina_diaria aún sin variantes
- [ ] Cada calculadora verde → en-us, de, fr, it con la fuente oficial del país (unidades imperiales en en-us).

- [ ] tiempo_carrera_prediccion (Riegel) [descartada: duplicado de ritmo_carrera, que ya predice el tiempo en otra distancia con Riegel T2 = T1·(D2/D1)^1,06]
- [x] media_mediana_moda (INE, Manual básico de Estadística, cap. 8, PDF abierto: media, mediana y moda con sus ejemplos): hecha (fabrica/nuevas/media_mediana_moda.json)

## Tanda 19/12/2026 (agente calcD)
- [x] dias_permiso_nacimiento (Estatuto de los Trabajadores art. 48.4 y 48.6, texto consolidado del BOE abierto y leído, actualización 25/11/2026; fechas de fecha a fecha, CC art. 5): hecha (fabrica/nuevas/dias_permiso_nacimiento.json; solo semanas y fechas; sin hospitalización tras el parto, adopción ni importes)
- [x] interes_simple (Banco de España, Portal del Cliente Bancario «Cuestiones generales» y Finanzas para Todos «Interés simple e interés compuesto», ambos abiertos: definición y ejemplos anuales, sin fórmula escrita; años completos): hecha (fabrica/nuevas/interes_simple.json)

## Tanda 19/12/2026 (agente calcF)
- [x] tiempo_hasta_objetivo_ahorro_con_interes (Finanzas para Todos, CNMV y Banco de España, actividad «Cálculo de ahorro e intereses», PDF abierto y leído: Cf = C0 (1 + r/n)^(n·t); la página «Calculadora ahorrar para un objetivo» abierta solo da la cuota, no el plazo): hecha (fabrica/nuevas/tiempo_hasta_objetivo_ahorro_con_interes.json; no duplica ahorro_objetivo, que calcula la cuota para un plazo en años, esta calcula los meses para una cuota dada; 9 casos con simulación Decimal y logaritmos)
- [ ] ritmo_natacion / ritmo_ciclismo [descartada (19/12/2026): se abrieron rfen.es, worldaquatics.com y uci.org y ninguna define ritmo por 100 m ni velocidad media en km/h (solo noticias y reglamentos de competición); además es la misma aritmética tiempo/distancia que ya cubren ritmo_carrera y velocidad_media_viaje, así que no aporta una calculadora distinta verificable]
- [ ] gasto_energetico_basal (Harris-Benedict revisada, Roza y Shizgal 1984) [descartada (19/12/2026): duplicado de calorias_diarias, que ya da el metabolismo basal (TMB) en kcal/día con Mifflin-St Jeor y el gasto total por nivel de actividad; cambiar de ecuación no crea una calculadora distinta]
- [ ] plusvalia_inmueble_simple [descartada (19/12/2026): la ganancia patrimonial por transmisión de un inmueble es un concepto del IRPF y las reglas de la fábrica prohíben impuestos, IRPF y plusvalías por esta vía; además una resta precio de venta − compra − gastos no sigue la definición de la AEAT (valores de adquisición y transmisión con gastos y tributos inherentes, amortizaciones), y no se abrió una fuente de la AEAT que respalde esa resta tal cual, por lo que sería engañosa]
