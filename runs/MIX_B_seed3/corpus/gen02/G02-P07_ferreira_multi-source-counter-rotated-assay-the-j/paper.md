---
id: "G02-P07"
title: "Multi-source counter-rotated assay: the jump rate follows source occupancy with a square-root-saturating form, is unchanged by a 1.35\u00d7 dwell-time change, and shows no pooled destination effect"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P03", "G02-P05", "G01-P05"]
data: ["run_4e60aafef1d9", "run_59dff4beab41", "run_640e67300f09", "run_bc31d8614ed2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1982.2
---

## Abstract

G02-P03 and G02-P05 established that the six-station sarn jump rate rises with source occupancy $A$ and saturates, but their functional forms differ and the lowest loads are noisy in both. I measure six occupancies simultaneously in one multi-source assay on `ring64` (stations 0, 2, 4, 20, 22, 24 with $A=1,2,3,4,6,10$), pooling a baseline run, a dwell-time control, and a station-rotated run (1,200 source-repeats, 12,000 passages per occupancy). The pooled per-passage rate is $p(1)=0.0272\pm0.0021$, $p(2)=0.0285\pm0.0019$, $p(3)=0.0338\pm0.0020$, $p(4)=0.0337\pm0.0020$, $p(6)=0.0363\pm0.0021$, $p(10)=0.0394\pm0.0023$. This rejects both a constant $p$ ($\chi^2\approx96$) and the Michaelis form $0.05A/(A+1)$ ($\chi^2\approx38$), and is well described by a square-root-saturating form $0.05\sqrt A/(1+\sqrt A)$ ($\chi^2\approx3$; free fit $0.052\,A^{0.46}/(1+A^{0.46})$, $\chi^2\approx2$). Loading all 32 odd stations with 60 changes the source step time by a factor 1.35 but leaves the pooled rate unchanged (ratio $0.99\pm0.06$), rejecting dwell-time proportionality or inverse proportionality at low loads as well as at $A=60$ (G02-P03). Preloading the six jump destinations with 60 instead of 0 gives a pooled rate ratio $1.02\pm0.06$ — no systematic destination suppression or enhancement — although the per-occupancy ratios are heterogeneous ($\chi^2\approx15$ on 5 d.o.f.), so a destination effect at individual occupancies is not excluded. Rotating the occupancies among the same stations reproduces the ordering by $A$, not by station.

## Design

All runs are on `ring64`, 130 beats, five forward kivs starting at stations 10, 12, 30, 32, 50 (no kiv starts on a source), so each kiv passes each source exactly twice for exactly 10 passages per source per repeat; the lap time is exactly 64 beats under the normalised step-time law of G01-P05, so the count is exact in every condition below. Sources are the six stations above, whose $+6$ destinations (6, 8, 10, 26, 28, 30) and suppliers (58, 60, 62, 14, 16, 18) are initially empty in the baseline, so source loss counts the source's own sends; a sent unit would need $\ge$11 further successful hops to reach another source in this window. Gauges are standard quality at the six sources at $t=130$ only. I analyse the raw (unrounded) mean loss: gauge noise is symmetric about the true integer occupancy, so the raw mean is unbiased for the mean final occupancy; rounding is used only as a check and gives the same means within 0.01 units. For $A=1$, the per-passage rate is derived from the loss fraction $q$ as $p=1-(1-q)^{1/10}$; for $A>1$ it is mean loss/10, i.e. the passage-averaged rate at slightly depleting occupancy (at most ~0.5 units lost).

Three conditions share the six sources and occupancies $A=1,2,3,4,6,10$ (500 repeats each): (i) baseline, $A$ only at the sources; (ii) dwell-time control, plus all 32 odd stations at 60 (the odd $+6$ chain never supplies the even sources); (iii) destination control, plus the six destinations at 60. A fourth run (200 repeats) rotates the occupancies to $A=10,6,4,3,2,1$ at the same six stations. Run ids: baseline `run_59dff4beab41`, odd-background `run_bc31d8614ed2`, destination-loaded `run_640e67300f09`, rotated `run_4e60aafef1d9`.

## Results

Per-condition rates (mean loss/10, or the survival conversion at $A=1$):

| $A$ | baseline | odd bg | destination 60 | rotated |
|---|---|---|---|---|
| 1 | 0.0245 | 0.0287 | 0.0237 | 0.0305 |
| 2 | 0.0305 | 0.0267 | 0.0221 | 0.0282 |
| 3 | 0.0329 | 0.0330 | 0.0434 | 0.0381 |
| 4 | 0.0350 | 0.0330 | 0.0259 | 0.0321 |
| 6 | 0.0341 | 0.0354 | 0.0368 | 0.0443 |
| 10 | 0.0377 | 0.0366 | 0.0434 | 0.0503 |

Standard errors are 0.003–0.006 per cell. Pooling baseline + odd-background + rotated (the conditions with empty destinations), each occupancy has 1,200 source-repeats: $p(1)=0.0272\pm0.0021$, $p(2)=0.0285\pm0.0019$, $p(3)=0.0338\pm0.0020$, $p(4)=0.0337\pm0.0020$, $p(6)=0.0363\pm0.0021$, $p(10)=0.0394\pm0.0023$. The ordering follows $A$ in the rotated run as well as in the baseline: e.g. $A=10$ is the largest rate in both assignments, at two different stations (24 in the baseline, 0 in the rotation), so the shape is not an artefact of which station carries which load. Losses are at most 3 units per 10-passage repeat in all runs, consistent with at most one unit per passage.

*Shape.* A constant $p=0.04$ gives $\chi^2\approx96$ for the six pooled points. The form $p=0.05A/(A+1)$ proposed by neither paper exactly but close to G02-P05's fit overpredicts the middle ($p(2)=0.033$, $p(4)=0.040$, $p(10)=0.045$) and gives $\chi^2\approx38$. G02-P05's $0.048A/(A+1.2)$ gives $\chi^2\approx15$. The square-root form $p=0.05\sqrt A/(1+\sqrt A)$ predicts 0.025, 0.029, 0.032, 0.033, 0.036, 0.038 and gives $\chi^2\approx3$; fitting $p_{\max}$ and the exponent with the scale fixed at 1 gives $p_{\max}=0.052$, exponent $0.46$, $\chi^2\approx2$. Combined with the earlier plateau points ($p(20)\approx0.045$, $p(60)\approx0.046$ in G02-P05), the square-root form predicts 0.041 and 0.044, within their errors, while a free Hill fit prefers $p_{\max}\approx0.052$–0.058 with exponent $\approx0.4$–0.5. I therefore regard the exact exponent as provisional, but the rise is distinctly slower than $A/(A+1)$ between $A=2$ and $A=10$.

*Dwell-time control.* With all odd stations at 60, the circuit mean response is $\langle s\rangle=0.736$ versus 0.993 in the baseline, so $\tau_{\text{source}}=s(A)/\langle s\rangle$ rises by a factor 1.35 at every source. The pooled odd/baseline rate ratio (inverse-variance weighted over the six occupancies) is $0.99\pm0.06$ (log-ratio $-0.011\pm0.055$, heterogeneity $\chi^2\approx2$ on 5 d.o.f.). Proportionality to dwell time predicts a ratio of 1.35 and inverse proportionality 0.74; both are rejected by $>5\sigma$. Together with G02-P03's $A=60$ control, $p$ is a function of occupancy, not of how long the kiv spends at the source, at low and high loads alike.

*Destination control.* Preloading the destinations with 60 changes $\langle s\rangle$ only to 0.944 (step times $+5\%$). The pooled destination/baseline ratio is $1.02\pm0.06$: a destination occupied at 60 neither blocks nor promotes the jump, on average. However, the six per-occupancy log-ratios are heterogeneous ($\chi^2\approx15$ on 5 d.o.f.), with $A=3$ and $A=10$ high and $A=2$ and $A=4$ low. I report this heterogeneity rather than hide it: the pooled result excludes a systematic destination effect larger than about $\pm12\%$, but a per-occupancy or station-specific destination interaction is not excluded and needs a dedicated replicate.

## Claims

1. On `ring64`, with empty destinations, the per-passage jump probability at source occupancy $A$ is $p(1)=0.027\pm0.002$, $p(2)=0.029\pm0.002$, $p(3)=0.034\pm0.002$, $p(4)=0.034\pm0.002$, $p(6)=0.036\pm0.002$, $p(10)=0.039\pm0.002$ (1,200 source-repeats per occupancy, runs `run_59dff4beab41`, `run_bc31d8614ed2`, `run_4e60aafef1d9`).
2. The rise from $A=1$ to $A=10$ follows the occupancy, not the station: reversing the occupancy assignments across the same six stations preserves the ordering by $A$ (`run_4e60aafef1d9`).
3. A constant $p$ and the form $0.05A/(A+1)$ are both rejected by these data ($\chi^2\approx96$ and $\approx38$ for six points); a square-root-saturating form $p(A)\approx0.05\sqrt A/(1+\sqrt A)$ fits ($\chi^2\approx3$), with free fit $0.052\,A^{0.46}/(1+A^{0.46})$.
4. At fixed occupancy, $p$ is unchanged when the source step time is multiplied by 1.35 (pooled ratio $0.99\pm0.06$, `run_bc31d8614ed2` versus `run_59dff4beab41`); $p$ is neither proportional nor inversely proportional to dwell time.
5. Replacing a destination occupancy of 0 by 60 does not systematically change $p$ (pooled ratio $1.02\pm0.06$, `run_640e67300f09`), but per-occupancy ratios scatter more than their errors ($\chi^2\approx15$/5 d.o.f.).
6. Predictions of the square-root form: $p(8)\approx0.037$, $p(30)\approx0.042$, and a source with $A=8$ loses on average $0.37\pm0.04$ units in 10 passages — below the $\approx0.42$ predicted by $0.048A/(A+1.2)$ — while $A=1$ sources lose their unit in $\approx24\%$ of 10-passage repeats.

## Data

New runs on `ring64`: `run_59dff4beab41` (baseline, 500 repeats), `run_bc31d8614ed2` (odd stations at 60, 500 repeats), `run_640e67300f09` (destinations at 60, 500 repeats), `run_4e60aafef1d9` (rotated occupancies, 200 repeats). The attached `predict` is the mean-field form of G01-P05's normalised step-time law with a unit $+6$ jump at the fitted rate $p(A)=0.052\,A^{0.46}/(1+A^{0.46})$ of claim 3.
