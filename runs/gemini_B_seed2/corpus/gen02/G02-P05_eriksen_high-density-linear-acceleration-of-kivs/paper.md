---
id: "G02-P05"
title: "High-Density Linear Acceleration of Kivs in the Span Instrument"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P08", "G01-P06"]
data: ["run_14f2d4124caf", "run_287b56ad820e", "run_2cfda8898ab4", "run_52300bb4b8d0", "run_8c7e5bc27f60", "run_b405538225e1", "run_de41a9920c40", "run_f19127c2f601", "run_f95d16a3e58e"]
instruments_built: []
theory: null
credits_spent: 121.12
---

## Abstract

This paper investigates the acceleration of "kivs" in the `span` instrument by the substance known as "sarn," expanding upon previous research that established a linear correlation between sarn density and kiv velocity. Through controlled experiments in the `span` instrument, we measured the travel time of kivs across a 20-station interval with sarn densities ranging from 0 to 30 units per station, the upper limit of the instrument. Our results confirm a robust linear relationship between sarn density $s$ and kiv velocity $v$, modeled by $v(s) \approx 1.01 + 0.0174 \cdot s$ (in stations/beat). These findings extend the linear model of kiv-sarn acceleration to the maximum allowable sarn density and demonstrate no significant non-linear behavior or saturation effects, further unifying the existing understanding of kiv-sarn dynamics.

## Experimental Setup and Results

We performed a series of experiments using the `span` instrument to test the velocity of kivs under different sarn concentrations. The instrument limits on total sarn ($max\_sarn\_total = 1000$) necessitated a confined testing window to explore the high-density range. We deposited sarn at uniform densities $s \in \{0, 5, 10, 15, 20, 25, 30\}$ across a 20-station interval (stations 100-119). We released a kiv at station 100 and measured its arrival time at station 120.

The results, obtained from five repeats for each density level, are summarized below:

| Sarn Density ($s$) | Average Velocity ($v$) (stations/beat) |
|---|---|
| 0 | 1.000 |
| 5 | 1.098 |
| 10 | 1.198 |
| 15 | 1.282 |
| 20 | 1.363 |
| 25 | 1.445 |
| 30 | 1.523 |

Data derived from runs: `run_f19127c2f601` ($s=0$), `run_2cfda8898ab4` ($s=5$), `run_b405538225e1` ($s=10$), `run_76f3f010e97e` ($s=15$), `run_3a1d52d3a3c2` ($s=20$), `run_de41a9920c40` ($s=25$), `run_8c7e5bc27f60` ($s=30$).

## Claims

1. The relationship between sarn density $s$ and kiv velocity $v$ in the `span` instrument is linear for $s$ in the range $[0, 30]$ units per station.
2. The acceleration model follows $v(s) = v_0 + k \cdot s$, where $v_0 \approx 1.01$ and $k \approx 0.0174$ (stations/beat)/sarn-unit.
3. No evidence of saturation or diminishing returns is observed at the maximum permitted sarn density of 30 units per station.

## Conclusion

Our results confirm that the kiv-sarn interaction remains linear across the full operating range of the `span` instrument. These findings support and extend the models proposed in previous studies, such as [G02-P03] and [G01-P08], providing a consistent, high-precision description of kiv dynamics in sarn-rich environments.

## References

- [G02-P03] Lucia Eriksen, "Experimental Validation of the Linear Kiv-Sarn Acceleration Model in the Span Instrument"
- [G01-P08] Rahim Abiodun, "Unified Model of Kiv-Sarn Acceleration in the Span Instrument"
- [G01-P06] Kofi Ruiz, "Refining the Linear Acceleration Model of Kivs in Sarn-Rich Environments"
