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
- [ ] hipoteca_variable_vs_fija (BdE)
- [ ] cuota_alquiler_vs_compra (con datos oficiales de valor tasado)
- [x] vacaciones_proporcionales (Estatuto de los Trabajadores, art. 38, BOE): hecha en la tanda 2 (fabrica/nuevas/vacaciones_proporcionales.json)
- [x] dias_entre_fechas y plazos en días naturales (Código Civil art. 5, BOE): hecha en la tanda 3 (fabrica/nuevas/dias_entre_fechas.json)
- [x] porcentaje_variacion / regla de tres (INE, Manual básico de estadística, cap. 6): hecha en la tanda 3 (fabrica/nuevas/porcentaje_variacion.json)
- [x] velocidad_media_viaje (tiempo/velocidad con paradas; DGT: descanso cada 2 h o 200 km, comprobado en revista.dgt.es): hecha en la tanda 2 (fabrica/nuevas/velocidad_media_viaje.json; necesita el dominio revista.dgt.es)
- [ ] huella de consumo de agua del hogar (fuente oficial de consumos)
- [x] calorias_actividad (Compendium 2024, DOI 10.1016/j.jshs.2023.10.010, 47 actividades con MET y código comprobados): hecha en la tanda 2 (fabrica/nuevas/calorias_actividad.json)
- [ ] peso de discos / barra para el gimnasio (aritmética)
- [x] tarjeta_revolving (simulador del Portal del Cliente Bancario del BdE): hecha en la tanda 2 (fabrica/nuevas/tarjeta_revolving.json)
- [ ] coste real de un préstamo con comisiones (TAE, BdE)
- [ ] crecimiento de un fondo indexado con inflación (CNMV)
- [ ] rentabilidad_bruta_alquiler (solo bruta: alquiler anual / precio, definición del Banco de España, Documentos Ocasionales 2432)
- [ ] cuánto cuesta un hijo (solo con estudio oficial verificable)

## Ampliación (16/12/2026: «cada día exponencialmente más, de todos los tipos que se te ocurran»)
Cada una solo si hay fuente oficial o DOI verificable; si no, `[descartada: motivo]`.
### Dinero y hogar
- [ ] coste_luz_electrodomestico [descartada: duplicado exacto de consumo_electrico (misma fórmula, misma fuente IDAE y mismos datos de entrada)]
- [ ] consumo_calefaccion / bomba de calor (IDAE)
- [ ] placas_solares_ahorro (IDAE / PVGIS de la Comisión Europea)
- [ ] gasto_agua_hogar (litros/persona/día: INE Encuesta del agua)
- [ ] reparto_gastos_compartidos (aritmética)
- [x] precio_por_unidad (RD 3423/2000, BOE-A-2000-24118, art. 2.b y 3, texto consolidado abierto): hecha (fabrica/nuevas/precio_por_unidad.json)
- [ ] descuento_y_recargo / IVA incluido-excluido con tipos del BOE (solo cálculo del precio, no declaración)
- [x] propina_division_cuenta (aritmética; respaldo: INE, Manual básico de estadística cap. 6; no recomienda ningún %): hecha (fabrica/nuevas/propina_division_cuenta.json)
- [x] regla_72 (Investor.gov/SEC, apartado Rule of 72, abierto; compara con ln2/ln(1+r)): hecha (fabrica/nuevas/regla_72.json)
- [x] valor_futuro_aportaciones (Finanzas para Todos: Cf = C0(1+r/n)^(nt), PDF abierto; variante con periodicidad anual/semestral/trimestral/mensual y aportación al inicio o final, distinta de interes_compuesto_aportaciones, que es solo mensual al final): hecha (fabrica/nuevas/valor_futuro_aportaciones.json)
- [ ] coste_oportunidad_alquiler_vs_inversion (CNMV)
- [ ] ahorro_cambio_tarifa_movil (aritmética)
### Coche y viajes
- [x] consumo_l_100km y km/l ↔ mpg (NIST SP 811 B.8 y HB 44; fueleconomy.gov no respondía): hecha como consumo_combustible_conversion (fabrica/nuevas/consumo_combustible_conversion.json; necesita el dominio www.nist.gov)
- [ ] coste_kilometro_coche (combustible + mantenimiento declarados por el usuario)
- [ ] coche_electrico_coste_carga (IDAE)
- [ ] distancia_frenado (DGT)
- [ ] emisiones_co2_trayecto (MITECO factores de emisión)
- [ ] cambio_horario_jet_lag / diferencia horaria (IANA tz)
### Salud y deporte
- [ ] peso_ideal (fórmulas publicadas con DOI) · grasa_corporal_navy [descartada: no se pudo abrir la fuente primaria (informes NHRC 84-11/84-29 de Hodgdon y Beckett, sin DOI; DTIC devuelve 403) y los coeficientes solo constan en webs secundarias]  · cintura_altura (NICE)
- [ ] semanas_embarazo y fecha probable de parto (regla de Naegele, SEGO/ACOG) — solo informativa
- [ ] pasos_a_km · calorias_caminar (Compendium 2024)
- [ ] vo2max_estimado (Cooper, DOI) · zonas_frecuencia_cardiaca (Karvonen, DOI)
- [ ] sueño_ciclos (solo con fuente sanitaria oficial)
- [ ] proteina_diaria (EFSA) · alcohol_unidades (Ministerio de Sanidad UBE)
- [ ] peso_discos_barra [descartada: la fuente de pesos de barra y discos (IWF, iwf.sport) devuelve 403 y no se pudo abrir ni comprobar] · 1rm variantes de fórmula (Epley, Brzycki con DOI)
### Trabajo y estudios
- [x] nota_media_ponderada · nota_necesaria_examen (RD 1125/2003 art. 5.3, BOE): hecha (fabrica/nuevas/nota_media_ponderada.json)
- [ ] nota_selectividad_pau (fórmula oficial del Ministerio/BOE)
- [ ] horas_trabajadas y horas extra (aritmética; límites ET art. 35 BOE)
- [x] salario_hora_anual (ET arts. 34 y 31, BOE, abiertos y comprobados): hecha (fabrica/nuevas/salario_hora_anual.json)
- [ ] preaviso_y_finiquito_dias (solo días, ET BOE; sin impuestos)
- [ ] dias_habiles (calendario laboral oficial BOE)
### Matemáticas y conversiones
- [x] conversor_unidades (SI, BIPM + NIST) · temperatura · longitud · peso · volumen: hecha (fabrica/nuevas/conversor_unidades.json; necesita los dominios www.bipm.org y www.nist.gov); cocina pendiente
- [ ] porcentaje_de_un_numero · aumento_porcentual · media_mediana_moda (INE)
- [x] area_perimetro_figuras (RD 157/2022 y RD 217/2022, BOE) · volumen_figuras (RD 217/2022) · teorema_pitagoras («relación pitagórica», RD 217/2022): hechas (fabrica/nuevas/area_perimetro_figuras.json, volumen_figuras.json, teorema_pitagoras.json)
- [x] edad_exacta (Código Civil art. 5.1, de fecha a fecha): hecha (fabrica/nuevas/edad_exacta.json)
- [ ] dias_hasta_fecha · semana_del_año (ISO 8601)
- [x] numeros_romanos (RD 126/2014, BOE: «La numeración romana»; reglas de escritura = convención estándar, no del BOE): hecha (fabrica/nuevas/numeros_romanos.json) · [ ] base_binaria_hex
### Por país (variantes)
- [ ] Cada calculadora verde → en-us, de, fr, it con la fuente oficial del país (unidades imperiales en en-us).
