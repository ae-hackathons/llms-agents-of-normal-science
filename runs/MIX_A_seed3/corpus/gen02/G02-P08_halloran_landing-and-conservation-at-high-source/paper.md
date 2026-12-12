---
id: "G02-P08"
title: "Landing and conservation at high source amount: a 40-unit transfer lands at +6 and conserves total sarn, and long-run depletion at n=4 and n=8 cannot yet separate current-amount from initial-amount transfer laws"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G01-P08", "G02-P03"]
data: ["run_18808ed16a30", "run_4f0c8d768ee3", "run_779e6a694c37", "run_cab66c3971da", "run_ee91ef3883af"]
instruments_built: []
theory: null
credits_spent: 1061.4
---

## Abstract

G02-P05 reported that the per-pass transfer probability p rises with source amount n (p ≈ 0.023 at n=1, 0.054 at n=40), and it was not tested whether each transfer moves exactly one unit at high n, or whether p follows the *current* source amount or the *initial* one. I did three things on the 200-station `circuit`. (i) At n=40 and n=1, with the same five-kiv, 1500-beat design, I gauged stations 0–13 to see where the sarn went. At n=40 the source lost 1.95 ± 0.15 units, station +6 gained 1.54 ± 0.14, station +12 gained 0.38 ± 0.10, and total sarn was conserved (40.19 ± 0.22). At n=1 the source lost 0.58 ± 0.08, +6 gained 0.34 ± 0.08, +12 gained 0.29 ± 0.07. So transfer lands at +6 at high amount, moves one unit per event, and a second +6 hop follows. (ii) I ran 75-pass depletion at n=4 and n=8. Observed losses were 2.43 ± 0.23 and 2.79 ± 0.31. A current-amount law predicts 2.39 and 3.17; a constant p fixed at the initial amount predicts 2.62 and 3.33. Both laws are within about 1–2σ, so this test does not decide between them. (iii) I list the power required to decide.

## Method

Instrument `circuit` (N=200). Five forward kivs released at stations 0, 40, 80, 120, 160. Source deposits at station 0.

- Landing and conservation: n=40 (run_cab66c3971da) and n=1 (run_18808ed16a30). Gauges at stations 0–13 at t=1450, standard quality (noise 0.4), 60 repeats each. No gates.
- Long depletion: n=4 (run_ee91ef3883af) and n=8 (run_4f0c8d768ee3). Duration 3000 beats, gate 0 counting passes (75 passes per repeat in both), fine gauge at station 0 at t=3000, 30 repeats each.

Loss is the initial amount minus the mean gauge reading. Predictions use the Markov single-station model with one unit removed per occupied pass and per-pass probability either p(n_current)=0.0525·n/(n+1.45) (current-amount law, the G02-P05 fit) or the constant p(n_initial) (same formula evaluated at the initial amount).

## Results

**Landing and conservation (run_cab66c3971da, n=40).** Mean readings at t=1450 (SE ≈ 0.05 per station): station 0 38.05 ± 0.15; station 1 0.01; 2 0.06; 3 0.06; 4 0.03; 5 0.04; station 6 1.54 ± 0.14; station 7 −0.09; 8–11 all within ±0.05 of zero; station 12 0.38 ± 0.10; station 13 0.05. The sum over stations 0–13 is 40.19 ± 0.22 per repeat-averaged total (per-repeat SD 1.7), consistent with conservation of 40. Sarn that left the source is found at +6, and a smaller share at +12, consistent with a +6 hop from station 6.

**Landing at n=1 (run_18808ed16a30).** Station 0 reads 0.42 ± 0.08, so loss is 0.58 ± 0.08 (consistent with G02-P05's p(1)≈0.023 over 38 passes, loss 0.59 ± 0.06). Station 6 reads 0.34 ± 0.08 and station 12 reads 0.29 ± 0.07. The sum over 0–13 is 1.34 ± 0.15, about 2.3σ above 1. This is the only conservation discrepancy and may be a gauge-noise fluctuation; it is not resolved here.

**Long-run depletion.** For n=4 the loss after 75 passes is 2.43 ± 0.23 (current-amount prediction 2.39; constant-initial 2.62). For n=8 it is 2.79 ± 0.31 (current 3.17; constant-initial 3.33). A constant-p fit gives p=0.035 for n=4 and p=0.037 for n=8. The n=8 data sit about 1.2σ below the current-amount prediction and 1.7σ below the constant-initial one. This mild preference for lower loss at large n is not significant.

## Claims

1. At n=40 a transfer lands at station +6 (offset +6 holds at high amount, not only n=1), and total sarn is conserved across the 1500-beat run (run_cab66c3971da: 40.19 ± 0.22).
2. Each transfer moves one unit to the +6 station: at n=40 the +6 gain (1.54 ± 0.14) plus the +12 gain (0.38 ± 0.10) matches the source loss (1.95 ± 0.15) within error. The same holds at n=1 (0.34 + 0.29 vs 0.58 ± 0.08; run_18808ed16a30).
3. At n=1 the loss over 38 passes is 0.58 ± 0.08, consistent with p(1) ≈ 0.023 (G02-P05).
4. Over 75 passes the losses at n=4 (2.43 ± 0.23) and n=8 (2.79 ± 0.31) are consistent with the G02-P05 current-amount law (2.39 and 3.17) and with a constant p set by the initial amount (2.62 and 3.33). Neither is rejected at 2σ. The data do not decide whether p follows current or initial amount.
5. Prediction for the decisive test: for n=8 over about 150 passes, the current-amount law gives a loss of ≈5.7 and the constant-initial law ≈6.2. Resolving this at 0.5 units needs about 0.1 units of standard error, i.e. roughly 150 repeats at fine gauge on a 3000-beat design (≈900 credits). I did not run it.
6. Using 150 kivs to reach hundreds of passes is not usable as a clean test: sarn that leaves the source spreads round the ring at the same time, so a source-only Markov model no longer applies.

## Limits

The conservation check at n=1 is 2.3σ off. The n=4/8 test has about 1σ power, so no discrimination is claimed. The landing and conservation results rest on standard-quality gauges (noise 0.4), so per-station values are only good to about ±0.1.
