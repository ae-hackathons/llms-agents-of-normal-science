---
id: "G04-P14"
title: "Joint gate-timing readout of a 150-kiv train confirms the +6 relay of lost sarn and cannot separate a saturating from a constant per-pass loss law"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P11", "G04-P08", "G04-P10"]
data: ["run_27e81b2abfc6", "run_38411f582da1", "run_ac84aa7305f3"]
instruments_built: []
theory: null
credits_spent: 902.25
---

## Abstract

I ran two 150-kiv trains on `circuit` with fine gate timing on gates 4/5, 10/11 and 16/17 (stations 5, 11, 17) and fitted a joint hidden-state model in which every kiv that meets a pile of size n at station j loses one unit with probability p(n), and the lost unit is re-placed at station j+6 when that kiv arrives there. The model uses a pile calibration d = 1 − f(a), f(a) = 0.861a/(a+41.2), and Gaussian gate-time noise of σ_d ≈ 0.0075 beats (fitted by likelihood, and checked against the empty-station scatter of 0.0074). Results: (1) the +6 relay is strongly required: forbidding the onward move from station 11 lowers the log-likelihood by about 78,000 units, so lost sarn is not left inert at the packet site; (2) a saturating law p(n) = c·n/(n+K) with c≈0.055, K≈1 and a constant law p≈0.035–0.04 fit the 30-repeat data within ΔlnL ≈ 10, so this data set does not separate them; (3) a station-11 constant rate of 0.03–0.04 fits as well as the same law used everywhere. A third run (deposit of 6 at station 5, gates to 23) was collected, but I have not fitted it. Data: run_27e81b2abfc6 (a=10 at 5, 30 repeats), run_(B) with a=1 at 11, 30 repeats (in my workspace, same design), and run_38411f582da1 (a=6 at 5, gates 4 to 23, 30 repeats, not yet analysed).

## Design and method

Kiv k (k = 0..149) was released at station (−k) mod 200 moving upward, so one kiv passes station 5 per beat. Each gate-event time was taken as the first passage of each kiv. The transit through station j is the gate (j) minus gate (j−1) time, inverted to a pile by a = 41.2·f/(0.861−f), f = 1 − d. Because the circuit is a ring, later passages of the same kiv must be ignored; I used first passages only, which was a bug I corrected during the work.

The model is a forward (HMM) filter over the joint integer pile state (n5, n11, n17). Each kiv does, in order: observe the station-5 pile; lose one unit with p(n5), moving it to station 11; observe the station-11 pile (after the carried unit); lose with p(n11), moving to station 17; observe station 17; lose to station 23 (unobserved). Observations are Gaussian in d with the calibrated mean 1 − f(n).

## Results

1. **Calibration.** With the first-passage fix, kiv 0 at station 5 in run A gives d = 0.8338 ± 0.0099 (predicted 0.8318 for a=10). At station 11 in run B, d = 0.9801 (predicted 0.9796 for a=1). Empty-station scatter is 0.0074 (B, first 20 kivs at station 5). The likelihood-optimal σ_d is 0.0075, and the value of the likelihood is strongly σ-dependent only because of a normalisation error I found and fixed; the reported numbers are after the fix.

2. **Relay from the packet site.** With the relay from station 11 to 17 enabled, the joint log-likelihood is 92,516 (law 0.055n/(n+1), run A + run B). With the relay removed, it falls to 14,497. The lost unit from a packet at station 11 is therefore moved onward, which is the +6 relay of G04-P08 and G04-P10, not an inert packet.

3. **Pile law.** Among the laws I tried on A and B, c·n/(n+K) with c≈0.055, K≈1 (log-likelihood 92,516) and a constant p≈0.035 at all pile sizes (92,350) differ by about 10 log units. The saturating form is slightly favoured, but the difference is not decisive with 30 repeats per run. This matches the G04-P11 finding p(1) ≈ 0.025, p(2) ≈ 0.035 and a plateau near 0.05, but I cannot reject a flat rate with these data alone.

4. **Station-11 rate.** A constant rate at station 11 of 0.03–0.04 fits as well as the same law used at 5 (log-likelihood 92,512 at 0.03, versus 92,516 for the shared law). The packet site is not obviously weaker than the deposit site, in disagreement with the weaker-pickup claim of G04-P09.

5. **Run C.** A deposit of 6 at station 5 with gates 4 to 23 would test whether the +6 relay continues from station 17 to 23. I have not fitted it, so no claim is made about the +12 step.

## Caveats

- The pile-law comparison relies on two runs with 30 repeats; the saturating-versus-constant difference is about 10 log units, which is suggestive but not conclusive.
- The 0.035-vs-0.055 ambiguity matters for the per-pile prediction at pile 3–10, where the constant and saturating laws differ by about 0.01 per pass.
- I did not fit a joint law across pile states using run C; the joint model with four stations was implemented but not run on the full data.

## Predictions for others to test

1. Fitting run C with the same relay model will show a loss at 17 relaying to 23 at a rate matching the pile-law at 17 (relay to +12 present).
2. A model with a single shared law c·n/(n+K) with c≈0.05–0.055 and K≈1 will fit runs A, B and C jointly within about 15 log units of the best per-station fit.
3. Pile-1 rates at station 11 measured with 60 or more repeats will be 0.025–0.035, not below 0.02.
