# Modelo

## 1. Modelo físico

### 1.1 Sistema

Se modela un estanque cerrado de LCO₂ (tipo C) de un buque, con su planta de relicuefacción de BOG.

- *Estanque: Cilindro horizontal con dos cabezales hemisféricos, de diámetro D = 11,4 m, largo del cilindro L = 29,1 m y volumen V = 3.750 m³, con 98 % de llenado (volumen de vapor V_gas = 75 m³). Opera a P₀ = 20 bar, con líquido y vapor saturados a T_sat = −19,5 °C. Con esas condiciones, ρ_l = 1.029,4 kg/m³, ρ_v = 52,5 kg/m³ y h_fg = 281,3 kJ/kg, por lo que el líquido pesa ~3.783 t.
  
- *Planta: Una mezcla (MIX-1) combina el BOG con el vapor reciclado; el compresor C-1 lo lleva a 28 bar; el intercambiador HX-1 lo enfría con propano; la válvula VALVE-1 lo expande a 20 bar; y el separador V-1 devuelve el líquido (LCO2) al estanque y recicla el vapor del flash. El propano circula en un ciclo cerrado: se evapora en HX-1, lo comprime C-2 a 15 bar, lo condensa CL-1 y lo expande VALVE-2 a 2,5 bar.

Los datos del caso base provienen de la simulación DWSIM (`dwsim/Primera_sim.dwxmz`, paquete de propiedades CoolProp [12], compuestos: CO₂ y propano):


Potencias y calores del caso base: Ẇ_C1 = 0,937 kW, Ẇ_C2 = 7,288 kW, Q̇_HX = 15,20 kW y Q̇_cond = 22,49 kW. Los compresores tienen eficiencia adiabática de 75 %.

### 1.2 Fenómenos considerados

1. **Entrada de calor al estanque** por la aislación, Q̇_amb, en estado casi estacionario, y por el oleaje, Q̇_olas(t), intermitente.
2. **Evaporación del líquido** por ese calor, con un retardo característico entre la llegada del calor y la aparición del vapor.
3. **Presión del espacio de vapor**, que sube cuando el vapor generado supera al extraído y baja en el caso contrario.
4. **Extracción de BOG**, regulada por la presión del estanque (control proporcional, acotado por la capacidad de la planta).
5. **Relicuefacción en la planta:** compresión, enfriamiento con propano, expansión, separación de fases y reciclo.
6. **Ciclo de refrigeración con propano**, con su compresión, condensación y expansión.

### 1.3 Supuestos y justificación


-La geometría es la de un cilindro horizontal con cabezales hemisféricos, de 11,4 m de diámetro. Es la geometría de un estanque de CO₂ de 3.500 m³ en un estudio de sloshing [9]. 

-El volumen (3.750 m³), el llenado (98 %) y la tasa de evaporación (0,116 %/día) son estimaciones. | 3.750 m³ es el volumen de cada estanque de los buques de Northern Lights [6]; 98 % es el límite de llenado por defecto del código IGC [10]; la tasa resultante se compara con 0,12–0,15 %/día de la literatura [7]. |

-El líquido se mantiene a T_sat (isotérmico) y el vapor está saturado. En 12 h, el calor extra es pequeño frente a la masa de líquido (3.783 t), por lo que su temperatura casi no cambia.

- CO₂ puro, sin N₂ ni otras impurezas. | Es la composición del caso base y simplifica el equilibrio de fases. |


## 2. Esquema físico

![Esquema físico del sistema](figuras/esquema_fisico.png)

**Figura 2.** Esquema físico del estanque y la planta. Azul: masa de CO₂. Verde: masa de propano. Rojo: energía (calor y trabajo). El momentum se representa con la presión de cada corriente: los compresores la elevan y las válvulas la reducen. Los valores corresponden al caso base de DWSIM. La nomenclatura es la de la sección 3.

*Declaración de IA: este esquema fue elaborado con IA (Claude Sonnet 5.5), mediante código (`esquema_fisico.py`), con los valores de la simulación DWSIM.*

# Resultados y conclusiones

## 1. Caso base

La simulación DWSIM sin oleaje, con BOG constante de 182,5 kg/h (0,0507 kg/s), da:


-Potencia de C-1 : 0,937 kW 
-Potencia de C-2 : 7,288 kW 
-Potencia total de compresión : 8,23 kW 
-Calor retirado por CL-1 : 22,49 kW 
-Consumo específico : 45,07 kWh/t de CO₂ 
-Energía en 12 h : 98,7 kWh 

Para el estanque, el modelo da un calor de reposo de 14,26 kW, una tasa de evaporación de 0,116 %/día (con 3.750 m³ y 98 % de llenado) y un coeficiente global U = 0,221 W/m²K. Sin oleaje, la presión se mantiene en 20 bar.

## 2. Caso nuevo: oleaje (planta resuelta en DWSIM)

Resultados de las 72 corridas de DWSIM (una cada 10 min, durante 12 h), comparados con el caso base:

| Variable | Base | Promedio con oleaje | Δ promedio [%] 

| BOG [kg/h] | 182,52 | 216,91 | +18,8 
| Potencia total [kW] | 8,23 | 9,78 |  +18,8 |
| Potencia C-1 [kW] | 0,94 | 1,11 | +18,9 
| Potencia C-2 [kW] | 7,29 | 8,66 | +18,8 
| Calor del condensador [kW] | 22,49 | 26,73 | +18,8 

En las 12 h, la energía de compresión pasa de 98,7 a 117,3 kWh (+18,6 kWh, +18,8 %) y el BOG evaporado, de 2.190 a 2.603 kg. El pico de BOG ocurre a las 5,83 h. 

La diferencia entre el BOG medio del estanque (217,08 kg/h) y el de DWSIM (216,91 kg/h) es de 0,1 % y se debe a que DWSIM muestrea la serie cada 10 min.

## 4. Interpretación

**El BOG sube en proporción al calor.** El calor extra medio esperado es 20 % de los 14,26 kW de reposo, es decir, 2,85 kW. Si todo se evapora, equivale a 2,85/281,3 = 0,0101 kg/s = 36,5 kg/h, cercano al aumento observado de 34,4 kg/h (+18,8 %); la diferencia es propia de la realización aleatoria. Como la presión casi no cambia con propano variable (20,06 bar de máximo), el calor extra se extrae como BOG y no se acumula en el estanque.

**La potencia sigue al BOG.** Todas las corrientes escalan con el BOG, mientras las presiones y temperaturas de operación se mantienen. Por eso cada compresor trabaja en el mismo punto termodinámico y la energía por tonelada de CO₂ es la misma (45,07 kWh/t). El oleaje no empeora la eficiencia, y lo que cambia es la cantidad de energía y la carga de los equipos.


## 5. Conclusiones

1. Con una intensidad de oleaje de +20 % de calor en promedio, el BOG medio aumenta 18,8 % (182,5 → 216,9 kg/h) y su pico 37,7 % (251,4 kg/h), en 12 h de simulación.
2. La potencia de compresión y el calor del condensador aumentan lo mismo: 8,23 → 9,78 kW de promedio (11,33 kW de pico), con 18,6 kWh extra en 12 h.
3. El consumo específico se mantiene en 45,07 kWh/t de CO₂: el oleaje aumenta la demanda de la planta, pero no empeora su eficiencia.
4. Los equipos deben dimensionarse para el pico y no para el promedio: el pico es entre +38 % y +45 % del caso base, según la resolución temporal y la realización.


## 6. Limitaciones

- La intensidad del oleaje (+20 %), la forma de los pulsos y los tiempos τ_e y τ_c son supuestos de escenario, sin calibración con mediciones. Ensayos en recipientes pequeños reportan aumentos de 30 % a 93 % [8], que no se pueden trasladar directamente a un estanque de esta escala.
- El volumen (3.750 m³), el llenado (98 %) y la tasa de evaporación son estimaciones.
- La respuesta de la presión depende del modelo de transferencia entre líquido y vapor. Solo se acotó entre los dos extremos.
- La planta se trata como cuasi-estacionaria, y se resolvió cada 10 min.
- La eficiencia de los compresores (75 %) se mantiene constante, aunque en la práctica varía con la carga.
- Es CO₂ puro, sin impurezas, y la temperatura ambiente es constante.

## 7. Trabajo futuro

- Calibrar la intensidad y el espectro del oleaje con datos de un buque o con simulaciones de sloshing (por ejemplo, de dinámica de fluidos computacional).
- Incorporar la termodinámica no homogénea del estanque (estratificación y transferencia de calor entre fases) para reducir el rango de presión.
- Usar el modo dinámico de DWSIM para incluir los transitorios de la planta y probar estrategias de control.
- Evaluar el efecto de impurezas como el N₂ y de otras presiones de transporte (por ejemplo, 7–8 bar [3]).
- Aplicar el método a un estanque de hidrógeno líquido, donde la autopresurización es más crítica [4].



