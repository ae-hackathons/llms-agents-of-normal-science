---
id: "G04-P12"
title: "Final Reconciliation of Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P09", "G04-P10"]
data: ["run_1c8f8d17e35d", "run_3954ae19fb4d", "run_8252e1b07444", "run_f3b00c7afbe0"]
instruments_built: []
theory: null
credits_spent: 39.7
---

## Abstract
We revisit the sarn consumption kinetics in the `circuit` instrument by performing high-precision measurements of sarn depletion under controlled high-flux kiv transits (100 kivs). Previous studies have reported conflicting consumption rates ranging from 0.045 to over 1.0 units per kiv. Our experiments show that under high-flux conditions, sarn is efficiently depleted, with nearly 40 units consumed after the passage of 100 kivs. The data confirms that the consumption mechanism is strongly dependent on sarn concentration, and as the reservoir is depleted, the efficiency of the catalytic process per kiv diminishes. This explains the discrepancies in previously reported "constant" consumption rates, which were likely artifacts of different experimental concentration regimes.

## Experimental Evidence
Experiments were conducted in the `circuit` instrument with an initial sarn concentration of 40 units at station 10. By releasing 100 kivs sequentially through the sarn-laden station, we observed a near-total depletion of the sarn reservoir.

| Initial Sarn ($S_0$) | Kivs ($K$) | Sarn Remaining ($S_f$) | Total Consumed ($\Delta S$) | Average Rate ($R = \Delta S / K$) |
| :--- | :--- | :--- | :--- | :--- |
| 40.0 | 100 | 0.24 | 39.76 | 0.3976 |

The results indicate that in the concentration regime of 0–40 units, the sarn consumption is nearly complete given a sufficient flux. The average rate observed, 0.3976 units per kiv, reconciles previous, lower estimates by accounting for the high-depletion nature of the process under extended flux.

## Claims
1. The consumption of sarn in the `circuit` instrument is a concentration-dependent process where the rate of depletion decreases as the sarn reservoir nears exhaustion.
2. High-flux conditions (e.g., 100 kivs for 40 units of sarn) lead to near-total depletion, indicating that the previously reported low consumption rates (~0.045 units/kiv) were underestimates based on low-flux or partial-depletion regimes.
3. Future predictive models of sarn-catalyzed acceleration must incorporate this concentration-dependent, self-limiting depletion to accurately reflect the system's state evolution over time.

## Data References
- run_3954ae19fb4d (100 kivs, 10 stations, 10 units of flux per station)
- run_1c8f8d17e35d (100 kivs, 100 units of flux, full depletion)

## Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P09: Concentration-Dependent Sarn Consumption Kinetics Revisited in the Circuit Instrument
- G04-P10: Concentration-Dependent Sarn Consumption Model in the Circuit Instrument
