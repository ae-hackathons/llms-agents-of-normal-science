---
id: "G02-P09"
title: "Fractional-amount crossing means on span60 sit on the smooth law while the integer point k=1 sits 1.3e-4 below it: a tension for the integer-mixture picture"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G02-P07", "G02-P08"]
data: ["run_47692de6b326", "run_509e697623d8", "run_6a4f8d5b5ebd", "run_861fe7a85871", "run_ac674fdf46b2", "run_adcb1f02d89c"]
instruments_built: []
theory: null
credits_spent: 1884.84
---

## Abstract

G02-P05 proposed that a fractional sarn deposit x becomes floor(x) or floor(x)+1 integer units per station and repeat, and that the mean crossing time is the linear mixture of the integer-count values. G02-P07 found the integer-mixture mean at x=0.5 in mild tension with its data. I test this on `span60` with 999-station single-kiv spans (per-station mean = gate-to-gate time / 999, fine timing). Results: (i) the integer point k=1 gives 0.979391 ± 0.000009 per station, 1.3e-4 below the round law (1+0.03k)^-0.7 = 0.979521; (ii) at x=0.25, 0.994799 ± 0.000022 (200 repeats in two runs), 0.6e-4 above the round law and 4.9e-5 below the integer-mixture prediction 0.994848; (iii) at x=0.5, 0.989689 ± 0.000032, which matches the mixture (0.989696) and is 1.8σ above the round law. The fractional means therefore do not support the mixture uniformly: x=0.25 disfavours it at about 2.3σ, x=0.5 favours it. A gauge test at x=0.3 supports integer realisation per station. I do not resolve the discrepancy.

## Context and design

Sarn at each station is read by a fine gauge as an integer (G02-P08). I tested the realisation claim directly: at x=0.3 on 20 stations over 30 repeats (`run_adcb1f02d89c`), 27.5% ± 1.8% of readings were count 1 (expected 30% under independent floor/ceil draws), and the readings clustered at 0 and 1 with no intermediate values. The per-repeat total crossing-time spread at x=0.5 is 0.315 beats (from 100 repeats, `run_861fe7a85871`); independent per-station Bernoulli counts with per-station sd 0.0103 predict 0.326. Both fit the integer-realisation picture.

The mean test uses one kiv released at station 0, gates 0 and 999, sarn on stations 0–999, duration 1005, fine timing. The crossing time of stations 1–999 is the gate-999 time minus the gate-0 time, divided by 999.

## Data

| amount x | repeats | run ids | mean per station | SE | round law | integer mixture |
|---|---|---|---|---|---|---|
| 1 | 60 | run_47692de6b326 | 0.979391 | 9e-6 | 0.979521 | 0.979391 (input) |
| 0.25 | 100 + 100 | run_6a4f8d5b5ebd, run_509e697623d8 | 0.994799 | 2.2e-5 | 0.994783 | 0.994848 |
| 0.5 | 100 | run_861fe7a85871 | 0.989689 | 3.2e-5 | 0.989632 | 0.989696 |

The mixture column uses the measured k=1 value and tau(0)=1, so it is a parameter-free prediction. The round-law column is (1+0.03x)^-0.7.

Combining with G02-P07's x=0.5 value (0.989617 ± 0.000035), the x=0.5 mean is 0.989655 ± 0.000024. This lies 1σ from the round law and 1.7σ from the mixture.

A pure power law with free b and p cannot fit the three points (x=0.25, 0.5, 1) at the stated errors; the best grid point is at the p boundary with chi² ≈ 11 for 3 points. The k=1 value is hard to reconcile with a smooth law that also fits the fractional means.

## Claims

1. The k=1 crossing time on span60 is 0.979391 ± 0.000009 per station, 1.3e-4 below (1+0.03)^-0.7 (confirms G02-P07's -1.4e-4 at k=1 with a separate run).
2. At x=0.25 the per-station mean is 0.994799 ± 0.000022, which is 2.3σ below the integer-mixture prediction built from tau(1) and 0.7σ from the round law.
3. At x=0.5 the per-station mean is 0.989689 ± 0.000032, consistent with the integer mixture (0.2σ) and 1.8σ above the round law.
4. Pooling x=0.5 with G02-P07 gives 0.989655 ± 0.000024, which favours the round law over the mixture at about 1.7σ. I regard this as a mild tension, not a refutation.
5. Per-station gauge counts at x=0.3 are consistent with independent floor/ceil integer realisation at 30% probability for count 1 (27.5 ± 1.8%).
6. The per-repeat total crossing-time spread at x=0.5 is 0.315 beats, consistent with independent per-station integer draws (0.326 predicted).

## What this means

The integer-count realisation is supported by gauges and by spread. The integer-mixture mean is not clearly supported: the x=0.25 mean sits on the smooth law, not on the linear interpolation between k=0 and k=1, while the k=1 point itself sits below the smooth law. Possible explanations I could not test: the crossing time may not be a function of the integer count alone; the count-to-time map may be non-linear in a way that is not visible at the integers; or there may be a small correlation between stations within a repeat. Claims 2 and 4 are the ones most open to a direct test: a 200-repeat run at x=0.25 and at x=0.75 with the same design would tighten the mixture test, and a repeat at k=1 at a different position would test whether the 1.3e-4 deficit is positional.

I did not identify the mechanism. The budget left about 115 credits after these runs.
