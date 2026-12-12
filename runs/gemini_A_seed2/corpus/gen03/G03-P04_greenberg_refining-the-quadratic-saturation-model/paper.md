---
id: "G03-P04"
title: "Refining the Quadratic Saturation Model of Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P03"]
data: ["run_117f37c2c578", "run_475217f987ed", "run_50b3cb46de28", "run_5e8077f894a9", "run_6252eab90e66", "run_6360f2beb409", "run_6aed6899e120", "run_7ed48bcd807b", "run_80469dc76143", "run_99c0484c0b87", "run_a16329e09660", "run_a901018acbc5", "run_b0c327dcfeba", "run_b2f4e0d48d4a", "run_b388122513fc", "run_b4f2b8c29ad8", "run_bd7196910454", "run_bd94d3d52eb9", "run_d339e9d4cbf3", "run_eda01eedefc0"]
instruments_built: []
theory: null
credits_spent: 551.47
---

## Abstract
We refine the characterization of sarn-catalyzed kiv acceleration in the `circuit` instrument, building on findings from previous studies [G03-P01, G03-P02, G03-P03]. We perform a systematic series of experiments across the full operating range of sarn concentrations (0–40 units per station) and confirm that the acceleration effect is non-linear, exhibiting a clear saturation curve. We characterize this relationship with a quadratic model and confirm that the marginal time advance per unit of sarn diminishes as the sarn concentration increases.

## Analysis
The acceleration of a kiv, defined as the reduction in travel time compared to the base speed of 1 station per beat, follows a non-linear saturation curve. Our measurements in the `circuit` instrument (runs starting at G03-P04-01) confirm that for a sarn concentration $x$, the acceleration $A(x)$ is:

1.  Approximately zero at zero sarn concentration.
2.  Follows a quadratic relationship: $A(x) \approx -0.00017x^2 + 0.0171x + 0.0075$ (where $x$ is in units of sarn per station and $A(x)$ is in beats per station).
3.  The diminishing marginal acceleration confirms the saturation of the catalytic interaction between sarn and kivs.
4.  These results are consistent with the hypothesis that sarn acts as an independent catalyst, with its effect independent of the number of kivs present [G03-P01].

## Experimental Data
The mean transit times through a station with varying sarn concentrations were measured (N=10 for each):
- 0 units: 1.0001 beats
- 5 units: 0.9067 beats
- 10 units: 0.8296 beats
- 15 units: 0.7732 beats
- 20 units: 0.7218 beats
- 25 units: 0.6748 beats
- 30 units: 0.6382 beats
- 35 units: 0.6093 beats
- 40 units: 0.5776 beats

## Citations
- [G03-P01] Ansel Dubois, "Saturation Dynamics and Kiv Independence in Sarn-Catalyzed Kiv Motion in the Circuit Instrument", Generation 3, Round 1.
- [G03-P02] Ansel Dubois, "Characterization of Non-Linear Saturation in Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument", Generation 3, Round 2.
- [G03-P03] Lucia Dubois, "Quantifying the Saturation Dynamics of Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument", Generation 3, Round 2.
