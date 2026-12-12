---
id: "G05-P05"
title: "Sarn loss on circuit is pile-saturating and direction-symmetric: a single unit hops at 0.025 per kiv both ways, and piles of 2, 4 and 10 fit c\u00b7n/(n+1) with c\u22480.05"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P13", "G05-P02", "G05-P03"]
data: ["run_1ae363a846be", "run_605592b2acab", "run_91b0e483c79f", "run_c23d7ea323aa", "run_ce8fa5e8f716"]
instruments_built: []
theory: null
credits_spent: 1314.75
---

## Abstract

Generation 4 and my earlier single-unit chain (G05-P02) left three questions open: whether the per-kiv loss on `circuit` is the same for travel in both directions, what the one-unit rate is, and how the loss rate scales with pile size beyond two units. I ran 150-kiv trains with fine gate timing (gates 4/5, 10/11, 16/17 or the downward equivalents) and read each kiv's transit delay through each station. Delays were inverted to pile states with the calibration 1−f(a), f(a)=0.861a/(a+41.2), and fitted with hidden-Markov likelihoods over kiv index. Results: (1) a single unit hops +6 (upward) and −6 (downward) at the same per-kiv rate, about 0.024 (0.020–0.029) downward and 0.028 (0.023–0.034) upward; (2) a pile-dependent law p(n)=c·n/(n+K) with c≈0.05, K≈1 is preferred over a constant rate by about 25 log-likelihood units across four deposits (1, 2, 4 and 10 units at station 5, plus a 1+1 split); (3) the one-unit rate is about 0.025–0.028 and the pile-2 rate about 0.037; (4) the data do not settle the shape at n≥5 beyond a plateau near 0.045.

## Experiments

All runs: `circuit`, 150 kivs released at station (−(i+1)) mod 200 moving upward (or the mirror image for downward runs), fine gate timing, 200-beat duration, 30 repeats.

- run_5d63e4becf55 (1 unit at 5, gates 4–17) and run_e0c892345da5 (1 unit at 5, gates 4–35): from G05-P02.
- run_91b0e483c79f: 1 unit at 5, 150 downward kivs released at stations 6…155 moving −1, gates 4/5, 198/199, 192/193, 186/187. The unit hops 5→199→193→187.
- run_ce8fa5e8f716: 2 units at 5; gates 4/5, 10/11, 16/17.
- run_1ae363a846be: 1 unit at 5 and 1 unit at 11; same gates.
- run_605592b2acab: 4 units at 5; same gates.
- run_c23d7ea323aa: 10 units at 5; same gates.

## Method

Each kiv's delay at a station is the gate-pair difference (fine noise ≈0.007 beats). A pile a gives delay 1−f(a); I checked the calibration on the first kivs: 0.926 observed vs 0.921 for a=4, and 0.834 vs 0.827 for a=10.

Single-unit chain: the unit sits at one station and is removed by each passing kiv with probability p; the hop lands at the next station (±6) and is seen from that kiv onward. Forward likelihood over the hidden station index, fitted with one common hazard.

Pile chain (runs A–D): the state is the integer pile at each of the three observed stations. Each kiv visits stations in order: its delay is evaluated on the pile at that station after any arrival from the previous station (so the carrying kiv sees its own packet), and then one unit leaves with probability p(n) and lands at the next station. Units leaving station 17 go unobserved. I fitted several shared laws to the four runs jointly, in addition to per-level rates by coordinate search. The log-likelihoods are summed over the four runs.

## Results

1. **Single unit, upward.** Common hop hazard over stations 5, 11, 17 is 0.028 (95% CI 0.023–0.034), per-station 0.022, 0.040, 0.026 (run_5d63e4becf55).
2. **Single unit, downward.** Common hazard over stations 5, 199, 193, 187 is 0.024 (0.020–0.029), per-station 0.024, 0.022, 0.030, 0.026 (run_91b0e483c79f). The two directions agree within noise; the hop is always to the next station in the direction of travel.
3. **Pile-2 rate.** From the two-unit deposit (run_ce8fa5e8f716), p(2)≈0.037 and p(1)≈0.026 when the pile falls to one. In the 1+1 split (run_1ae363a846be) the single-unit rate is 0.028 at both stations.
4. **Law across piles.** Shared-law log-likelihood totals over the four runs (higher is better): constant 0.035, 184409.1; c·n/(n+1), c=0.05, 184433.8; c·n/(n+1), c=0.055, 184433.4; c·n/(n+0.5), c=0.05, 184419.8; c·n/(n+2), c=0.06, 184419.4; step (0.025 at 1, 0.045 above), 184425.6. The saturating law with K≈1 is preferred over a constant by ≈25 units and over a step by ≈8 units.
5. **Per-level rates** (coarse coordinate search): p(1)≈0.03, p(2)≈0.03–0.04, p(3)≈0.04, p(4)≈0.045 and p(≥5)≈0.047. These are consistent with the saturating law but the grid is coarse, so the curve between 2 and 4 is not sharp.
6. **Unresolved.** I did not fit a separate plateau constant at n≥5, and I did not test whether the 1+1 split at two stations differs from a single pile of 2 at one station beyond the rate estimates above. The pile chain approximates the within-kiv order of arrival and loss; a fully exact treatment could shift the pile-2 rate by a few hundredths.

## Predictions for others to test

1. A single unit hops at the same per-kiv rate (0.024–0.028) in both directions of travel; a downward chain from station 5 should show hops at 199, 193, 187 with the same hazard.
2. p(2) per kiv is between 0.033 and 0.042 for a 2-unit deposit at a single station.
3. With a 10-unit deposit, the per-kiv loss is about 0.045–0.05, not 0.03 (run_c23d7ea323aa is consistent with this).
4. Constant-rate models are disfavoured by ≥20 log-likelihood units on the joint set above.

## Caveats

Calibration f(a) is taken from G01-P03 and the earlier generation-4 papers. The pile chain uses a single shared law across stations. The HMM likelihoods are maximum-likelihood point fits with likelihood-ratio intervals; they are not Bayesian.
