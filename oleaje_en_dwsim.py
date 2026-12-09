# Oleaje cuasi-estacionario: pegar en el Script Manager de DWSIM (IronPython)
from System import Environment
from System.IO import File, Path

M_BOG_NOM = 0.0507       # kg/s, BOG_IN de diseno
M_PROPANO_NOM = 0.064    # kg/s, corriente 16
M_RECICLO_NOM = 0.002233 # kg/s, corriente 15

# (tiempo [h], flujo de BOG [kg/s]) calculado por el modelo del estanque
SERIE = [
    (0.000, 0.050700),
    (0.167, 0.053119),
    (0.333, 0.066532),
    (0.500, 0.065135),
    (0.667, 0.059693),
    (0.833, 0.055773),
    (1.000, 0.055913),
    (1.167, 0.059231),
    (1.333, 0.062738),
    (1.500, 0.057819),
    (1.667, 0.059732),
    (1.833, 0.060737),
    (2.000, 0.061196),
    (2.167, 0.059799),
    (2.333, 0.061374),
    (2.500, 0.060548),
    (2.667, 0.063771),
    (2.833, 0.064059),
    (3.000, 0.060245),
    (3.167, 0.062978),
    (3.333, 0.062142),
    (3.500, 0.066650),
    (3.667, 0.062780),
    (3.833, 0.063408),
    (4.000, 0.062091),
    (4.167, 0.062648),
    (4.333, 0.056827),
    (4.500, 0.059744),
    (4.667, 0.056721),
    (4.833, 0.056918),
    (5.000, 0.062998),
    (5.167, 0.061393),
    (5.333, 0.062656),
    (5.500, 0.059597),
    (5.667, 0.062975),
    (5.833, 0.069829),
    (6.000, 0.063665),
    (6.167, 0.056725),
    (6.333, 0.059515),
    (6.500, 0.063808),
    (6.667, 0.057495),
    (6.833, 0.055978),
    (7.000, 0.054251),
    (7.167, 0.060487),
    (7.333, 0.056683),
    (7.500, 0.060103),
    (7.667, 0.057149),
    (7.833, 0.056430),
    (8.000, 0.061786),
    (8.167, 0.064300),
    (8.333, 0.060683),
    (8.500, 0.057908),
    (8.667, 0.054421),
    (8.833, 0.054496),
    (9.000, 0.058414),
    (9.167, 0.060185),
    (9.333, 0.062688),
    (9.500, 0.059016),
    (9.667, 0.053833),
    (9.833, 0.052397),
    (10.000, 0.065989),
    (10.167, 0.059600),
    (10.333, 0.058228),
    (10.500, 0.058075),
    (10.667, 0.064746),
    (10.833, 0.062765),
    (11.000, 0.067310),
    (11.167, 0.064710),
    (11.333, 0.063512),
    (11.500, 0.059977),
    (11.667, 0.060547),
    (11.833, 0.059931),
]

def obj(nombre):
    return Flowsheet.GetFlowsheetSimulationObject(nombre)

def resolver(m_bog):
    k = m_bog / M_BOG_NOM
    obj("BOG_IN").SetMassFlow(m_bog)
    obj("16").SetMassFlow(M_PROPANO_NOM * k)   # el propano sigue al BOG
    obj("15").SetMassFlow(M_RECICLO_NOM * k)   # estimacion del reciclo
    errores = Flowsheet.RequestCalculationAndWait()
    return errores is None or len(list(errores)) == 0

filas = ["t_h,BOG_kg_h,LCO2_kg_h,W_C1_kW,W_C2_kW,Q_condensador_kW,consumo_kWh_t,resuelto"]
for t, m_bog in SERIE:
    ok = resolver(m_bog)
    lco2 = obj("LCO2").GetMassFlow() * 3600
    w1 = obj("E1").EnergyFlow
    w2 = obj("E2").EnergyFlow
    qc = obj("E3").EnergyFlow
    consumo = (w1 + w2) / (lco2 / 1000.0)
    fila = "%.3f,%.2f,%.2f,%.4f,%.4f,%.4f,%.3f,%s" % (
        t, m_bog * 3600, lco2, w1, w2, qc, consumo, ok)
    filas.append(fila)
    Flowsheet.WriteMessage(fila)

resolver(M_BOG_NOM)  # volver al caso base

ruta = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.Desktop),
                    "resultados_oleaje_dwsim.csv")
File.WriteAllText(ruta, "\n".join(filas))
Flowsheet.WriteMessage("Listo. Resultados en " + ruta)
