# Proyecto-IIQ3843
Transporte criogénico de CO2

# 1. Tecnología e impacto en la transición energética

La captura y almacenamiento de carbono (CCS) permite reducir emisiones de procesos que no pueden electrificarse fácilmente. Cuando el sitio de captura y el de almacenamiento están lejos, una opción es transportar el CO₂ líquido en buques. Hoy se hace a 15–19 bar [3]; Seo et al. encontraron que 15 bar (−27 °C) minimiza el costo de ciclo de vida de la cadena [1]. El proyecto Northern Lights usa buques de 7.500 m³ con dos estanques tipo C de 3.750 m³, diseñados para un máximo de 19 bar(g) y una temperatura mínima de −35 °C [5, 6].

Aunque el estanque esté aislado, el calor del ambiente evapora parte de la carga. Ese vapor (boil-off gas, BOG) hace subir la presión, y si no se retira se excede el límite de diseño. La solución es extraerlo, comprimirlo, enfriarlo y devolverlo al estanque como líquido (relicuefacción) [2]. La literatura estima una tasa de evaporación de 0,12 %/día de la carga [7]. Lee et al. comparan cuatro procesos de relicuefacción y consideran apropiado un ciclo externo cerrado de refrigeración, con CO₂ como refrigerante de desempeño similar al propano [2]. El proceso modelado aquí es de ese tipo, con propano como refrigerante.

La relicuefacción consume energía (aquí ~45 kWh por tonelada de CO₂ devuelta al estanque), y esa energía reduce el beneficio climático de la cadena. Conocer cuánto varía esa demanda durante el viaje es necesario para dimensionar los equipos. El mismo problema aparece en el transporte de hidrógeno líquido, donde la autopresurización de los estanques por calor residual está estudiada desde hace décadas [4], y por eso el método de este proyecto es transferible a la cadena del hidrógeno.

# 2. Brecha, modificación y resultado

* Brecha: Los trabajos revisados [1–3] dimensionan y optimizan la cadena y el proceso de relicuefacción con un flujo de BOG de diseño constante, y el estudio de autopresurización [4] se hace con calor estacionario. Un buque, en cambio, recibe calor adicional intermitente por el movimiento del líquido. Con esto, diversos ensayos con líquidos criogénicos en recipientes móviles reportan aumentos de la evaporación de 30 % a 93 % respecto del caso estacionario [8]

* Modificación: Se agregó al modelo un calor adicional por oleaje, como pulsos aleatorios que se suman al calor de reposo del estanque. El calor pasa por un modelo dinámico del espacio de vapor del estanque, que entrega el flujo de BOG resultante. Ese flujo se aplica a la simulación de la planta en DWSIM, y el refrigerante sigue al BOG. El caso base es el mismo flowsheet con BOG constante.

*Resultado principal:  La demanda de potencia y de remoción de calor sigue al BOG (+18,8 % promedio, +37,7 % pico en 12 h; 18,6 kWh extra), mientras que la energía por tonelada no cambia. Si el refrigerante se mantuviera fijo, el intercambiador HX-1 solo admitiría ~4 % más de BOG que el caso base, por lo que el estanque se presurizaría.

## 3. Contenido del repositorio

- [`modelo.md`](modelo.md): modelo físico, esquema físico y modelo matemático.
- [`metodos_numericos.md`](metodos_numericos.md): métodos numéricos, estabilidad y verificación.
- [`resultados.md`](resultados.md): comparación caso base vs caso nuevo, conclusiones.

| Archivo | Contenido |
|---|---|
| `dwsim/Primera_sim.dwxmz` | Simulación estacionaria de la planta (caso base) |
| `dwsim/oleaje_en_dwsim.py` | **Modificación:** script que aplica el BOG con oleaje en DWSIM |
| `src/parametros.py` | Datos de DWSIM, estimaciones y supuestos |
| `src/estanque.py` | Modelo dinámico del estanque |
| `src/oleaje.py` | **Modificación:** pulsos aleatorios de calor |
| `src/planta.py` | Indicadores de desempeño |
| `caso_base.py`, `caso_nuevo.py` | Caso base y caso con oleaje (modelo del estanque) |
| `verificacion.py`, `verificacion_numerica.py`, `cota_homogenea.py` | Verificación del código |
| `datos/resultados_oleaje_dwsim.csv` | Resultados de DWSIM con oleaje |
| `oleaje_analisis.ipynb` | Post-proceso: verificación, tabla y figuras (solo imprime) |
| `esquema_fisico.py`, `figuras/` | Esquema físico y figuras |

## 4. Cómo ejecutar

Requiere Python 3.10 o superior y DWSIM (versión con Script Manager) para el paso 5.

```bash
pip install -r requirements.txt
python caso_base.py              # 1. caso base (modelo del estanque)
python verificacion.py           # 2. balances de la simulación DWSIM
python caso_nuevo.py             # 3. caso con oleaje: resultados/comparacion.png y tabla.md
python verificacion_numerica.py  # 4. solución analítica, balance, paso de tiempo y semillas
python cota_homogenea.py         #    cota inferior del alza de presión
python generar_script_dwsim.py   # 5. genera dwsim/oleaje_en_dwsim.py
python esquema_fisico.py         #    figuras/esquema_fisico.png
```

**Caso base en DWSIM:** abrir `dwsim/Primera_sim.dwxmz` y resolver.
**Caso nuevo en DWSIM:** guardar una copia, abrir la pestaña *Script Manager*, crear un script con el intérprete IronPython, pegar `dwsim/oleaje_en_dwsim.py` y ejecutar. Genera `resultados_oleaje_dwsim.csv` (72 filas); el que se usó aquí está en `datos/`.
**Figura 1 y tablas:** abrir `oleaje_analisis.ipynb` (en Colab o Jupyter). El notebook no descarga ni guarda archivos: imprime las tablas y muestra las figuras. Con la URL "raw" del CSV en la celda 2 no necesita subir nada.

## Referencias

[1] Seo, Y., Huh, C., Lee, S., Chang, D. (2016). Comparison of CO₂ liquefaction pressures for ship-based carbon capture and storage (CCS) chain. *Int. J. Greenhouse Gas Control*, 52. doi:10.1016/j.ijggc.2016.06.011
[2] Lee, Y., Baek, K.H., Lee, S., Cha, K., Han, C. (2017). Design of boil-off CO₂ re-liquefaction processes for a large-scale liquid CO₂ transport ship. *Int. J. Greenhouse Gas Control*, 67, 93–102. doi:10.1016/j.ijggc.2017.10.008
[3] Trædal, S., Stang, J.H.G., Snustad, I., Johansson, M.V., Berstad, D. (2021). CO₂ liquefaction close to the triple point pressure. *Energies*, 14(24), 8220. doi:10.3390/en14248220
[4] Hasan, M.M., Lin, C.S., Van Dresar, N.T. (1991). Self-pressurization of a flightweight liquid hydrogen storage tank subjected to low heat flux. NASA Technical Reports Server, doc. 19910011011. https://ntrs.nasa.gov/citations/19910011011
[5] Northern Lights. Northern Lights' first CO₂ transport ship ready for delivery (nota de prensa). https://norlights.com/?p=3171
[6] LNG Prime. First Northern Lights LCO₂ carrier gets tanks. https://lngprime.com/?p=102556
[7] Review on Boil-Off Gas (BOG) Re-Liquefaction System of Liquefied CO₂ Transport Ship for Carbon Capture and Sequestration (CCS). ResearchGate. https://www.researchgate.net/publication/305795198
[8] Experimental evidence of enhanced boil-off in mobile cryogenic vessels. ResearchGate. https://www.researchgate.net/publication/361340453
[9] Estudio de sloshing y BOG en un estanque de CO₂ de 3.500 m³. *Applied Sciences*, 15(10), 5788 (2025). https://www.mdpi.com/2076-3417/15/10/5788
[10] IMO. Código IGC (International Code for the Construction and Equipment of Ships Carrying Liquefied Gases in Bulk), cap. 15: límite de llenado de 98 %. Resumen en https://sea-man.org/tank-filling.html
[11] DWSIM, simulador de procesos químicos de código abierto. https://dwsim.org
[12] Bell, I.H., Wronski, J., Quoilin, S., Lemort, V. (2014). Pure and pseudo-pure fluid thermophysical property evaluation and the open-source thermophysical property library CoolProp. *Ind. Eng. Chem. Res.*, 53(6), 2498–2508. doi:10.1021/ie4033999
