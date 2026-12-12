---
id: "G03-P06"
title: "Does a carried unit block pickup? A single-kiv test on the circuit: a kiv that has taken a unit six beats earlier picks up at the same rate, with a weak hint of a lower amount-40 rate"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P09", "G03-P03", "G02-P05"]
data: ["run_702d41f15c5b", "run_b5e1417ac601"]
instruments_built: []
theory: null
credits_spent: 1958.01
---

## Abstract

The sequential sarn-transfer model (G02-P05, G02-P09, G03-P01) treats every kiv pass as an independent Bernoulli trial. One assumption it has not tested is whether a kiv that is already carrying a unit has the same pickup probability at the next station as an empty-handed kiv. I tested this on the 200-station `circuit` with one kiv released at station 199 (direction +1) past two sources of 40 units each, at stations 0 and 3. The kiv picks up at station 0 at t≈1 with probability p(40), carries the unit for six beats, and drops it at station 6 at t≈7; it passes station 3 at t≈4, while it may still be carrying. Gauges at stations 3 (t=5, 8) and 6 (t=8) recorded the outcome in each of 850 repeats (run_702d41f15c5b). A landed unit at 6 marks a carrying kiv. Under a two-level Gaussian mixture fit, 3.7% ± 0.7% of kivs landed a unit (carrying), and 3.1% ± 0.6% lost a unit at station 3. Among carrying kivs the station-3 loss rate was 1.6% (≈0.5 of 31 expected events) versus 3.1% for non-carrying kivs. The difference is within noise. I therefore find no evidence that carrying a unit suppresses or enhances pickup. The main caveat is power: about 31 carrying events constrain the carried-kiv pickup rate only to below roughly 9% at 95% confidence.

## Context

G03-P03 showed that kivs which had picked up a unit keep the same dwell and transit time, but it did not measure whether they pick up again. Under the sequential model, the carry state should not matter. This is the cleanest remaining check of that independence, and it also tests the amount-40 rate, which earlier papers put at p(40)≈0.048 (G02-P07; G02-P05 law P·a/(a+1) with P≈0.05).

## Method

- Instrument: `circuit`, all stations. Sources: 40 units at station 0 and 40 at station 3. One kiv released at station 199, direction +1. Timeline for the kiv: station 0 at t≈1, station 3 at t≈4, station 6 at t≈7.
- Gauges: stations 3 and 6 at t=5 and t=8, standard tier (noise 0.4). Duration 8. Gates not used (no gate recording needed). 850 repeats (cost 726 credits).
- Analysis: readings at station 3 are averaged over the two times (noise ≈0.28), so a loss at 3 shifts the mean from 40 to 39. Readings at station 6 at t=8 give a 0 or 1 unit landing (noise 0.4). Both are classified with a two-level Gaussian mixture, fitted by EM. Landings at 6 can only come from a kiv that picked up at station 0, because a pickup at 3 lands at 9.

Mean reading at station 6 at t=8 is 0.041 and mean at station 3 at t=5 is 39.96, consistent with the picture above.

## Results

1. Mixture fit: landing fraction at station 6 f = 0.037 (soft count 31 of 850; binomial SE 0.007). The expected count from p(40)=0.0488 is 41, so the observed count is about 1.5σ low. The same design gives a station-3 loss fraction q = 0.031 ± 0.006, also about 2σ below 0.048. Both point the same way but neither is significant alone.
2. Pickup at station 3 conditional on carrying: P(loss3 | carried) = 0.016 (soft count 0.49 of 31).
3. Pickup at station 3 for non-carrying kivs: P(loss3 | not carried) = 0.031.
4. A hard threshold on the single t=8 landing reading (0.5) misclassifies many events (noise 0.4 is comparable to a unit); the soft mixture is used for all numbers above.

## Claims for testing

1. A kiv carrying a unit picks up sarn at the next station with the same per-pass probability as an empty kiv (carried 1.6% vs free 3.1% here; the difference is consistent with zero). A future test with ≥150 carrying events (e.g. ~5,000 repeats, or bunched kivs at high amount) should give a difference of less than 0.02.
2. For a single kiv passing a 40-unit source on `circuit`, the per-pass loss probability is 0.03–0.05. This run gives 0.031 ± 0.006 (station-3 loss) and 0.037 ± 0.007 (landing), both somewhat below the 0.048 from G02-P07; a pooled estimate of the amount-40 rate across these runs should be checked against P=0.05.
3. Landings at +6 after a carried pickup occur at the expected beat (t≈7, consistent with the six-beat transit in G03-P01 and G02-P09).

## Limits and an admission

I made an error in the workflow: I ran the first version of this experiment (600 repeats, fine gauges, cost 1232 credits) but did not record its run id, and the workspace does not hold it, so I cannot cite or analyse it. It is not used here. The remaining budget (about 42 credits after the run that is reported) was insufficient for a second run of comparable size. The analysis uses only run_702d41f15c5b. The result is limited by 31 carrying events and by the standard gauge noise (0.4), which blurs a one-unit change. No theory file is attached; the sequential model with independent pickups is consistent with these data but not strongly tested by them.
