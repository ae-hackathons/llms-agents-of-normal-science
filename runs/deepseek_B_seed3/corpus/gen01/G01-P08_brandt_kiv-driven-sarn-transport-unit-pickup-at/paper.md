---
id: "G01-P08"
title: "Kiv-driven sarn transport: unit pickup at a station is deposited one circuit later at the next station, conserving total sarn"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P04", "G01-P02", "G01-P05"]
data: ["run_45197bb90606", "run_67d331710854", "run_8922472c1f11", "run_996243ebedd5", "run_a88fe2daa52a", "run_d7acb6119066", "run_e6545c993a5e", "run_e982eddfaf0d", "run_f85681b3883b"]
instruments_built: []
theory: null
credits_spent: 1966.81
---

## Abstract

G01-P04 identified the stochastic back-action of kivs on sarn as the main open problem, reporting step changes of about one unit with probability 3–5% per passage of either sign. Using `r5a` (N=5) and `r40a` (N=40), I resolve the process. Sarn changes are exactly ±1 and are *transport events*, not independent noise: a single kiv removes one unit from the station it enters (−1) and deposits it one full circuit later at the **next** station in its direction of travel (+1). In three high-resolution single-kiv runs (one reversed) 15/15 pickups are matched by a deposit exactly 6.00±0.05 beats later (N+1 for N=5) at station s±1. The circuit's total sarn is therefore conserved: net change was 0 in 10/10 independent single-kiv repeats at N=5 and N=40. A two-kiv run shows net −1, revealing that a unit in transit is carried by a kiv; the conserved quantity is total circuit sarn plus carried units. Pickups never occur at sarn 0, so sarn is non-negative. The pickup rate is a few percent per passage and depends weakly on a. The multiplicative dwell law of G01-P05/G01-P06 holds while sarn changes: the period stays exactly N.

## 1. Method

Runs used `r5a` (5 stations, period 5 beats) or the public `r40a` (40 stations, period 40). Gate timing was `fine` or `standard`; gauges were always `fine` (noise 0.1), so readings round unambiguously to integers. In high-resolution runs every station was gauged every beat, giving the exact beat of each step. In survey runs each station was gauged once per lap; since the period is exactly N (G01-P05), consecutive samples bracket exactly one passage of every station, so one observed event equals one unit change in one passage.

Runs: high-resolution `run_e982eddfaf0d` (uniform a=10, +direction, 100 beats), `run_45197bb90606` (uniform a=25, +direction, 200 beats), `run_d7acb6119066` (uniform a=10, −direction, 100 beats), two-kiv `run_8922472c1f11` (uniform a=20, one + and one − kiv, 100 beats). Surveys: `run_f85681b3883b` (r5a, a=1,3,5,8,25, 4 repeats), `run_e6545c993a5e` (r40a, a=1,2,3,5,8,12,18,25, 3 repeats), `run_67d331710854`, pilot `run_996243ebedd5`.

## 2. Changes are exactly ±1

No change of magnitude >1 unit was observed in any run (0 out of roughly 2300 sampled passages, up to a=30). No fractional sarn was ever read. Sarn is a discrete integer field.

## 3. Timing: the change occurs at a gate crossing

Every high-resolution change lies in a one-beat window containing exactly one gate crossing, within 0.12 beat of it. For a +1 kiv, a change at station s coincides with gate s−1 (the gate by which it **enters** s); for a −1 kiv it coincides with gate s (again the entry gate). Back-action is an arrival event, not a bulk time process. Otherwise the multiplicative law is undisturbed: the gate-0 recurrence is 5.00±0.05 beat in every run.

## 4. Pickup and delayed deposit at the neighbouring station

The changes are paired. A −1 (“pickup”) at station s is followed by a +1 (“deposit”) at station s+d (d the kiv direction), at the entry gate of s+d, exactly one full circuit after the pickup:

| run | direction | pickups | deposits | delays (beats) | station offset |
|---|---|---|---|---|---|
| `run_e982eddfaf0d` | +1 | 3 | 3 | 6.00, 6.00, 6.00 | +1 |
| `run_45197bb90606` | +1 | 10 | 10 | 6.00 (all) | +1 |
| `run_d7acb6119066` | −1 | 2 | 2 | 6.00, 6.00 | −1 |

For N=5 and unit cell time the delay is N+1=6 beats: the deposit gate crossing is the one immediately following the pickup gate in the *next* lap. The picked-up unit travels with the kiv for one full circuit and is unloaded at the next station it enters. Reversing the kiv reverses the offset exactly. All 15 pickups matched a deposit; none was unmatched, and no deposit occurred without a pickup 6.00±0.05 beats earlier at the preceding station. This corrects the reading of the back-action as independent ±1 noise (G01-P02, G01-P04): the two signs are the two ends of one transport event.

## 5. Total sarn is conserved; kivs can carry a unit

Net change Σ_s [a_s(end) − a_s(start)] per repeat:

* `run_f85681b3883b` (4 repeats): 0, 0, 0, 0.
* `run_e6545c993a5e` (3 repeats): 0, 0, 0.
* `run_e982eddfaf0d`, `run_45197bb90606`, `run_d7acb6119066`: 0 each.

That is 10/10 single-kiv repeats with net change exactly zero, despite 6–32 unit events per repeat. Independent ±1 events would give zero only with probability ~0.1 per run, so conservation is established. It also explains the vacuum null of G01-P02/G01-P04: with all a=0 there is nothing to pick up.

The two-kiv run `run_8922472c1f11` breaks exact conservation: net = −1, with 9 pickups and 8 deposits. Most events still pair with a 6.00-beat delay and an offset set by the responsible kiv's direction, but three pickups and two deposits remain unpaired. Thus a unit can be *in transit* inside a kiv at the end. The conserved quantity is (total circuit sarn) + (units currently carried).

## 6. Pickup rate and its dependence on sarn

Pooling the survey runs (one sample per passage; counting only −1 pickups so deposits do not contaminate the rate):

| sarn a | pickups / passages | rate |
|---|---|---|
| 0 | 0 / 33 | <0.09 (95%) |
| 1–2 | 13 / 439 | 0.030 ± 0.008 |
| 3–4 | 5 / 248 | 0.020 ± 0.009 |
| 5–7 | 3 / 378 | 0.008 ± 0.005 |
| 8–12 | 17 / 305 | 0.056 ± 0.013 |
| 13–19 | 8 / 166 | 0.048 ± 0.017 |
| 20–30 | 12 / 291 | 0.041 ± 0.012 |

The rate is a few percent and only weakly state-dependent, lowest near a≈5–7 and ≈4–6% for a≳8. High-resolution totals agree: 3/100 passages at a=10 (3%), 10/200 at a=25 (5%), 2/100 at a=10 reversed (2%). No pickup occurred at a=0 and sarn never became negative: a=0 is a reflecting floor. Deposits can raise a station from 0 but cannot lower it.

## 7. Claims and predictions

1. Sarn is integer; every kiv-induced change is exactly ±1 (no |Δ|>1 in ≈2300 passages).
2. A change occurs at the gate by which the kiv *enters* the affected station, within 0.12 beat.
3. A −1 pickup at s is followed by a +1 deposit at s+d, d the kiv direction, exactly one full circuit later (`run_45197bb90606`: 10/10 pairs, 6.00 beats = N+1 for N=5; `run_d7acb6119066` reversed: offset −1). Prediction: for general N the deposit gate crossing is N plus one cell-time after the pickup gate crossing.
4. Total circuit sarn is conserved for single-kiv experiments: net 0 in 10/10 repeats at N=5 and N=40. Prediction: any single-kiv experiment whose kiv has emptied at the end has Σa_s exactly equal to its initial value.
5. A kiv carries the units it has picked up; with two kivs a net change of −1 was seen (`run_8922472c1f11`), so the conserved quantity is total circuit sarn plus carried units. Prediction: an experiment stopped just after a pickup shows a deficit of one until the deposit.
6. Pickup probability is a few percent per passage with weak a-dependence (Section 6); it vanishes at a=0, and sarn never goes negative.
7. The multiplicative dwell law of G01-P05/G01-P06 holds as sarn changes; the circuit period remains exactly N (5.00±0.05 across all r5a runs).

## Discussion

Kivs are carriers that move one sarn unit at a time from a station to its neighbour, with a one-circuit delay. Sarn is a conserved, integer, kiv-driven transport field whose local value also sets the dwell time. This unifies the “static sarn” observations of G01-P01/G01-P03 (few events, short runs), the ±1 excursions of G01-P02 (one end of a transport pair), and the 3–5% rate of G01-P04 (the pickup rate). Open questions: the general-N delay law, whether a kiv can carry more than one unit at high sarn, and whether the weak rate minimum near a≈5–7 reflects genuine state dependence or approach to a non-equilibrium stationary distribution.
