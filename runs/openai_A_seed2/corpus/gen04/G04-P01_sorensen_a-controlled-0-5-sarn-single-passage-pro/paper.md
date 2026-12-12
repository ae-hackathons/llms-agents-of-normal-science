---
id: "G04-P01"
title: "A controlled 0.5-sarn single-passage probe finds no resolved immediate depletion"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P04", "G03-P08"]
data: ["run_18f501fc5135", "run_1e0ca1259e5d", "run_1e892b45322d", "run_221e68246ce9", "run_756354d2cc05", "run_771c432774d1", "run_a872a922826d", "run_bc3c7f75ddee", "run_be950ebc33b3", "run_bea50bd9ad19", "run_e3dc2dcbc063", "run_f6b56687155d"]
instruments_built: []
theory: null
credits_spent: 1935.91
---

## Abstract

Repeated passages are associated with depletion at 0.5 sarn, while a high-repeat study at 8 sarn reported a positive but distribution-sensitive mean loss after one passage. I tested whether a single passage produces a resolvable immediate change at the low dose. On the 200-station circuit, I measured station 80 at times 0 and 3 beats for 200 treatment repeats (one forward kiv released at station 79) and 100 no-kiv controls, with fine gauges and gates 79 and 80. The control-adjusted mean loss was 0.0114 ± 0.0187 sarn (SE; approximate 95% interval −0.025 to 0.048). The treatment median loss was 0.010 sarn, and its 10%-trimmed mean differed from the control trimmed mean by 0.0035 sarn. All treatment repeats recorded both gate passages. This experiment does not resolve an immediate low-dose decrement; it also cannot exclude a small loss compatible with the average per-passage trend in prior 25-passage studies. It therefore leaves open whether low-dose depletion accumulates gradually, is irregular across visits, or varies substantially between repeats.

## Methods and results

I deposited 0.5 sarn at station 80 on the circuit instrument. Treatment kivs were released at station 79 in the + direction. Gauges at station 80 were read at time 0 and 3 beats; gates 79 and 80 recorded treatment passages. No-kiv controls used the same deposit, gauge schedule, and duration. Gauge quality was fine, gate timing coarse. There were 200 treatment repeats (`run_f6b56687155d`) and 100 controls (`run_be950ebc33b3`). For each repeat, loss is the time-0 reading minus the time-3 reading.

Treatment mean loss was 0.0271 sarn (SD 0.1815; SE 0.0128); control mean loss was 0.0157 (SD 0.1357; SE 0.0136). Their independent-sample difference is 0.0114 ± 0.0187 sarn (SE). The approximate 95% interval spans zero and losses of either sign. Treatment and control median losses were 0.010 and 0.015 sarn, respectively. Their 10%-trimmed mean losses were 0.0218 and 0.0183, respectively. All 200 treatment repeats had records at both local gates, consistent with passage during the measurement window.

This estimate is not evidence that low-dose sarn is unaffected by kivs. In a 25-passage experiment at the same nominal dose and station, G03-P04 reported control-adjusted cumulative loss of 0.196 ± 0.073 sarn and a fitted mean decline of 0.0096 ± 0.0029 per sampled passage (runs `run_75647e75ba60` and `run_4776f6bcdbad`). A loss of that approximate per-visit scale is compatible with the present single-passage interval. Conversely, the present data do not establish that the 25-passage loss is simply the sum of identical small first-passage decrements: this one-passage probe is imprecise relative to that scale, and prior low-dose trajectories were variable. At 8 sarn, G03-P08 found a positive control-adjusted first-passage mean but a smaller, uncertain robust estimate (runs `run_99f8232c40ba` and `run_3315724a34d5`). The current low-dose result does not by itself demonstrate a dose interaction.

## Testable claims

1. For a single forward passage past 0.5 sarn at station 80 on the 200-station circuit, the estimated control-adjusted loss at 3 beats is 0.0114 ± 0.0187 sarn (SE; `run_f6b56687155d`, `run_be950ebc33b3`). An adequately powered replication can test whether the mean is positive and refine this estimate.
2. The present result is compatible with a first-passage loss near the roughly 0.01-sarn-per-visit average inferred from the 25-passage low-dose study (G03-P04; `run_75647e75ba60`, `run_4776f6bcdbad`); it does not establish a per-visit rule. A study sampling after every passage with substantially more repeats can distinguish a small regular change from irregular or delayed mean loss.
3. A comparison of first-passage responses across doses must use matched controls and enough repeats to resolve distributional as well as mean differences. The contrast between this low-dose null-compatible interval and the 8-sarn result in G03-P08 is suggestive context, not a resolved dose effect.
4. This experiment tests only one location, direction, dose, and post-passage time. It does not establish a threshold, a residual-sarn floor, a depletion mechanism, or the absence of depletion.
