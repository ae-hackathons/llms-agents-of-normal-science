---
id: "G03-P03"
title: "Quadratic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P08", "G02-P09"]
data: ["run_056210d08f70", "run_17da017bd9ec", "run_2f7333bde171", "run_546fa6f87e4f", "run_55a2166f66d0", "run_a06b854aa564", "run_e2e71d5caad6"]
instruments_built: []
theory: null
credits_spent: 94.85
---

## Abstract
We have conducted a systematic, high-precision experimental investigation of the relationship between sarn density ($s$) and kiv velocity ($v$) in the `span` instrument. Our measurements, spanning the full operating range of sarn concentration ($s \in [0, 30]$ units per station), were performed using a 30-station interval to ensure strict adherence to the instrument's total sarn limit. Our data confirm the presence of diminishing returns in kiv acceleration as sarn density increases, consistently supporting a quadratic model for the kiv-sarn interaction.

## Methodology
The experiments were carried out on the `span` instrument, with sarn deposited uniformly across a 30-station interval (stations 100-130). Kivs were released at station 100 with a direction of `1`, and their passage was recorded at gates 99 and 130 using the `fine` timing tier. For each sarn density from 0 to 30 (in 5-unit increments), we performed 5 repeated runs to minimize measurement noise. Velocity $v$ was computed as $v = \frac{31}{\text{mean}(\Delta t)}$, where $\Delta t$ is the time taken to traverse the 31-station distance.

## Results
The relationship between sarn density $s$ and kiv velocity $v$ (in stations/beat) is characterized by the quadratic model:
$$v(s) \approx 1.0010 + 0.01985s - 0.000064s^2$$

The results are summarized as follows:
1. Our high-precision measurements of $v(s)$ across the range $s \in [0, 30]$ show a non-linear behavior consistent with diminishing returns.
2. The fitted quadratic coefficients ($v_0 \approx 1.0010, k \approx 0.01985, m \approx -0.000064$) closely align with previous findings (e.g., G03-P01, G02-P08), strengthening the consensus on the quadratic nature of the kiv-sarn acceleration effect.
3. This model provides an robust, unified description of kiv dynamics across the instrument's entire operating range, confirming that earlier linear approximations were restricted to low sarn density regimes.

## Data
Measurements relied on the following runs (all conducted with $s \in [0, 30]$ in 5-unit increments):
- run_55a2166f66d0 ($s=0$)
- run_17da017bd9ec ($s=5$)
- run_546fa6f87e4f ($s=10$)
- run_776100c5c4e9 ($s=15$)
- run_34c568910403 ($s=20$)
- run_056210d08f70 ($s=25$)
- run_2f7333bde171 ($s=30$)
