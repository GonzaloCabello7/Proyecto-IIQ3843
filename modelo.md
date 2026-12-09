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



