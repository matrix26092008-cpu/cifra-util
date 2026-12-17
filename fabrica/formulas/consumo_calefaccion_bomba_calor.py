"""Consumo eléctrico de una bomba de calor para calefacción y agua caliente (ACS) frente al sistema anterior.

Fuente oficial: IDAE, «Metodología de cálculo de ahorro de energía final en el ámbito de la Directiva de Eficiencia Energética.
Instalación de bombas de calor» (Guías y metodologías 003, 23/06/2025),
https://www.idae.es/sites/default/files/estudios_informes_y_estadisticas/Metodologia_IDAE_reporte_ahorros_art-8_DEE_Bombas_de_calor.pdf

    consumo con bomba   = Et_calef / Rdto_calef + Et_ACS / Rdto_ACS            (Rdto = rendimiento medio estacional, SCOP)
    consumo de referencia = (Et_calef + Et_ACS) / Eff_sistema_anterior
    ahorro = consumo de referencia − consumo con bomba

Et es la energía térmica demandada (no cambia al cambiar de sistema). Rendimientos medios estacionales de la Tabla 1 «en ausencia de
esta información»: aerotermia 3,73 (calefacción) y 2,71 (ACS); geotermia 4,81 y 3,40; hidrotermia 4,50 (sin valor de ACS). Eficiencias de
referencia de la Tabla 2: caldera 89 %, resistencia eléctrica 100 %, bomba aerotérmica 260 %, geotérmica «ground source» 320 % y
«groundwater» 360 %. Con tecnologia = «propio» se usa el SCOP del equipo (ficha del fabricante) para calefacción y ACS.
"""
RDTO = {"aerotermia": (3.73, 2.71), "geotermia": (4.81, 3.40), "hidrotermia": (4.50, None)}
EFF_ANTERIOR = {"caldera": 0.89, "resistencia": 1.00, "aerotermica": 2.60, "geotermia_suelo": 3.20, "geotermia_agua": 3.60}
LIM = 1e7


def _num(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and x == x


def detalle(demanda_calefaccion_kwh, demanda_acs_kwh, tecnologia, sistema_anterior, scop_propio=None):
    if not (_num(demanda_calefaccion_kwh) and 0 <= demanda_calefaccion_kwh <= LIM):
        raise ValueError("demanda_calefaccion_kwh")
    if not (_num(demanda_acs_kwh) and 0 <= demanda_acs_kwh <= LIM):
        raise ValueError("demanda_acs_kwh")
    if demanda_calefaccion_kwh + demanda_acs_kwh <= 0:
        raise ValueError("demanda_calefaccion_kwh")
    if sistema_anterior not in EFF_ANTERIOR:
        raise ValueError("sistema_anterior")
    if tecnologia == "propio":
        if not (_num(scop_propio) and 1 <= scop_propio <= 10):
            raise ValueError("scop_propio")
        r_cal = r_acs = float(scop_propio)
    elif tecnologia in RDTO:
        r_cal, r_acs = RDTO[tecnologia]
        if r_acs is None and demanda_acs_kwh > 0:
            raise ValueError("demanda_acs_kwh")
    else:
        raise ValueError("tecnologia")
    c_cal = demanda_calefaccion_kwh / r_cal
    c_acs = demanda_acs_kwh / r_acs if demanda_acs_kwh > 0 else 0.0
    bomba = c_cal + c_acs
    eff = EFF_ANTERIOR[sistema_anterior]
    anterior = (demanda_calefaccion_kwh + demanda_acs_kwh) / eff
    return {"consumo_bomba": bomba, "consumo_bomba_calefaccion": c_cal, "consumo_bomba_acs": c_acs, "consumo_anterior": anterior,
            "ahorro_kwh": anterior - bomba, "ahorro_pct": (anterior - bomba) / anterior * 100,
            "scop_calefaccion": r_cal, "scop_acs": r_acs if demanda_acs_kwh > 0 else None, "eficiencia_anterior_pct": eff * 100,
            "demanda_total": demanda_calefaccion_kwh + demanda_acs_kwh}


def calcular(demanda_calefaccion_kwh, demanda_acs_kwh, tecnologia, sistema_anterior, scop_propio=None):
    """kWh de electricidad al año que consume la bomba de calor."""
    return detalle(demanda_calefaccion_kwh, demanda_acs_kwh, tecnologia, sistema_anterior, scop_propio)["consumo_bomba"]
