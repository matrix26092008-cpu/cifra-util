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
- [ ] euribor_revision_hipoteca (Euríbor oficial del Banco de España, serie descargada)
- [ ] hipoteca_variable_vs_fija (BdE)
- [ ] cuota_alquiler_vs_compra (con datos oficiales de valor tasado)
- [x] vacaciones_proporcionales (Estatuto de los Trabajadores, art. 38, BOE): hecha en la tanda 2 (fabrica/nuevas/vacaciones_proporcionales.json)
- [ ] dias_entre_fechas y plazos en días naturales
- [ ] porcentaje_variacion / regla de tres (aritmética, cita de fuente educativa oficial)
- [x] velocidad_media_viaje (tiempo/velocidad con paradas; DGT: descanso cada 2 h o 200 km, comprobado en revista.dgt.es): hecha en la tanda 2 (fabrica/nuevas/velocidad_media_viaje.json; necesita el dominio revista.dgt.es)
- [ ] huella de consumo de agua del hogar (fuente oficial de consumos)
- [x] calorias_actividad (Compendium 2024, DOI 10.1016/j.jshs.2023.10.010, 47 actividades con MET y código comprobados): hecha en la tanda 2 (fabrica/nuevas/calorias_actividad.json)
- [ ] peso de discos / barra para el gimnasio (aritmética)
- [x] tarjeta_revolving (simulador del Portal del Cliente Bancario del BdE): hecha en la tanda 2 (fabrica/nuevas/tarjeta_revolving.json)
- [ ] coste real de un préstamo con comisiones (TAE, BdE)
- [ ] crecimiento de un fondo indexado con inflación (CNMV)
- [ ] rentabilidad_bruta_alquiler (solo bruta: alquiler anual / precio, definición del Banco de España, Documentos Ocasionales 2432)
- [ ] cuánto cuesta un hijo (solo con estudio oficial verificable)
