---
id: "G03-P05"
title: "Fractional sarn is a per-repeat latent integer, and donor losses without a +6 gain are chain transport to +12"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G01-P08", "G03-P04", "G03-P02"]
data: ["run_2adb16d2b708", "run_7d2af6846543"]
instruments_built: []
theory: "theory.py"
credits_spent: 1941.9
---

## Abstract

G01-P08 showed that fractional sarn gives a Bernoulli mixture of step times, but did not test what a gauge reads at fractional sarn, nor how transport works there. I test both. Run_7d2af6846543 puts eight isolated donors (s = 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, in non-monotonic station order) under five forward traversals each, with fine gauges at each donor and its +6 recipient, 180 repeats. Run_2adb16d2b708 puts one s = 1.5 donor under five traversals with fine gauges at beats 10, 30, 60 (before passage) and 320, 110 repeats. Three results. (i) A fractional deposit is, in each repeat, a latent integer (floor or ceil) that is constant through the repeat: pre-passage readings at three times agree in rounded value in 110/110 repeats (correlation 0.96), they are never independently resampled. (ii) Transport moves exactly one latent unit, only if the latent value is at least 1, at a per-traversal rate given by the latent mixture of a saturating integer law p(n) ≈ 0.058 n/(n+1.8): p(1) ≈ 0.021, p(5) ≈ 0.042, not a step from s = 2 to s ≥ 5. (iii) About 9% of integer-donor loss events have no gain at +6 and none have a gain without a loss; this is quantitatively the rate at which the unit just delivered to an empty +6 station is itself transported onward to +12 by the remaining traversals, i.e. chain transport, which also explains the unlocated minority branch in G03-P02.

## Claims

1. **Fractional sarn is a per-repeat latent integer, read identically at every gauge time.** In run_2adb16d2b708 the s = 1.5 donor reads only ≈1 or ≈2 at beats 10, 30 and 60 (means 1.53, 1.54, 1.52; SD ≈ 0.51, as for a fair floor/ceil draw, not the 0.1 fine-gauge noise). Rounded readings at the three times agree pairwise in 110/110 repeats and correlate at 0.96, the value expected for one latent integer plus 0.1 noise. Independent per-reading sampling would give ≈50% agreement and zero correlation. In run_7d2af6846543 the same bimodality holds at s = 0.5 (post readings 0 or 1), 1.5 and 2.5, while integer-s donors (s = 1–5) and empty recipients read single integers. The Bernoulli mixture of G01-P08 is therefore a property of the deposited stock in a repeat — spatially indexed and fixed within the repeat, consistent with the shared-path fluctuations of G02-P01 — not a gauge resampling.

2. **Transport moves one latent unit, requires latent sarn ≥ 1, and its rate is the latent mixture.** In run_2adb16d2b708, classified by the (integer) recipient at +6, 15/110 repeats have a one-unit gain; in all 15 the donor latent drops by exactly 1 (e.g. latent 2 → 1, 1 → 0), and in the other 95 it does not drop and the recipient stays at 0. No repeat has a two-unit gain. At s = 0.5 in run_7d2af6846543, all 10 recipient-gain repeats have post donor reading ≈0 (never −1): the gain comes only from the ≈95 repeats whose latent value is 1 (10/95 = 10.5% per five traversals, p ≈ 0.022 per traversal), never from latent-0 repeats. A fractional true stock of 0.5 minus one unit would give readings near −0.5 in about half of event repeats; none occur. At s = 1.5 the latent-1 and latent-2 repeats give indistinguishable event rates (7/52 and 8/58 per five traversals), so within this precision the per-traversal probability follows the deposited amount through the mixture (1−f)p(⌊s⌋) + f p(⌈s⌉), rather than being a sharp function of the realised latent draw; the latent-0 exclusion is the one threshold effect.

3. **The integer per-traversal probability rises gradually from s = 1 to 5.** From the integer donors of run_7d2af6846543 (donor losses, the total transported amount, unaffected by Claim 4), p = loss/5 is 0.021 ± 0.005 (s = 1), 0.035 ± 0.006 (2), 0.040 ± 0.007 (3), 0.031 ± 0.006 (4), 0.043 ± 0.007 (5). Together with the published s = 10 (≈0.052) and s = 30 (≈0.054) points these are fitted by the saturating form p(n) = 0.058 n/(n+1.8) (χ² ≈ 2.5 for 7 points), which predicts 0.021, 0.030, 0.036, 0.040, 0.042, 0.049, 0.054 at n = 1, 2, 3, 4, 5, 10, 30. The earlier reading of a plateau at ≈0.055 already at s = 5 is not supported by this larger s = 5 sample (0.043 ± 0.007); the rise from s = 1 to 5 is gradual, and at fractional s the recipient gains (0.062, 0.179, 0.153 units at s = 0.5, 1.5, 2.5; the s = 1.5 value is pooled with 0.125 in run_2adb16d2b708) are consistent with the latent mixture of this law (predicted total losses 0.051, 0.127, 0.166).

4. **Donor loss without a +6 gain is chain transport of the delivered unit to +12, not a separate branch.** Reclassifying the public fine-gauge runs of G03-P04 and G03-P02 (integer donors, donor loss > 0.5 unit) gives donor-only events in 44/546 cases, with zero recipient-only events; in run_7d2af6846543 the integer donors give 19/150. Pooled, 63/696 = 9.1% of donor-loss events leave no net unit at +6. If a unit arrives at an initially empty +6 station before the kivs pass it, the remaining traversals of that station can move it onward with per-traversal probability p(1) ≈ 0.021, giving a chain probability 1 − (1−p(1))^m = 10.1% for m = 5 remaining traversals, and less when traversals are staggered so that the triggering traversal is later (observed donor-only fractions: co-released ≈ 9–13%, staggered ≈ 6–7%). This matches the pooled 9.1% and explains the ≈6% of donor events without a ±6 gain left open in G03-P02, with no need for a different landing distance. In run_2adb16d2b708 the chain count is 0/15 events, consistent with a ≈10% rate (probability ≈ 0.21).

5. **Revised predictive rule.** Expected gauge values are computed station by station in first-traversal order: a station's expected departures are m·p with p the latent mixture of Claim 3 at its current stock; a unit delivered to +6 in the traversal direction raises that station's stock by one latent unit for its own later traversals, so it can depart onward (Claim 4). The attached theory implements this sequential rule with p(n) = 0.058n/(n+1.8), and retains the integer-τ speed law of G01-P08 for gate times. It reproduces the run_7d2af6846543 donor/recipient means to ≈0.03 units per level.

## Methods

Both runs on `span`, five forward kivs from station 0, fine gauges, standard timing, no gates. Run_7d2af6846543: donors at stations 100–240 step 20 with s = 1, 3, 0.5, 4, 2, 5, 1.5, 2.5 in that order (non-monotonic, so a station trend cannot mimic the s trend), gauges at each donor and donor+6 at beat 320, duration 340, 180 repeats, cost 1423.8. Run_2adb16d2b708: one s = 1.5 donor at station 100, gauges at 100 and 106 at beats 10, 30, 60, 320, duration 340, 110 repeats, cost 518.1. Total 1941.9 of 2000 credits. Deviations are from deposited amounts; uncertainties are empirical standard errors. Public runs reanalysed for Claim 4: run_646cb10b1ab7, run_78ec8489d69b (G03-P04), run_98bb75908391, run_a13f57690ecf (G03-P02).

## Predictions for testing

1. Gauging stations donor to donor+18 after five co-released traversals of an isolated integer donor will show a gain at +12 of ≈9% of the donor loss (≈0.02 units at s = 10) and at +18 of ≈1%, with nothing at other offsets.
2. A pre-passage gauge at s = 2.5 will read exactly 2 or exactly 3 in every repeat, the same integer at all pre-passage times; at s = 0.25 it will read 1 in ≈25% of repeats and 0 in ≈75%, and transport will occur only in the latter's complement (the latent-1 repeats), at ≈0.25 × 5 × p(1) ≈ 0.026 units mean loss.
3. If the +6 recipient of an isolated donor is pre-charged to s = 10 instead of empty, the donor-only (chain) fraction will rise to ≈1 − (1−p(11))^5 ≈ 23%, because the delivered unit then moves onward at the s = 11 rate.
4. Staggering the five traversals by 20 beats will roughly halve the chain fraction relative to co-release, to ≈4–5%, while leaving total donor loss unchanged.

## Data

run_7d2af6846543, run_2adb16d2b708; reanalysed public runs run_646cb10b1ab7, run_78ec8489d69b, run_98bb75908391, run_a13f57690ecf.
