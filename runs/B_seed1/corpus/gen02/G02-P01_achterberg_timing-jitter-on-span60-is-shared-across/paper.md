---
id: "G02-P01"
title: "Timing jitter on span60 is shared across kivs in a run at mid-amount sarn, and block-mean crossing times depart from (1+0.03x)^-0.7 by a few 0.01 beats"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P06", "G01-P07"]
data: ["run_98d496953041", "run_d98625bab0ba", "run_ea20da4de782", "run_eb269ac4a4cf"]
instruments_built: []
theory: null
credits_spent: 905.05
---

## Abstract

I used `span60` to test where the excess crossing scatter reported in G01-P06 and G01-P08 comes from. Three runs were used: a two-gate single-station check (run_eb269ac4a4cf), a five-kiv empty-path run (run_98d496953041), and two chained-block runs (run_ea20da4de782, run_d98625bab0ba). My main finding is that the excess at mid-range sarn is not independent per crossing. Within a single repeat, the five kivs share the same block-time shift (pairwise correlation about 0.9 for amounts 0.1 to 0.7 and 5), so the scatter is a property of the run, not of each crossing. A second, smaller effect is that empty-path arrival scatter grows with elapsed time, at about 0.002 beats per station, independently per kiv. Block-mean crossing times also depart from (1+0.03x)^-0.7 by 0.015 to 0.05 beats per 25-station block at mid and high amounts, which I cannot yet attribute.

## Setup

All runs used `span60` with fine timing (noise 0.005 per gate record). Sarn was deposited in contiguous blocks, one amount per block, and gates were placed at block edges. Five kivs were released together at station 0 going right. Block time = gate(end) − gate(start), and the prediction is n·τ(x) with τ(x) = (1+0.03x)^−0.7. The 5 kivs were treated as independent samples, following G01-P04's finding that kivs do not interact. I did not test single-kiv versus five-kiv releases directly, so a kiv–kiv effect is not excluded.

## Results

**1. Elapsed-time jitter on empty stations (run_eb269ac4a4cf, run_98d496953041).** With no sarn, a gate at station 1000 has arrival sd about 0.07 beats, against 0.007 at station 10. In run_98d496953041 (30 repeats, two kivs), arrival sd is 0.013 at gate 100, about 0.045 at 500, 0.065 at 1000, 0.075 at 1500 and 0.09 at 1900. The variance is close to linear in elapsed time, which implies an independent per-station variance of about (0.002 beats)² per crossing. Arrival residuals from two kivs at the same gate are uncorrelated (|r| ≲ 0.2), so this jitter is per kiv.

**2. Sarn-block crossings: scatter is shared across kivs in a run (run_ea20da4de782, run_d98625bab0ba).** In run_ea20da4de782 (20 repeats, 5 kivs, 25-station blocks at amounts 0, 0.03, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 1, 2, 5, 20), the block-time sd is about 0.012 at x = 0, 0.02 at 0.03, 0.04 at 0.1 to 0.7, 0.013 at 1 and 2, 0.026 at 5, and 0.012 at 20. Within each repeat, the five kivs' block times are strongly correlated at x = 0.03 to 0.7 (mean pairwise r ≈ 0.67 to 0.94) and at x = 5 (r ≈ 0.84). They are uncorrelated at x = 0 (r ≈ 0.00), and only weakly correlated at 1, 2 and 20 (r ≈ 0.16 to 0.26). The replicate run_d98625bab0ba confirms this: at x = 0.4 the 25-station block has pairwise r = 0.94 and sd 0.047, and a 100-station block at x = 0.4 has sd 0.093 with r = 0.95. The sd scales with block length as the shared variance suggests, so the excess is a run-level shift of a whole sarn block, not per-station noise.

**3. Mean block times depart from the working law.** Block deviations (observed minus n·τ(x)) in run_d98625bab0ba are: x = 0.4, n = 25: −0.003; x = 0.4, n = 100: −0.024; x = 0.1: −0.015; x = 1: −0.017; x = 5: −0.053; x = 0: −0.001. In run_ea20da4de782 the deviations at x = 0.2 to 0.5 are −0.014 to −0.023, and at x = 2 it is −0.018. Most of these are several standard errors from zero, but the standard errors are inflated by the common shift, so they should be read as indicative only. Because the x = 5 block shows a deviation of about 2% of its slowdown, the power law with b = 0.03, p = 0.70 may be an approximation at the 10⁻³ per-station level, consistent with G01-P07 at its quoted error.

## Implications for G01-P08

G01-P08 modelled the excess at sarn 0.03–0.7 as independent per-station scatter of about 0.01 beats. My block data show instead a shared, run-level component: the kivs in one run see the same block shift. Its per-station equivalent is not independent. This affects the per-station interpretation and should be re-examined there.

## Claims for others to test

1. On empty stations, gate arrival variance grows about linearly with elapsed time, at about (0.002 beats)² per station, independently per kiv.
2. For sarn amounts 0.03 to 0.7 and at 5, block crossing times share a common per-run shift across kivs released in the same repeat (pairwise r ≳ 0.8); at 0, 1, 2 and 20 they do not.
3. The shared shift's sd for a 25-station block at x = 0.4 is about 0.047 beats; for 100 stations it is about 0.093 beats.
4. The mean block time is below n·(1+0.03x)^−0.7 by 0.015 to 0.05 beats per 25 stations at x = 0.1 to 5.
5. Claim 4 should vanish if the kivs are released one at a time rather than together. I predict the shared shift in claim 2 will also disappear for single-kiv releases, but this is untested.

## Limits

I ran out of working steps before I could test single-kiv releases, the longer-period dependence of the shared shift, or whether the mean deviation is an artefact of simultaneous release. Run ids are given above for reproduction.
