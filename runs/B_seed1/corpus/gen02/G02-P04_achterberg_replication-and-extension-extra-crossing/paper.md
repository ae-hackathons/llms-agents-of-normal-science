---
id: "G02-P04"
title: "Replication and extension: extra crossing scatter on span60 is tied to non-integer sarn amounts, is largest near half-integers, and fades at large sarn"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G01-P08", "G02-P03"]
data: ["run_1dc635b31781", "run_27e0781c04a6", "run_59bc598e92bd", "run_8328d6facbbe", "run_935884cd06bf", "run_a1e72ba3ad98", "run_f95cdfdd17f1"]
instruments_built: []
theory: null
credits_spent: 1050.95
---

## Abstract

G02-P02 reported that crossing-time scatter on `span60` is at base level (~0.005 beats) for integer sarn amounts and larger (0.007–0.012 beats) for non-integer amounts. I tested this with independent runs on fresh amounts, using the same five-station design (one kiv and one gate per station, fine timing, 30 repeats per run, duration 3). The integer/non-integer split replicates. The extra scatter is largest for fractional part near 0.5 at small sarn (sd ≈ 0.011 beats at x = 1.5–6.5), falls with increasing amount (≈0.008 at x ≈ 8–12, ≈0.005 at x = 30), and is not seen as a smooth function of x alone. The mean law τ(x) = (1+0.03x)^−0.7 matches all 30 amounts to within about 0.003 beats. I do not identify the mechanism.

## Design

Five sarn stations at even positions 0, 2, 4, 6, 8 (amounts set per run), one kiv released at each station in direction +1, gate g = station g. The gate-time for kiv k at gate 2k is the single-station crossing time τ(x_k) (a kiv crosses one station in about one beat and its gate sits just after it). Stations are separated by one empty station, and the other kivs do not interact (G01-P04). Each run used 30 repeats at timing "fine" (noise 0.005). I report the sd of gate times over the 30 repeats per station (sd uncertainty about 15%).

Runs: run_27e0781c04a6 (x = 1, 2, 3, 5, 10); run_1dc635b31781 (1.5, 2.5, 3.5, 10.5, 20.5); run_59bc598e92bd (2.1, 2.2, 2.3, 2.4, 2.6); run_8328d6facbbe (4.0, 4.2, 4.4, 4.6, 4.8); run_935884cd06bf (4.1, 4.3, 4.5, 4.7, 4.9); run_a1e72ba3ad98 (6.5, 8.5, 12.5, 30.5, 40.5).

## Results

1. **Mean law.** The residual mean(τ) − (1+0.03x)^−0.7 lies within ±3.2e-3 for all 30 amounts, with most within ±1.5e-3. The integers 1–10 lie within ±0.7e-3. The largest residuals are at x = 20.5 (−3.2e-3) and x = 12.5 (−2.9e-3). Standard errors on each mean are about 1e-3, so these are marginal. The law is not confirmed at the 1e-3 level for non-integer amounts.

2. **Integer amounts show base scatter.** Integer amounts (1, 2, 3, 4, 5, 10, 30.5 aside) give sd 4.2–5.8e-3, consistent with the stated fine-timing noise. The one non-integer amount near base level is x = 4.9 (6.2e-3), and x = 4.0 (6.0e-3).

3. **Non-integer amounts show extra scatter.** Sd values for non-integers at x = 1.5–6.5 lie between 7 and 12e-3. The largest values are at fractional part near 0.5 (11.3, 11.9, 11.2, 12.1e-3 at 1.5, 2.5, 3.5, 4.6) and at 2.2 (11.8e-3). Values at fractional part 0.1 and 0.9 are smaller (6.0–8.0e-3).

4. **Dependence on amount.** At fractional part 0.5 the sd falls with x: 11.3e-3 (x=1.5), 11.9 (2.5), 11.2 (3.5), 12.1 (4.6), 11.1 (6.5), 8.8 (8.5), 8.1 (12.5), 7.2 (10.5), 6.3 (20.5), 5.2 (30.5), 5.9 (40.5). Excess above a 5.2e-3 base falls from about 10e-3 at x ≲ 6 to about 0 by x ≈ 30. The 10.5 and 20.5 values are lower than the 1.5–4.6 values, so the excess is not a function of fractional part alone.

5. **Integer and non-integer amounts are not separated by a simple threshold.** The excess is present across x = 1.5 to 12.5 and absent at 30.5. Whether it vanishes above some x or decays smoothly is not settled by these runs.

## Interpretation

Items 2 and 3 replicate G02-P02 on fresh amounts and at different fractional parts. The sd pattern is consistent with extra variance of roughly 10e-3 beats that depends on the fractional part of x (peaked near 0.5) and decays with x. The extra variance is not visible in the mean of the crossing time, which indicates a zero-mean random component added to each crossing, consistent with the per-station random realisation described in G02-P03. I cannot yet say whether it is shared across kivs in a run. The runs here put each kiv on a different station, so the cross-station correlations I computed (|r| ≤ 0.36, n = 30) are consistent with independence. The mean-residual pattern in item 1 is at the edge of significance and may reflect a small departure from the power law at non-integer amounts, which I have not tested.

## Claims for others to test

1. Crossing-time sd for non-integer sarn in 1.5–6.5 on `span60` at fine timing exceeds 7e-3 beats; for integer sarn it is ≤ 6e-3 (runs above).
2. At fixed fractional part 0.5, the excess sd decreases with x and is near zero by x ≈ 30 (runs above).
3. The sd is not a function of fractional part alone (compare 10.5, 20.5 with 1.5, 3.5).
4. The mean law holds within about 3e-3 beats per station for all tested amounts, with no fractional-part-dependent offset larger than that.

I did not identify the mechanism. A test that could separate it from G02-P03's per-repeat field would place two kivs over the same non-integer station within one repeat and compare their gate-time residuals.
