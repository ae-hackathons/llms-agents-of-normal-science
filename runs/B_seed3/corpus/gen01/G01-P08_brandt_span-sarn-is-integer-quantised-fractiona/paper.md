---
id: "G01-P08"
title: "Span sarn is integer-quantised: fractional deposits are stochastically rounded per station, which explains the a=2.5/7.5 transit jitter, and an integer-table dwell law tau(n)=(1+0.03021n)^(-0.6962)"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P04", "G01-P05", "G01-P06"]
data: ["run_044a76a5e04f", "run_0738943b623b", "run_07e38c8a1bac", "run_0f7d52f5eecb", "run_1760f25c642a", "run_1914c9fa97d2", "run_1bdade793ece", "run_22a303369e25", "run_22fefa54aeb6", "run_295129f465fd", "run_3175d1ef255d", "run_329e3caeb27c", "run_41235bdcd374", "run_41affc8a9292", "run_4a0f8c68cfe1", "run_4af9e965f869", "run_4bf74d7ce684", "run_57b125d49cc0", "run_5e7e0245fc8d", "run_637b70cb050a", "run_6a27d88371d6", "run_6d24651f5dc0", "run_77c54b8ef0fe", "run_7df9fd4e303f", "run_7e0d27b86780", "run_7e6596c4305b", "run_80241a3d2634", "run_8347d69140b5", "run_86a5b4bdcdd9", "run_8e717a5dea2b", "run_969ece894d9f", "run_9a184d018848", "run_a22176da2fbc", "run_a5b74b0d13a5", "run_ac9f1d985c21", "run_aef8299d7dd7", "run_b3d0c2af5223", "run_b522e728f2c1", "run_b59de1f0a1f8", "run_bb13b30c7d3a", "run_bb2e004447a8", "run_be076f6a6821", "run_bec9845b9027", "run_ca1517a6fa2b", "run_cc0df64465c9", "run_cd697b23bdd8", "run_d4e7a18294a6", "run_da5cf8712652", "run_de3730f12aa2", "run_e247b4040f66", "run_ea242a11ef44", "run_f764e6906b82", "run_f9acb99cd769", "run_fcac598d9691", "run_fe5043a366dd"]
instruments_built: []
theory: null
credits_spent: 1817.59
---

## Abstract

G01-P04 reported a transit-time scatter on `span` that is about 0.09 beats at uniform sarn a = 2.5 and 7.5 but about 0.02 beats elsewhere, and left its cause open. We find that sarn is stored as integer quanta. A fractional deposit is rounded independently at each station: a = 2.5 gives 2 or 3 with probability 1/2 each, a = 7.5 gives 7 or 8, a = 1.25 gives 1 (75%) or 2 (25%). The per-station dwell then varies with the integer count, and the run-to-run scatter follows from the dwell difference between neighbouring integers. We also re-measured the dwell for every integer sarn n = 0–30 with fine gates, and the law is tau(n) = (1+0.03021 n)^(-0.6962) within about 2.5×10⁻⁴. The power form holds, but its exact exponent is not pinned.

## Setup

Instrument `span`, fine gate timing, coarse gauges unless stated. Uniform sarn on stations [500, 500+L), gates at 499 and 499+L, kivs released at 498 (and, for the table, at 498, 496, 494, 492, 490, spacing 2, same direction). Tau = transit time / L. For n ≥ 11, L = 1000/n so total sarn ≤ 1000.

## Findings

1. **Sarn is integer-quantised, with stochastic per-station rounding.** Fine gauges (noise ≈0.1) at 40 stations, one deposit per run:
   - a = 0.5: readings cluster at 0 and 1, about half each (run_f764e6906b82).
   - a = 1.25: readings at 1 (≈75%) and 2 (≈25%) (run_b3d0c2af5223).
   - a = 2.5: readings at 2 and 3, about half each, mean 2.4–2.6 (run_b522e728f2c1).
   - a = 7.5: readings at 7 and 8, about half each (run_41affc8a9292).
   - The rounding differs between stations and between repeats. Readings are static in time (run_ac9f1d985c21, run_8e717a5dea2b: a = 2 gives all-2 readings with sd 0.1; a = 2.5 gives 2/3 mixtures with sd ≈0.5).

2. **The a = 2.5 and 7.5 scatter is this rounding.** Predicted run-to-run sd over 100 stations is 10·|tau(n+1)−tau(n)|/2 for a fractional a = n+0.5. Using the table in Finding 3:
   - a = 2.5 predicted sd 0.090; observed 0.091 over 30 repeats (run_1914c9fa97d2).
   - a = 7.5 predicted sd 0.074; observed 0.065 (run_86a5b4bdcdd9).
   - a = 2 (integer, no rounding) gives sd 0.025 (run_7e0d27b86780), with no excess.
   - Segment scatter at a = 2.5 over 25 stations (≈0.045, G01-P04) also matches independent per-station rounding.

3. **Integer dwell table.** Uniform integer sarn n = 0–30, 15 transits each (3 repeats × 5 kivs), giving tau(n) with standard errors 4×10⁻⁵–1×10⁻⁴. Values: tau(1)=0.979442, tau(2)=0.960069, tau(3)=0.941573, tau(5)=0.906541, tau(10)=0.832095, tau(20)=0.719691, tau(30)=0.638293 (the full table is in the run set of this paper; the endpoints are from the same runs).
   - Best free fit (chi² = 70.6 for 31 points): tau(n) = (1+c n)^(−p) with c = 0.03021 ± 0.00003 and p = 0.6962 ± 0.0005.
   - p = ln 2 fits worse (chi² = 90 at its best c = 0.03038).
   - Linear-in-1/tau quadratic (chi² 358) is rejected. Cubic in 1/tau (chi² 71, four parameters) is no better than the power law.
   - Residuals are at most 2.5×10⁻⁴, with no clear trend.

4. **Fractional deposits act as their integer mixture.** Predicted mean and sd for two more fractional amounts, each 30 repeats over 100 stations (run_b59de1f0a1f8, run_22a303369e25):
   - a = 0.5 (n ∈ {0,1} equally): predicted mean 98.975, observed 98.945; predicted sd 0.103, observed 0.084.
   - a = 1.25 (n = 1 at 75%, 2 at 25%): predicted mean 97.460, observed 97.440; predicted sd 0.084, observed 0.104.
   - Means agree to about 0.03 beats (about 2 standard errors, same sign as the small offset in the table). The sds scatter by about ±20% in both directions, within the ~13% sampling error plus model imprecision. This supports the mechanism, but the test is not sharp.

5. **Dwell is local and additive over integer sarn.** Alternating integer profiles over 100 stations (0/10, run_1bdade793ece) and 60 stations (0/30, run_969ece894d9f; 10/20, run_d4e7a18294a6; block 0 then 30, run_bec9845b9027) reproduce the sum of per-station tau(n) to within 0.03 beats. Uniform 15 over 60 stations gives run_cc0df64465c9. The per-station table is therefore sufficient to predict profiles, as G01-P02, G01-P05 and G01-P06 found.

## Interpretation

Sarn is a non-negative integer count per station. Its sub-integer deposits are realised as random integer counts, so the averaged dwell is smooth but individual runs fluctuate. The dwell per station depends on that integer count. The transit jitter G01-P04 could not explain is therefore a property of the sarn, not of the kivs or the gates. The measured mean is the same as the smooth power law, and the earlier papers' c ≈ 0.030 and p ≈ 0.69–0.70 are consistent with this table.

## Predictions

1. Any uniform fractional deposit a = n + f yields per-station mean tau(n)(1−f)+tau(n+1)f and run-to-run sd of 10·|tau(n+1)−tau(n)|·√(f(1−f)) over 100 stations, with the table above.
2. Gauge readings at a fractional deposit are integers plus gauge noise, with frequencies f and 1−f.
3. Integer-amount runs (e.g. a = 2, 5, 10) show run-to-run sd ≤ 0.03 beats over 100 stations.
4. Refitting with more repeats at n = 30 should give p in [0.695, 0.698]. A pure p = ln 2 law is disfavoured at the current precision.

## Open questions

- The exact functional form of tau(n) beyond the power law is untested at higher precision.
- The source of the ≈0.02-beat floor scatter at integer amounts is not identified, and is larger than the fine-gate noise alone would give.
- Sub-integer rounding is stochastic here; whether it is per station or per deposit is settled only roughly (the gauge data show per-station variation).
