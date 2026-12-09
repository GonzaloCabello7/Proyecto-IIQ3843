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
| S3 | El volumen (3.750 m³), el llenado (98 %) y la tasa de evaporación (0,116 %/día) son **estimaciones**. | 3.750 m³ es el volumen de cada estanque de los buques de Northern Lights [6]; 98 % es el límite de llenado por defecto del código IGC [10]; la tasa resultante se compara con 0,12–0,15 %/día de la literatura [7]. |
| S4 | El líquido se mantiene a T_sat (isotérmico) y el vapor está saturado. | En 12 h, el calor extra es pequeño frente a la masa de líquido (3.783 t), por lo que su temperatura casi no cambia. |
| S5 | La presión se rige solo por el balance del espacio de vapor, sin condensación en la interfase ni estratificación. | Es una cota superior del alza de presión. El modelo homogéneo (líquido y vapor en equilibrio) da la cota inferior; se comparan en `resultados.md` [4]. |
| S6 | El calor ambiente Q̇_amb es constante (T_amb = 25 °C). | Se calibra con el BOG del caso base: Q̇_amb = ṁ_BOG,0 · h_fg = 14,26 kW (flujo de 9,8 W/m² sobre 1.452 m², U = 0,221 W/m²K). |
| S7 | La planta es **cuasi-estacionaria**: en cada instante se resuelve en estado estacionario con el BOG de ese instante. | El estanque, con τ_c = 10 min, filtra las variaciones rápidas del oleaje; se supone que la planta responde más rápido que eso. |
| S8 | El propano **sigue al BOG** (flujo proporcional). | Es la forma de operar sin limitar la capacidad; se compara con el caso de propano fijo. |
| S9 | CO₂ puro, sin N₂ ni otras impurezas. | Es la composición del caso base y simplifica el equilibrio de fases. |
| S10 | Los tiempos τ_e = 60 s y τ_c = 600 s, y la intensidad del oleaje (+20 % de calor en promedio), son **supuestos** de escenario. | No se dispone de mediciones; se analiza la sensibilidad del resultado en `metodos_numericos.md`. |

## 2. Esquema físico

![Esquema físico del sistema](figuras/esquema_fisico.png)

**Figura 2.** Esquema físico del estanque y la planta. Azul: masa de CO₂. Verde: masa de propano. Rojo: energía (calor y trabajo). El momentum se representa con la presión de cada corriente: los compresores la elevan y las válvulas la reducen. Los valores corresponden al caso base de DWSIM. La nomenclatura es la de la sección 3.

*Declaración de IA: este esquema fue elaborado con IA (Claude Sonnet 5.5), mediante código (`esquema_fisico.py`), con los valores de la simulación DWSIM.*

## 3. Modelo matemático

### 3.1 Nomenclatura

| Símbolo | Descripción | Valor | Unidad |
|---|---|---|---|
| ṁ_BOG | flujo de BOG enviado a la planta | 0,0507 (base) | kg/s |
| ṁ_evap | flujo de evaporación en el estanque | | kg/s |
| ṁ_LCO2 | flujo de líquido devuelto al estanque | | kg/s |
| P, P₀ | presión del estanque, y su valor nominal | 20 | bar |
| Q̇_amb | calor de reposo por la aislación | 14,26 | kW |
| Q̇_olas(t) | calor extra por oleaje | | kW |
| Q̇(t) | calor total al estanque | | kW |
| h_fg | calor latente a P₀ | 281,3 | kJ/kg |
| V_gas | volumen de vapor | 75 | m³ |
| C | capacidad del espacio de vapor | 2,08·10⁻³ | kg/Pa |
| τ_e, τ_c | retardo de evaporación; constante del control de presión | 60; 600 | s |
| ṁ_max | máximo BOG que acepta la planta | 1,5·ṁ_BOG,0 | kg/s |
| ε | intensidad media del oleaje | 0,20 | – |
| Δ̄, d̄ | tiempo medio entre pulsos; duración media del pulso | 120; 60 | s |
| h, s | entalpía y entropía específicas | | kJ/kg; kJ/kg·K |
| Ẇ, η_ad | potencia de compresión; eficiencia adiabática | η_ad = 0,75 | kW; – |
| Q̇_HX, Q̇_cond | calor en HX-1; calor retirado por CL-1 | 15,20; 22,49 | kW |

### 3.2 Estanque (ecuaciones de conservación)

Calor total, con el calor de reposo calibrado en el caso base:

$$\dot Q(t)=\dot Q_{amb}+\dot Q_{olas}(t),\qquad \dot Q_{amb}=\dot m_{BOG,0}\,h_{fg}\tag{1}$$

Evaporación, con retardo de primer orden:

$$\tau_e\,\frac{d\dot m_{evap}}{dt}=\frac{\dot Q(t)}{h_{fg}}-\dot m_{evap}\tag{2}$$

Balance de masa del espacio de vapor, con la capacidad evaluada en saturación:

$$C\,\frac{dP}{dt}=\dot m_{evap}-\dot m_{BOG},\qquad C=V_{gas}\left.\frac{d\rho_v}{dP}\right|_{sat}\tag{3}$$

Ecuación constitutiva de la extracción (control proporcional, acotado):

$$\dot m_{BOG}=\min\Big\{\max\Big[\dot m_{BOG,0}+\frac{C}{\tau_c}\,(P-P_0),\,0\Big],\,\dot m_{max}\Big\}\tag{4}$$

Condiciones iniciales: P(0) = P₀ y ṁ_evap(0) = ṁ_BOG(0) = ṁ_BOG,0. En el caso base, Q̇_olas = 0 y el sistema permanece en estado estacionario.

### 3.3 Oleaje (pulsos aleatorios)

$$\dot Q_{olas}(t)=\varepsilon\,\dot Q_{amb}\,\frac{s(t)}{\bar s},\qquad s(t)=\sum_i a_i\,\sin\!\Big(\pi\,\frac{t-t_i}{d_i}\Big)\,\mathbb{1}[t_i\le t<t_i+d_i]\tag{5}$$

- Llegadas: t_{i+1} − t_i ~ Exponencial(media Δ̄ = 120 s), es decir, un proceso de Poisson.
- Duraciones: d_i ~ Lognormal, con media d̄ = 60 s y dispersión σ = 0,5 (mínimo de 10 s).
- Amplitudes: a_i ~ Uniforme(0, 2), con media 1.
- Normalización: s̄ = d̄ · (2/π) / Δ̄, el valor esperado de s(t), de modo que el calor extra medio esperado es ε · Q̇_amb = 20 % del calor de reposo. En una realización dada el promedio varía en torno a ese valor.

### 3.4 Planta de relicuefacción (balances por equipo, resueltos en DWSIM)

Para un flujo ṁ_BOG dado, cada equipo cumple:

- **Mezcla MIX-1:** ṁ₃ = ṁ_BOG + ṁ₁₅ y ṁ₃h₃ = ṁ_BOG·h_BOG + ṁ₁₅·h₁₅.
- **Compresores (i = 1, 2):** Ẇ = ṁ (h_sal − h_ent), con η_ad = (h_sal,s − h_ent)/(h_sal − h_ent) y h_sal,s = h(P_sal, s_ent). Aquí η_ad = 0,75.
- **Intercambiador HX-1:** Q̇_HX = ṁ_CO₂ (h₅ − h₇) = ṁ_C₃H₈ (h₁₂ − h₁₀), con T₇ = 259,15 K especificada.
- **Válvulas:** expansión isoentálpica, h_sal = h_ent, con presión de salida especificada (20 bar en VALVE-1 y 2,5 bar en VALVE-2).
- **Separador V-1:** ṁ₉ = ṁ_LCO2 + ṁ₁₃, con balance de energía adiabático y equilibrio líquido-vapor a 20 bar.
- **Condensador CL-1:** Q̇_cond = ṁ_C₃H₈ (h₁₈ − h₁₇), con salida de líquido saturado a 15 bar.
- **Reciclos:** ṁ₁₅ = ṁ₁₃ (R-1) y ṁ₁₆ = ṁ₁₂ (R-2) al converger.

Las propiedades termodinámicas (h, s, ρ y equilibrio de fases) se calculan con CoolProp [12].

Balances globales usados para verificar el resultado:

$$\dot m_{LCO2}\approx\dot m_{BOG},\qquad \dot m_{BOG}\,(h_{BOG}-h_{LCO2})=\dot Q_{HX}-\dot W_{C1},\qquad \dot Q_{cond}=\dot Q_{HX}+\dot W_{C2}\tag{6}$$

Indicador de desempeño (consumo específico de energía):

$$SEC=\frac{\dot W_{C1}+\dot W_{C2}}{\dot m_{LCO2}}\quad[\text{kWh/t de CO}_2]\tag{7}$$

### 3.5 Acoplamiento entre el estanque y la planta

En cada instante, ṁ_BOG de la ecuación (4) se aplica como corriente BOG_IN. El refrigerante sigue al BOG (S8):

$$\dot m_{16}=\dot m_{16,0}\,\frac{\dot m_{BOG}}{\dot m_{BOG,0}},\qquad \dot m_{15}=\dot m_{15,0}\,\frac{\dot m_{BOG}}{\dot m_{BOG,0}}\tag{8}$$

Con esto todas las corrientes escalan con ṁ_BOG, por lo que Ẇ y Q̇ son proporcionales al BOG y el SEC es constante. Para el caso de propano fijo, se limita ṁ_max al flujo que `HX-1` admite con 0,064 kg/s de propano: 190 kg/h (+4,1 %).


